# 植物大战僵尸杂交版 Mac 版安装与存档迁移

[项目首页](../README.md) · [v0.34 发布说明](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34) · [macOS 打包与测试笔记](MIGRATION_NOTES.md)

macOS 12 及以上的 Intel Mac 和 Apple Silicon Mac 使用同一个通用安装包。包内已包含 Godot 和 .NET，无需另外安装运行时。

## 下载和安装

1. 下载 [PvzHybrid-macOS-universal-v0.34.dmg](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHybrid-macOS-universal-v0.34.dmg) 和同版本的 [SHA256SUMS.txt](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/SHA256SUMS.txt)。
2. 在 DMG 所在目录打开终端，运行 `shasum -a 256 PvzHybrid-macOS-universal-v0.34.dmg`。将结果与校验文件中同名文件对应的值逐位比对。若不一致，请停止安装。
3. 双击挂载 DMG，把《植物大战僵尸杂交版》拖入「应用程序」，然后推出磁盘映像。

## 首次打开

此应用采用 ad-hoc 签名，未经 Apple 公证。确认来源可信后，在「应用程序」中右键点按应用，选择「打开」。如果系统提示文件已损坏，请先检查下载是否完整，避免使用他人重新压缩的应用。

0.34 通过了启动自测。0.30 曾出现偶发启动崩溃。如需排查，请在下方游戏数据目录中查看 `logs/godot.log` 末尾本次启动的记录，参考[移植笔记](MIGRATION_NOTES.md)中的「疑难速查」。

## 从 Windows 迁移存档

先在 Mac 上启动一次游戏并正常退出，让游戏创建数据目录。迁移前请退出两台电脑上的游戏，分别备份两端的 `Csharp` 文件夹。

1. 在 Windows 文件资源管理器的地址栏输入 `%APPDATA%\Godot\app_userdata\植物大战僵尸杂交版`，复制其中的 `Csharp` 文件夹。
2. 在 Mac 的访达中按 `Shift + Command + G`，前往 `~/Library/Application Support/Godot/app_userdata/植物大战僵尸杂交版/`。
3. 将复制的 `Csharp` 放入该目录，确认存档路径为 `Csharp/save.res`，避免多套一层文件夹。启动游戏核对进度，确认无误前保留备份。

若目录名有差异，请在 `app_userdata` 下按实际游戏目录查找。只想编辑存档时，参见[存档修改器使用方法](../web-tools/README.md#存档位置)。
