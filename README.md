<div align="center">

<img src="docs/banner.png" alt="植物大战僵尸杂交版 · macOS / Linux / iPhone" width="100%">

# 植物大战僵尸杂交版（PvZ Hybrid）· Mac、Linux 与 iPhone 安装指南

**Plants vs. Zombies Hybrid 0.34** 的非官方跨平台移植项目。<br>
Mac 和 Linux 可直接下载运行，iPhone 需要自行构建和签名。

[![Release](https://img.shields.io/github/v/release/liiilhhh02/pvz_trans?style=flat-square&label=release&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/releases/latest)
<img src="https://img.shields.io/badge/macOS-12%2B%20Universal-3f8f4a?style=flat-square" alt="macOS 12+ Universal">
<img src="https://img.shields.io/badge/Linux-x86__64-3f8f4a?style=flat-square" alt="Linux x86_64">
<img src="https://img.shields.io/badge/iOS-NativeAOT-3f8f4a?style=flat-square" alt="iOS NativeAOT">
<img src="https://img.shields.io/badge/Godot-4.7%20Mono-478cbf?style=flat-square" alt="Godot 4.7 Mono">
<a href="https://github.com/liiilhhh02/pvz_trans/stargazers"><img src="https://img.shields.io/github/stars/liiilhhh02/pvz_trans?style=flat-square&color=3f8f4a" alt="Stars"></a>

[项目主页](https://liiilhhh02.github.io/pvz_trans/) · [下载](#下载) · [安装步骤](#快速开始) · [平台状态](#平台状态) · [存档与关卡工具](web-tools/README.md) · [常见问题](#常见问题) · [移植原理](#原理) · [English](#english)

</div>

## 概述

《植物大战僵尸杂交版》Mac 版提供通用 DMG，支持 Intel 和 Apple Silicon。Mac 版和 Linux 版都自带 Godot 和 .NET 运行时，无需 CrossOver 或 Windows 虚拟机。

## 下载

下表对应 [v0.34 发布说明](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34)。可用同一版本的 [SHA256SUMS.txt](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/SHA256SUMS.txt) 核对下载文件。其他版本见 [全部发行版](https://github.com/liiilhhh02/pvz_trans/releases)。

| 平台 | 0.34 下载 | 安装说明 |
|---|---|---|
| macOS 12+（Intel / Apple Silicon） | [Mac 通用版 DMG · 367 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHybrid-macOS-universal-v0.34.dmg) | [安装、首次打开与存档迁移](mac/README.md) |
| Linux x86_64（glibc ≥ 2.31） | [Linux ZIP · 352 MiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHybrid-linux-x86_64-v0.34.zip) | [解压运行与系统要求](linux/README.md) |
| iPhone（iOS 16+） | 无预编译 IPA | [真机构建、签名与续签](ios/README.md) |

Windows 和 Android 用户可在 [v0.34 发布页](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34) 找到原版 ZIP 和 APK。

### 配套工具（Web 版）

在 macOS、Linux 或 Windows 上解压后，使用 Python 3 启动本地服务，在浏览器中操作。详见[启动方法和存档位置](web-tools/README.md)。

| 工具 | 0.34 下载 | 用途 |
|---|---|---|
| 存档修改器 | [Save Editor ZIP · 260 KiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-SaveEditor-v0.34-web.zip) | 编辑 `save.res`，保存时下载新副本 |
| 关卡构建器 | [Level Builder ZIP · 674 KiB](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-LevelBuilder-v0.34-web.zip) | 打开、编辑并另存关卡 JSON |

## 平台状态

| 平台 | 状态 | 验证情况 |
|---|---|---|
| macOS 12+（Universal） | 已实测 | 0.34 启动自测通过；0.30 做过稳定性测试 |
| Linux x86_64（glibc ≥ 2.31） | 构建已验证 | pck 和程序集与原版一致；没有 Linux 主机，未实机启动 |
| iPhone 真机（iOS 16+） | 已实测（0.30） | 真机安装和启动通过；0.34 未重测；模拟器不支持 |
| Windows / Android | 原版即可 | 未修改 |

已知问题：

- macOS 偶发启动崩溃，后续测试未复现；没有游戏源码，暂时无法定位。
- iOS 模组编辑器不可用，基础游戏正常。

## 实机截图

<div align="center">

<img src="docs/macos-menu.png" alt="macOS 上运行的《植物大战僵尸杂交版》主菜单" width="100%">

<sub>macOS 0.30 实机运行：系统原生窗口，直接加载原版 pck</sub>

</div>

## 原理

Godot 导出包分为游戏数据、托管程序集和平台运行时。前两层是跨平台的：

- `PlantsVsZombies.dll` 是纯 IL，没有 P/Invoke，也不含平台分支。
- `pck` 未加密，没有原生插件，其他平台的 Godot 4.7 可以直接读取。
- 桌面用 CoreCLR 运行原版 IL，iOS 用 NativeAOT。macOS 还需要把程序集标记为 AnyCPU，否则运行时拒绝加载。

验证过程、数据目录和日志排错在 [`mac/MIGRATION_NOTES.md`](mac/MIGRATION_NOTES.md)。

## 快速开始

使用 Mac 或 Linux 发布包可跳过构建。自行构建需准备合法取得的原版文件，仓库不附带游戏资源。

### macOS

1. 下载 [Mac 版 DMG](#下载)，双击挂载，把应用拖进「应用程序」。
2. 此版本未公证。首次打开前请核对来源和校验值，详见 [Mac 安装与排错](mac/README.md)。

自行打包见 [macOS 移植笔记](mac/MIGRATION_NOTES.md)。

### Linux

下载 [Linux 版 ZIP](#下载)，在下载目录执行以下命令，保留解压后的完整目录。

```bash
unzip PvzHybrid-linux-x86_64-v0.34.zip -d pvz
cd pvz && ./PvzHybrid.x86_64
```

自行构建见 [`linux/README.md`](linux/README.md)。构建脚本需要一份 Godot 重建工程，仓库不包含。

### iOS 真机安装

iPhone 用户需在 Mac 上准备 Xcode、Apple ID 和自备的 Godot 重建工程。请先按 [iOS 构建依赖](ios/README.md#依赖) 设置同版本的 pck 和程序集，再执行脚本。

```bash
cd ios
./deploy_ios.sh            # 首次完整构建
./deploy_ios.sh --renew    # 证书续签
```

首次安装后到「设置 → 通用 → VPN与设备管理」信任证书。签名和证书问题见 [`ios/README.md`](ios/README.md)。

## 常见问题

### iPhone 有可以直接安装的 IPA 吗？

没有。本项目提供 [iOS 构建和安装脚本](ios/README.md)，需要自备重建工程并使用自己的 Apple ID 签名。0.30 已在真机上验证，0.34 尚未重测。

### Mac 和 Linux 的存档在哪里？

游戏进度保存在 `Csharp/save.res`。请先退出游戏并备份原文件，再按[各系统存档路径](web-tools/README.md#存档位置)查找。要从 Windows 转到 Mac，参见[迁移存档](mac/README.md#从-windows-迁移存档)。

### macOS 提示「已损坏，无法打开」/「无法验证开发者」

Mac 包采用 ad-hoc 签名，未经 Apple 公证。先核对下载文件和来源，参见 [Mac 首次打开](mac/README.md#首次打开)。

### 进入游戏后黑屏、没声音或缺少素材怎么办？

请检查游戏资源文件是否完整。使用 Linux 发布包时，请保留解压后的目录结构。自行构建时，请确认打包的 pck 与程序集来自同一版本。

### 需要安装 Godot、.NET 或 CrossOver 吗？

使用 Mac 和 Linux 发布包无需额外安装这三项。自行构建请查看对应平台的依赖说明。

### 免费 Apple ID 的 7 天限制

免费账号安装的应用可能在 7 天后无法打开。保留原应用，在 `ios/` 目录中执行 `./deploy_ios.sh --renew`，详见[续签步骤](ios/README.md#证书与续签)。

### 会不会影响原版或导致封号？

本仓库不修改游戏逻辑，也不注入进程，只替换运行时。联网和登录行为由游戏本身决定。

## 许可证

脚本和文档采用 [GPL-3.0](LICENSE)（SPDX: GPL-3.0-only），复用或分发时需遵守该许可证。游戏本体、素材、程序集、pck，以及从官方工具包中提取的前端不在 GPL-3.0 范围内，权利归各自作者，详见 [NOTICE](NOTICE)。

## 致谢与免责

- 游戏名称、美术和音频归 EA / PopCap；杂交版代码与内容归其作者。
- 本仓库只包含迁移脚本和文档，不包含游戏源码、素材、程序集或 pck。发布包内含原版资源，仅用于个人研究，请勿再分发或商用。
- 请确认自己合法持有原版软件。使用和分发产生的后果由使用者承担。

## English

### Plants vs. Zombies Hybrid for Mac, Linux and iPhone

This unofficial port runs PvZ Hybrid with the original game data and a native Godot runtime. The [v0.34 release](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34) includes desktop builds with .NET bundled. No Windows VM or CrossOver is required.

- **[macOS 12+](mac/README.md)** — Download the universal DMG for Intel and Apple Silicon. Open the disk image and drag the app into Applications. The app is ad-hoc signed and has not been notarized.
- **[Linux x86_64](linux/README.md)** — Extract the Linux ZIP and run `./PvzHybrid.x86_64` from the extracted directory. Keep the data folder and PCK alongside the executable. The build was checked but has not been run on Linux.
- **[iPhone](ios/README.md)** — No prebuilt IPA is available. You need a Mac, Xcode, your own Apple ID and a reconstructed Godot project. Only v0.30 has been tested on a physical iPhone.
- **[Save editor and level builder](web-tools/README.md)** — Run the tools locally with Python 3 and a browser. Back up `save.res` before editing.

The scripts and documentation are licensed under [GPL-3.0-only](LICENSE). Game assets and third-party tool resources are excluded. See [NOTICE](NOTICE).
