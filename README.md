<div align="center">

<img src="docs/banner.png" alt="植物大战僵尸杂交版" width="100%">

# 植物大战僵尸杂交版 · Mac / Linux / iPhone

非官方移植，Mac 和 Linux 下载即可运行，无需虚拟机。

[![Release](https://img.shields.io/github/v/release/liiilhhh02/pvz_trans?style=flat-square&label=release&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/releases/latest)
[![Stars](https://img.shields.io/github/stars/liiilhhh02/pvz_trans?style=flat-square&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/stargazers)

[项目主页](https://liiilhhh02.github.io/pvz_trans/) · [下载](#下载) · [移植原理](#原理) · [English](#english)

</div>

## 下载

| 平台 | v0.34 | 安装 |
|---|---|---|
| macOS 12+（Intel / Apple Silicon） | [DMG · 447 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHybrid-macOS-universal-v0.34.dmg) | [安装与首次打开](mac/README.md) |
| Linux x86_64（glibc ≥ 2.31） | [ZIP · 352 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHybrid-linux-x86_64-v0.34.zip) | [运行与构建](linux/README.md) |
| iPhone（iOS 16+） | [自行构建](ios/README.md) | 需要 Mac、Xcode、Apple ID 和 Godot 重建工程 |

[Windows / Android 原版](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34) · [SHA256 校验文件](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/SHA256SUMS.txt) · [其他版本](https://github.com/liiilhhh02/pvz_trans/releases)

### 快速开始

- **Mac**：双击 DMG，把左侧游戏图标拖到右侧「应用程序」，复制完成后从那里启动。应用未经公证，首次打开参见[安装指南](mac/README.md#首次打开)。
- **Linux**：解压后运行 `./PvzHybrid.x86_64`，保留同目录的 PCK 和数据文件夹。
- **iPhone**：需自行签名，无预编译 IPA；免费 Apple ID 需[每 7 天续签](ios/README.md#证书与续签)。

Mac 和 Linux 包已包含 Godot 和 .NET。自行构建请准备同版本的原版 PCK 和程序集。

### 配套工具

用 Python 3 启动，在浏览器里使用。

| 工具（Web 版） | 下载 |
|---|---|
| 存档修改器 | [Save Editor](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-SaveEditor-v0.34-web.zip) |
| 关卡构建器 | [Level Builder](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-LevelBuilder-v0.34-web.zip) |

[启动方法与存档位置](web-tools/README.md) · [Windows → Mac 存档迁移](mac/README.md#从-windows-迁移存档)

## 实机截图

<img src="docs/macos-menu.png" alt="macOS 上运行的植物大战僵尸杂交版 0.30" width="100%">

<sub>macOS · v0.30</sub>

## 平台状态

- macOS：v0.34 新包已针对[部分角色缺层](https://github.com/liiilhhh02/pvz_trans/issues/2)调整着色器，启动自测通过。v0.30 曾偶发启动崩溃。
- Linux：v0.34 在云端 Linux（Mesa OpenGL 软件渲染）通关 1-1、进入 1-2。
- iPhone：v0.30 真机安装与运行通过；v0.34 未重测。模组编辑器和模拟器不支持。

## 原理

使用原版 PCK 和 IL 程序集，配合各平台的 Godot 4.7 与 .NET 运行。桌面使用 CoreCLR，iOS 使用 NativeAOT。Mac 版将程序集标记为 AnyCPU，并在 PCK 副本中修正动画图层判断。

[macOS 移植笔记](mac/MIGRATION_NOTES.md) · [Linux 构建](linux/README.md#构建) · [iOS 实现](ios/README.md#实现说明)

## 许可证

脚本和文档采用 [GPL-3.0-only](LICENSE)。游戏与第三方工具资源归原权利人所有，不在本许可证范围内。发布包仅供合法持有原版的用户个人研究，请勿再分发或商用。详见 [NOTICE](NOTICE)。

## English

Unofficial port of Plants vs. Zombies Hybrid for Mac, Linux and iPhone. The [v0.34 release](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34) bundles Godot and .NET for desktop.

- [Mac (Intel / Apple Silicon)](mac/README.md): universal DMG, not notarized.
- [Linux x86_64](linux/README.md): extract and run `./PvzHybrid.x86_64`. Keep the PCK and data folder together. Tested with Mesa software OpenGL.
- [iPhone](ios/README.md): build and sign on a Mac; no prebuilt IPA. v0.30 was tested on a device.
- [Save editor / level builder](web-tools/README.md): browser tools, launched locally with Python 3.

[License](LICENSE) · [Third-party notice](NOTICE)
