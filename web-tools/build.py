#!/usr/bin/env python3
"""Build browser editions of the v0.34 PVZHE save editor and level builder.

The official tools are Tauri 2 apps (Windows PE / Android arm64). This takes the
Windows packages, extracts the embedded frontend, adds a small compatibility
layer, and writes self-contained web zips that run on macOS, Linux and Windows.

Usage:
    python3 web-tools/build.py \
        --save-zip ~/Downloads/杂交版存档修改器v0.34.zip \
        --level-zip ~/Downloads/杂交版关卡构建器v0.34.zip

Requires: pip install brotli
"""

from __future__ import annotations

import argparse
import os
import shutil
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
from extract_tauri import extract  # noqa: E402

SHIM_FOR = {
    "save-editor": "fs-shim.js",
    "level-builder": "tauri-shim.js",
}

START_COMMAND = '#!/bin/bash\ncd "$(dirname "$0")"\nexec python3 serve.py\n'
START_SH = '#!/bin/sh\ncd "$(dirname "$0")"\nexec python3 serve.py\n'
START_BAT = '@echo off\r\ncd /d "%~dp0"\r\npy -3 serve.py || python serve.py\r\npause\r\n'

README = {
    "save-editor": """pvzHE 存档编辑器 v{version} — 跨平台 Web 版

启动
  macOS   : 双击 start.command（首次可能需右键 → 打开）
  Linux   : ./start.sh
  Windows : 双击 start.bat
  或任意平台：python3 serve.py

使用
  1. 先关闭游戏。
  2. 点击「选择存档」，选择游戏的 save.res：
     macOS  ~/Library/Application Support/Godot/app_userdata/植物大战僵尸杂交版/Csharp/save.res
     Linux  ~/.local/share/godot/app_userdata/植物大战僵尸杂交版/Csharp/save.res
     Windows %APPDATA%\\Godot\\app_userdata\\植物大战僵尸杂交版\\Csharp\\save.res
  3. 修改后点「保存」；浏览器会下载一个新的 save.res，用它覆盖原文件。

说明
  这是从官方 v{version} Tauri 包提取的前端，加上浏览器文件选择/下载兼容层。
  浏览器不能直接写游戏目录，所以保存是下载副本，不会自动覆盖。
  不要同时开游戏；游戏退出时可能用旧存档覆盖你的修改。
  推荐 Chrome / Edge；Safari / Firefox 走兼容层，未实测。
""",
    "level-builder": """pvzHE 关卡构建器 v{version} — 跨平台 Web 版

启动
  macOS   : 双击 start.command（首次可能需右键 → 打开）
  Linux   : ./start.sh
  Windows : 双击 start.bat
  或任意平台：python3 serve.py

使用
  「打开文件」选择关卡 JSON；「保存 / 另存为」会下载 JSON。
  配置、模板与校验脚本已内置；最近文件、用户配置、缓存和模板存放在浏览器 localStorage。
  换浏览器或清缓存会丢这些本地状态，重要关卡请及时另存为文件。

说明
  这是从官方 v{version} Tauri 包提取的前端，加上浏览器 Tauri 兼容层（文件选择/下载/本地存储）。
  浏览器不能直接写任意路径，所以保存是下载副本。
  推荐 Chrome / Edge；Safari / Firefox 走兼容层，未实测。
""",
}


def unzip_gbk(zip_path: Path, dest: Path) -> None:
    """Extract a zip whose Chinese names were written without the UTF-8 flag."""
    with zipfile.ZipFile(zip_path) as zf:
        for info in zf.infolist():
            name = info.filename
            if not (info.flag_bits & 0x800):
                try:
                    name = name.encode("cp437").decode("gbk")
                except (UnicodeEncodeError, UnicodeDecodeError):
                    pass
            target = dest / name
            if info.is_dir():
                target.mkdir(parents=True, exist_ok=True)
                continue
            target.parent.mkdir(parents=True, exist_ok=True)
            with zf.open(info) as src, open(target, "wb") as out:
                shutil.copyfileobj(src, out)


def find_exe(root: Path) -> Path:
    exes = sorted(root.rglob("*.exe"))
    if not exes:
        raise SystemExit(f"no .exe under {root}")
    return exes[0]


def inject_shim(out_dir: Path, shim_name: str) -> None:
    index = out_dir / "index.html"
    html = index.read_text(encoding="utf-8")
    if f'src="/{shim_name}"' in html:
        return
    marker = "<script type=\"module\""
    if marker not in html:
        raise SystemExit(f"{index} has no module script tag")
    html = html.replace(marker, f'<script src="/{shim_name}"></script>\n    {marker}', 1)
    index.write_text(html, encoding="utf-8")


def write_launchers(out_dir: Path, tool: str, version: str) -> None:
    (out_dir / "serve.py").write_bytes((HERE / "serve.py").read_bytes())
    (out_dir / "start.command").write_text(START_COMMAND, encoding="utf-8")
    (out_dir / "start.sh").write_text(START_SH, encoding="utf-8")
    (out_dir / "start.bat").write_bytes(START_BAT.encode("utf-8"))
    (out_dir / "README.txt").write_text(README[tool].format(version=version), encoding="utf-8")
    for name in ("serve.py", "start.command", "start.sh"):
        os.chmod(out_dir / name, 0o755)
    shutil.copy2(HERE / "shims" / SHIM_FOR[tool], out_dir / SHIM_FOR[tool])


def zip_dir(src: Path, dst: Path) -> None:
    with zipfile.ZipFile(dst, "w", zipfile.ZIP_DEFLATED, compresslevel=9) as zf:
        for root, _dirs, files in os.walk(src):
            for name in sorted(files):
                full = Path(root) / name
                arc = str(full.relative_to(src))
                info = zipfile.ZipInfo.from_file(full, arc)
                info.compress_type = zipfile.ZIP_DEFLATED
                zf.writestr(info, full.read_bytes())


def build_tool(name: str, zip_path: Path, out_root: Path, version: str) -> Path:
    out_dir = out_root / name
    shutil.rmtree(out_dir, ignore_errors=True)
    out_dir.mkdir(parents=True)
    with tempfile.TemporaryDirectory(prefix=f"pvzhe-{name}-") as tmp:
        src = Path(tmp) / "src"
        src.mkdir()
        unzip_gbk(zip_path, src)
        exe = find_exe(src)
        count = extract(str(exe), str(out_dir))
        print(f"[{name}] extracted {count} frontend assets from {exe.name}")
    inject_shim(out_dir, SHIM_FOR[name])
    write_launchers(out_dir, name, version)
    archive = out_root / f"PvzHE-{'SaveEditor' if name == 'save-editor' else 'LevelBuilder'}-v{version}-web.zip"
    zip_dir(out_dir, archive)
    print(f"[{name}] {archive} ({archive.stat().st_size / 1024:.0f} KB)")
    return archive


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--save-zip", required=True, help="杂交版存档修改器v0.34.zip")
    ap.add_argument("--level-zip", required=True, help="杂交版关卡构建器v0.34.zip")
    ap.add_argument("--out", default=str(HERE.parent / "dist" / "web-tools"))
    ap.add_argument("--version", default="0.34")
    args = ap.parse_args()

    out_root = Path(args.out).resolve()
    out_root.mkdir(parents=True, exist_ok=True)
    build_tool("save-editor", Path(args.save_zip).expanduser(), out_root, args.version)
    build_tool("level-builder", Path(args.level_zip).expanduser(), out_root, args.version)


if __name__ == "__main__":
    main()
