"""Build from a local Windows ZIP. Never install or modify an existing save."""
from datetime import datetime
import fcntl
import hashlib
import re
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import zipfile

from port_pvz_mac import GAME_NAME

HERE = Path(__file__).resolve().parent
DATA = Path("Library/Application Support/Godot/app_userdata") / GAME_NAME


def backup(home, destination):
    source = home / DATA
    folders = [source / n for n in ("Csharp", "Mods") if (source / n).is_dir()]
    if not folders:
        return None
    if destination.resolve().is_relative_to(source.resolve()):
        raise ValueError("备份位置不能位于游戏数据目录内。")
    # Preserve links as links, never follow them into other user directories.
    with tempfile.TemporaryDirectory(dir=destination.parent) as tmp:
        for folder in folders:
            if folder.is_symlink():
                raise ValueError(f"数据目录为符号链接，请先手动备份：{folder}")
            shutil.copytree(folder, Path(tmp) / folder.name, symlinks=True)
        if destination.exists():
            raise FileExistsError(destination)
        Path(tmp).rename(destination)
    return destination


def paired_apk(archive):
    # Match both official download names and our GitHub Release names.
    with zipfile.ZipFile(archive) as z:
        names = [n for n in z.namelist() if n.lower().endswith(".pck")]
    if not names:
        return None
    match = re.search(r"\d+\.\d+(?:\.\d+)*", Path(names[0]).name)
    if not match:
        return None
    def version(text):
        parts = [int(n) for n in text.split(".")]
        while len(parts) > 2 and parts[-1] == 0:
            parts.pop()
        return parts
    expected = version(match.group())
    if expected < [0, 35]:
        return None
    candidates = []
    for f in archive.parent.iterdir():
        if f.suffix.lower() == ".apk" and f.is_file():
            v = re.search(r"\d+\.\d+(?:\.\d+)*", f.stem)
            if v and version(v.group()) == expected:
                candidates.append(f)
    if len(candidates) != 1:
        raise ValueError("请在 ZIP 旁放置一个文件名含同版本号的 Android APK，然后重新运行。")
    return candidates[0]


def build(archive, root, cache, home):
    if not zipfile.is_zipfile(archive):
        raise ValueError("请选择完整的 Windows 游戏 ZIP 压缩包。")
    apk = paired_apk(archive)
    extra = ["--apk", str(apk)] if apk else []
    root.mkdir(parents=True, exist_ok=True)
    cache.mkdir(parents=True, exist_ok=True)
    with (cache / "update.lock").open("a") as lock:
        try:
            fcntl.flock(lock, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            raise RuntimeError("另一个更新任务正在运行，请等待它结束。") from None
        run = Path(tempfile.mkdtemp(prefix=datetime.now().strftime("%Y-%m-%d_%H%M%S-"), dir=root))
        dmg = run / (GAME_NAME + ".dmg")
        print(f"本次构建目录：{run}")
        with tempfile.TemporaryDirectory(dir=run) as stage:
            subprocess.run([sys.executable, "-u", str(HERE / "port_pvz_mac.py"),
                            "--zip", str(archive), *extra, "--universal", "--name", GAME_NAME,
                            "--workdir", str(cache), "--out", stage, "--dmg"], check=True)
            image = Path(stage) / dmg.name
            subprocess.run(["hdiutil", "verify", str(image)], check=True, stdout=subprocess.DEVNULL)
            with image.open("rb") as fh:
                digest = hashlib.file_digest(fh, "sha256").hexdigest()
            (run / "SHA256SUMS.txt").write_text(f"{digest}  {dmg.name}\n", encoding="utf-8")
            image.rename(dmg)
        print(f"安装包已就绪：{dmg}")
        if subprocess.run(["pgrep", "-x", "pvzhybrid"], stdout=subprocess.DEVNULL).returncode != 1:
            raise RuntimeError("请先退出正在运行的游戏，再备份并替换。已保留安装包，原应用未变动。")
        saved = backup(home, run / "升级前备份")
        if saved:
            print(f"已备份存档、配置和现有模组：{saved}")
        else:
            print("没有找到默认目录下的存档或模组。若有旧进度，请先确认它的实际位置。")
        return dmg


def main():
    selected = subprocess.run(["osascript", "-e",
        'POSIX path of (choose file with prompt "选择可信来源的新版 Windows 游戏 ZIP（无需解压）" of type {"zip"})'],
        capture_output=True, text=True)
    if selected.returncode:
        if "-128" in selected.stderr:
            return
        raise RuntimeError(selected.stderr.strip())
    archive = Path(selected.stdout.rstrip("\n"))
    home = Path.home()
    root = home / "Library/Application Support/pvz_trans/构建记录"
    dmg = build(archive, root, home / "Library/Caches/pvz_trans", home)
    print("将游戏拖到「应用程序」，选择「替换」。存档留在原处，无需导入。")
    subprocess.run(["open", str(dmg)], check=True)


if __name__ == "__main__":
    try:
        main()
    except (OSError, RuntimeError, ValueError, subprocess.CalledProcessError) as error:
        print(f"操作未完成。没有替换原游戏或改写存档。\n{error}", file=sys.stderr)
        sys.exit(1)
