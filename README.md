<div align="center">

# 植物大战僵尸杂交版 · Mac / Linux / iPhone

[简体中文](README.md) · [English](README.en.md)

非官方移植，Mac 和 Linux 下载即可运行，无需虚拟机。

[![Release](https://img.shields.io/github/v/release/liiilhhh02/pvz_trans?style=flat-square&label=release&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/releases/latest)
[![Stars](https://img.shields.io/github/stars/liiilhhh02/pvz_trans?style=flat-square&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/stargazers)

<img src="docs/linux-menu.webp" alt="Linux v0.34 游戏主菜单" width="100%">

<sub>Linux · v0.34</sub>

[项目主页](https://liiilhhh02.github.io/pvz_trans/) · [下载](#下载) · [移植原理](#原理) · [Mac v0.30 截图](docs/macos-menu.png)

</div>

## 下载

| 平台 | v0.35 | 安装 |
|---|---|---|
| macOS（Intel 12+ / Apple Silicon 13+） | [DMG · 452 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/PvzHybrid-macOS-universal-v0.35.dmg) | [安装与首次打开](mac/README.md) |
| Linux x86_64（glibc ≥ 2.34） | [ZIP · 358 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/PvzHybrid-linux-x86_64-v0.35.zip) | [运行与构建](linux/README.md) |
| iPhone（iOS 16+） | [自行构建](ios/README.md) | 需要 Mac、Xcode、Apple ID 和 Godot 重建工程 |

[Windows / Android 原版](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.35) · [SHA256 校验文件](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/SHA256SUMS.txt) · [其他版本](https://github.com/liiilhhh02/pvz_trans/releases)

### 快速开始

- **Mac**：双击 DMG，把左侧游戏图标拖到右侧「应用程序」，复制完成后从那里启动。应用未经公证，首次打开参见[安装指南](mac/README.md#首次打开)。
- **Linux**：解压后运行 `./PvzHybrid.x86_64`，保留同目录的 PCK 和数据文件夹。
- **iPhone**：需自行签名，无预编译 IPA；免费 Apple ID 需[每 7 天续签](ios/README.md#证书与续签)。

Mac 和 Linux 包已包含 Godot 和 .NET。自行构建 v0.35 请准备同版本的 Windows ZIP 和 Android APK。

### 配套工具（v0.34）

尚未验证与 v0.35 的兼容性，编辑前请备份存档。用 Python 3 启动，在浏览器里使用。

| 工具（Web 版） | 下载 |
|---|---|
| 存档修改器 | [Save Editor](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-SaveEditor-v0.34-web.zip) |
| 关卡构建器 | [Level Builder](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-LevelBuilder-v0.34-web.zip) |

[启动方法与存档位置](web-tools/README.md) · [Windows → Mac 存档迁移](mac/README.md#从-windows-迁移存档)

## 平台状态

- macOS：v0.35 已针对[部分角色缺层](https://github.com/liiilhhh02/pvz_trans/issues/2)调整着色器，在 Apple Silicon 原生和 Rosetta 下通过启动测试。v0.30 曾偶发启动崩溃。
- Linux：v0.35 在 Ubuntu 22.04 容器中通过启动和资源加载测试。v0.34 在云端 Linux（Mesa OpenGL 软件渲染）通关 1-1、进入 [1-2](docs/linux-gameplay.webp)。
- iPhone：v0.30 真机安装与运行通过；v0.35 未测试。模组编辑器和模拟器不支持。

## 原理

桌面版 v0.35 使用 Windows 包中的 PCK 和 Android APK 中的可移植程序集，搭配 Godot 4.8 和 .NET 10。桌面使用 CoreCLR，iOS 使用 NativeAOT。桌面版将游戏程序集标记为 AnyCPU，Mac 版另在 PCK 副本中修正动画图层判断。

[macOS 移植笔记](mac/MIGRATION_NOTES.md) · [Linux 构建](linux/README.md#构建) · [iOS 实现](ios/README.md#实现说明)

## 许可证

脚本和文档采用 [GPL-3.0-only](LICENSE)。游戏与第三方工具资源归原权利人所有，不在本许可证范围内。发布包仅供合法持有原版的用户个人研究，请勿再分发或商用。详见 [NOTICE](NOTICE)。
