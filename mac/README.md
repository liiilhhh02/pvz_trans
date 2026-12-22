# 植物大战僵尸杂交版 Mac 版安装与存档迁移

[项目首页](../README.md) · [v0.35 发布说明](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.35) · [macOS 打包与测试笔记](MIGRATION_NOTES.md)

Intel Mac 需要 macOS 12 或更高版本，Apple Silicon Mac 需要 macOS 13 或更高版本。两种机型使用同一个安装包。包内已包含 Godot 和 .NET，无需另外安装运行时。

## 下载和安装

1. 下载并双击打开 [Mac 通用版 DMG](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/PvzHybrid-macOS-universal-v0.35.dmg)。
2. 把游戏图标拖到「应用程序」（Applications）文件夹，等复制结束。
3. 推出磁盘映像，从访达的「应用程序」打开游戏。以后直接从这里启动即可。

![新版安装窗口，左侧的游戏图标指向右侧的应用程序文件夹](installer/preview.png)

## 同一台 Mac 上更新

退出游戏并备份存档，下载新版 Mac DMG，按上面的步骤拖入「应用程序」并选择「替换」。同一 Mac 账户下，游戏默认从原来的目录读取进度和设置。旧版和新版共用存档，不要先删除存档目录。直接拖拽安装不会自动备份。已验证 0.35 能读取 0.34 的测试存档。需回退时可下载 [v0.34](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34)。

如果自己构建，请保留整个 `mac` 目录。双击 [更新游戏.command](更新游戏.command)，选择来自可信来源的新版 Windows 游戏 ZIP。构建 0.35 时需要在 ZIP 旁放置同版本号的 Android APK，无需解压。工具需要 Python 3.11 或以上版本，首次构建会下载依赖。构建、签名、自测和磁盘校验通过后，工具将备份默认目录中的 `Csharp` 和 `Mods`，再打开 DMG，由你确认替换。工具只在本机运行，不会发布到 GitHub。

在访达中按 Shift + Command + G，粘贴 `~/Library/Application Support/pvz_trans/构建记录/` 可找到每次生成的 DMG 和「升级前备份」。首次安装没有旧数据时不会生成备份。请勿公开分享含个人存档的文件夹。

如果进入新版后看不到旧进度，先退出，不要创建新档。检查新版是否更改了存档位置或格式。回退时先另存当前数据，再将原版应用和对应备份一起恢复。跨版本的存档格式和 Mod 兼容性由游戏本身决定。

## 首次打开

此版本使用本地签名，未经 Apple 公证。若 macOS 提示无法验证开发者，请先确认来源。在确认应用可信后，可到「系统设置 → 隐私与安全性」找到这款游戏，点「仍要打开」。详见 [Apple 的安全打开指南](https://support.apple.com/zh-cn/102445)。

如果系统提示应用已损坏或含有恶意软件，请停止安装。可从发布页重新下载，或核对同版本的 [SHA256SUMS.txt](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/SHA256SUMS.txt)。自行构建的 DMG 校验值会与发布版不同。

<details>
<summary>可选：核对 GitHub 发布版的下载文件</summary>

新版 Mac 安装包的 SHA-256 为 `2f4b8defeb4825e8796ab3d9d9a5592290e56ba426d979d6a68be38ab2f23707`。

在下载目录打开终端，运行 `shasum -a 256 PvzHybrid-macOS-universal-v0.35.dmg`，将结果与校验文件中同名文件的值比对。

</details>

## 从 Windows 迁移存档

先在 Mac 上启动一次游戏并正常退出，让游戏创建数据目录。迁移前请退出两台电脑上的游戏，分别备份两端的 `Csharp` 文件夹。

1. 在 Windows 文件资源管理器的地址栏输入 `%APPDATA%\Godot\app_userdata\植物大战僵尸杂交版`，复制其中的 `Csharp` 文件夹。
2. 在 Mac 的访达中按 `Shift + Command + G`，前往 `~/Library/Application Support/Godot/app_userdata/植物大战僵尸杂交版/`。
3. 将复制的 `Csharp` 放入该目录，确认存档路径为 `Csharp/save.res`，避免多套一层文件夹。启动游戏核对进度，确认无误前保留备份。

若目录名有差异，请在 `app_userdata` 下按实际游戏目录查找。只想编辑存档时，参见[存档修改器使用方法](../web-tools/README.md#存档位置)。
