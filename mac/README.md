# 植物大战僵尸杂交版 Mac 版安装与存档迁移

[项目首页](../README.md) · [v0.34 发布说明](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34) · [macOS 打包与测试笔记](MIGRATION_NOTES.md)

macOS 12 及以上的 Intel Mac 和 Apple Silicon Mac 使用同一个通用安装包。包内已包含 Godot 和 .NET，无需另外安装运行时。

## 下载和安装

1. 下载并双击打开 [Mac 通用版 DMG](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHybrid-macOS-universal-v0.34.dmg)。
2. 把游戏图标拖到「应用程序」（Applications）文件夹，等复制结束。
3. 推出磁盘映像，从访达的「应用程序」打开游戏。以后直接从这里启动即可。

![新版安装窗口，左侧的游戏图标指向右侧的应用程序文件夹](installer/preview.png)

**从旧版 0.34 更新**　更新时先退出游戏，按访达提示替换旧版。存档保存在独立目录中，建议更新前备份。

## 首次打开

此版本使用本地签名，未经 Apple 公证。若 macOS 提示无法验证开发者，请先确认来源。在确认应用可信后，可到「系统设置 → 隐私与安全性」找到这款游戏，点「仍要打开」。详见 [Apple 的安全打开指南](https://support.apple.com/zh-cn/102445)。

如果系统提示应用已损坏或含有恶意软件，请停止安装。可从发布页重新下载，或核对同版本的 [SHA256SUMS.txt](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/SHA256SUMS.txt)。自行构建的 DMG 校验值会与发布版不同。

<details>
<summary>可选：核对 GitHub 发布版的下载文件</summary>

新版 Mac 安装包的 SHA-256 为 `135f661bcade2c7e667c70f741af7fc64848831fda43d2e090ad850a994af230`。

在下载目录打开终端，运行 `shasum -a 256 PvzHybrid-macOS-universal-v0.34.dmg`，将结果与校验文件中同名文件的值比对。

</details>

## 从 Windows 迁移存档

先在 Mac 上启动一次游戏并正常退出，让游戏创建数据目录。迁移前请退出两台电脑上的游戏，分别备份两端的 `Csharp` 文件夹。

1. 在 Windows 文件资源管理器的地址栏输入 `%APPDATA%\Godot\app_userdata\植物大战僵尸杂交版`，复制其中的 `Csharp` 文件夹。
2. 在 Mac 的访达中按 `Shift + Command + G`，前往 `~/Library/Application Support/Godot/app_userdata/植物大战僵尸杂交版/`。
3. 将复制的 `Csharp` 放入该目录，确认存档路径为 `Csharp/save.res`，避免多套一层文件夹。启动游戏核对进度，确认无误前保留备份。

若目录名有差异，请在 `app_userdata` 下按实际游戏目录查找。只想编辑存档时，参见[存档修改器使用方法](../web-tools/README.md#存档位置)。
