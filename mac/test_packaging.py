"""Packaging regression tests using synthetic manifests and subprocess output."""

from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import Mock, patch

import port_pvz_mac as port


class PackagingTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.cache = Path(tmp.name)

    def test_release_name(self):
        self.assertEqual(port.guess_name_and_version(
            "PvzHybrid-Windows-v0.34.zip", "植物大战僵尸杂交版发布版0.34.0.Csharp.pck"),
            ("植物大战僵尸杂交版", "0.34.0"))

    def test_dependency_names_resolve_for_both_rids(self):
        name = "runtimepack.Microsoft.NETCore.App.Runtime.win-x64"
        version = "9.0.17"
        target = ".NETCoreApp,Version=v9.0/win-x64"
        original = {"runtimeTarget": {"name": target},
                    "targets": {target: {"Game/1": {"dependencies": {name: version}},
                                         f"{name}/{version}": {"native": {"win.dll": {}}}}},
                    "libraries": {f"{name}/{version}": {}}}
        for rid in ("osx-x64", "osx-arm64"):
            result, _ = port.transform_deps_json(original, rid, ["libcoreclr.dylib"])
            assets = result["targets"][result["runtimeTarget"]["name"]]
            dep, = assets["Game/1"]["dependencies"].items()
            key = "/".join(dep)
            self.assertIn(key, result["libraries"])
            self.assertIn("libcoreclr.dylib", assets[key]["native"])

    def test_offline_missing_package_never_downloads(self):
        with patch.object(port, "http_head") as head, self.assertRaises(port.PortError):
            port.download_via_mirrors("runtime", "9.0.17", self.cache, offline=True)
        head.assert_not_called()

    def test_dmg_architecture_uses_installed_runtimes(self):
        for arch, expected in (("x86_64", "Intel"), ("arm64", "Apple Silicon 或 Intel")):
            runtime = self.cache / "Contents" / "Resources" / ("data_Game_macos_" + arch)
            runtime.mkdir(parents=True)
            (runtime / "libhostfxr.dylib").touch()
            self.assertEqual(port.dmg_arch_note(self.cache), expected)

    def test_smoke_requires_game_output_and_clean_exit(self):
        def run(cmd, **kwargs):
            self.assertIn("--quit-after", cmd)
            self.assertEqual(Path(kwargs["env"]["HOME"]).parent, self.cache)
            kwargs["stdout"].write(b"Godot Engine v4.7\n.NET: hostfxr initialized\n" + output)
            return subprocess.CompletedProcess(cmd, code)

        for code, output, expected in [(0, b"user://unrelated", False),
                                       (1, b"[ModManager] ready", False),
                                       (0, b"[ModManager] ready\nSHADER ERROR:", False),
                                       (0, b"[ModManager] ready\nSCRIPT ERROR: failed", False),
                                       (0, b"Full gameplay resources ready", True)]:
            with self.subTest(code=code, output=output), patch.object(subprocess, "run", run):
                result = port.smoke_test(".", "game", "Game", self.cache)
                self.assertEqual(result["passed"], expected)
                if not expected:
                    with self.assertRaises(port.PortError):
                        port.require_smoke(result)

    def test_smoke_timeout(self):
        with patch.object(subprocess, "run", side_effect=subprocess.TimeoutExpired("game", 1)):
            result = port.smoke_test(".", "game", "Game", self.cache)
            self.assertFalse(result["passed"])
            self.assertIn("timeout", result["signals"])

    def test_manifest_rejects_wrong_arch_and_missing_native_library(self):
        key = ".NETCoreApp,Version=v9.0/osx-arm64"
        manifest = {"runtimeTarget": {"name": key}, "targets": {
            key: {"Runtime/9": {"native": {"libcoreclr.dylib": {}}}}}}
        with self.assertRaisesRegex(port.PortError, "架构"):
            port.validate_assets(manifest, self.cache, "osx-x64")
        with self.assertRaisesRegex(port.PortError, "缺少"):
            port.validate_assets(manifest, self.cache, "osx-arm64")
        (self.cache / "libcoreclr.dylib").touch()
        port.validate_assets(manifest, self.cache, "osx-arm64")

    def test_failed_dmg_creation_preserves_previous_image(self):
        app = self.cache / "Game.app"
        app.mkdir()
        dmg = self.cache / "Game.dmg"
        dmg.write_bytes(b"previous")
        builder = Mock()
        builder.build_dmg.side_effect = RuntimeError("disk full")
        with self.assertRaises(port.PortError):
            port.make_dmg(str(app), str(dmg), "Game", "UDZO", builder)
        self.assertEqual(dmg.read_bytes(), b"previous")

    def test_drag_layout(self):
        def build(path, volume, settings):
            self.assertEqual(settings["symlinks"], {"应用程序": "/Applications"})
            left, right = (settings["icon_locations"][key] for key in ("Game.app", "应用程序"))
            self.assertLess(left[0], right[0])
            self.assertEqual(left[1], right[1])
            self.assertNotIn("hide_extensions", settings)
            for key in ("background", "icon"):
                self.assertTrue(Path(settings[key]).is_file())
            Path(path).write_bytes(b"image")

        builder = Mock()
        builder.build_dmg.side_effect = build
        output = self.cache / "Game.dmg"
        port.make_dmg("Game.app", str(output), "Game", "UDZO", builder)
        self.assertEqual(output.read_bytes(), b"image")

    def test_installer_rejects_signature_damage(self):
        with patch.object(subprocess, "run", return_value=subprocess.CompletedProcess([], 1, "", "error")), \
             self.assertRaisesRegex(ValueError, "签名"):
            port._check_installer_copy(self.cache, {"files": ["Game.app"]})

    def test_offline_installer_does_not_invoke_pip(self):
        with patch("importlib.import_module", side_effect=ImportError), \
             patch.object(subprocess, "run") as run, self.assertRaises(port.PortError):
            port.load_dmgbuild(self.cache, offline=True)
        run.assert_not_called()

    def test_clean_preserves_unrelated_workdir_files(self):
        import sys
        import zipfile
        archive = self.cache / "game.zip"
        with zipfile.ZipFile(archive, "w") as z:
            z.writestr("notes.txt", "regular zip")
        args = ["port", "--zip", str(archive), "--workdir", str(self.cache),
                "--offline", "--inspect", "--clean"]
        with patch.object(sys, "argv", args), patch.object(port, "ensure_inflate64") as ensure, \
             patch("builtins.print"):
            port.main()
        ensure.assert_not_called()
        self.assertTrue(archive.exists())

    def test_split_engine_requires_both_architectures(self):
        folder = self.cache / "Contents/MacOS"
        folder.mkdir(parents=True)
        (folder / "godot_macos_release.arm64").touch()
        with patch.object(subprocess, "check_output", return_value="arm64"), self.assertRaises(port.PortError):
            port.install_engine(self.cache, self.cache / "game", "arm64", True)

    def test_net10_runtime(self):
        runtime = "runtimepack.Microsoft.NETCore.App.Runtime.win-x64/10.0.11"
        key = ".NETCoreApp,Version=v10.0/win-x64"
        deps = {"runtimeTarget": {"name": key}, "targets": {key: {runtime: {}}},
                "libraries": {runtime: {}}}
        result, _ = port.transform_deps_json(deps, "linux-x64", ["System.dll", "libcoreclr.so"])
        target = result["targets"][result["runtimeTarget"]["name"]]
        self.assertEqual(next(iter(target.values()))["runtime"]["System.dll"]["assemblyVersion"], "10.0.0.0")
        self.assertEqual(port.hostfxr_name("linux-x64"), "libhostfxr.so")
