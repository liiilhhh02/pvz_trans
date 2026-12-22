#!/usr/bin/env python3
"""Package Godot 4.8 + .NET 10 desktop exports for Linux x86_64."""
import argparse
from pathlib import Path
import sys
import tempfile
import zipfile

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mac"))
import port_pvz_mac as port


def build(args):
    rid = "linux-x64"
    args.out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(args.zip) as win, zipfile.ZipFile(args.apk) as apk, \
            zipfile.ZipFile(args.templates) as templates, \
            tempfile.TemporaryDirectory(dir=args.out.parent) as tmp:
        found = port.classify(win, "zip")
        android = port.classify(apk, "apk")
        pck = port.pck_header(win, found["pck"])
        if pck["version"] != "4.8.0" or pck["format"] != 4:
            raise port.PortError("此脚本仅验证过 Godot 4.8.0 的格式 4 导出包")
        config = port.read_json_member(win, found["runtimeconfig"], "runtimeconfig")
        options = config["runtimeOptions"]
        version = next(f["version"] for f in options["includedFrameworks"]
                       if f["name"] == "Microsoft.NETCore.App")
        root = port.prepare_dotnet(args.cache, rid, version, options["tfm"], offline=args.offline)
        data = Path(port.build_data_dir(args.zip, args.apk, found, android, root, version,
                                        "PlantsVsZombies", rid, tmp))
        binary = Path(tmp) / "PvzHybrid.x86_64"
        port.stream_member_to_file(templates, "templates/linux_release.x86_64", binary)
        binary.chmod(0o755)
        pack = Path(tmp) / "PvzHybrid.pck"
        port.stream_member_to_file(win, found["pck"], pack)
        archive = Path(tmp) / "linux.zip"
        with zipfile.ZipFile(archive, "w", zipfile.ZIP_DEFLATED) as out:
            for path in (binary, pack, *sorted(data.iterdir())):
                out.write(path, path.relative_to(tmp))
        with zipfile.ZipFile(archive) as check:
            if check.testzip() is not None:
                raise port.PortError("Linux ZIP 校验失败")
        archive.replace(args.out)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("zip", "apk", "templates", "out"):
        parser.add_argument("--" + name, type=Path, required=True)
    parser.add_argument("--cache", type=Path, default=Path("build/.pvzport"))
    parser.add_argument("--offline", action="store_true")
    try:
        build(parser.parse_args())
    except port.PortError as error:
        port.die(error)
