<div align="center">

<img src="docs/banner.png" alt="植物大战僵尸杂交版 · macOS / Linux / iPhone" width="100%">

# 植物大战僵尸杂交版 · 全平台移植

**在 macOS、Linux 和 iPhone 上运行《植物大战僵尸杂交版 0.34》**<br>
使用原版程序集和 pck，配合对应平台的 Godot 4.7 运行时。

[![Release](https://img.shields.io/github/v/release/liiilhhh02/pvz_trans?style=flat-square&label=release&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/releases/latest)
<img src="https://img.shields.io/badge/macOS-12%2B%20Universal-3f8f4a?style=flat-square" alt="macOS 12+ Universal">
<img src="https://img.shields.io/badge/Linux-x86__64-3f8f4a?style=flat-square" alt="Linux x86_64">
<img src="https://img.shields.io/badge/iOS-NativeAOT-3f8f4a?style=flat-square" alt="iOS NativeAOT">
<img src="https://img.shields.io/badge/Godot-4.7%20Mono-478cbf?style=flat-square" alt="Godot 4.7 Mono">
<a href="https://github.com/liiilhhh02/pvz_trans/stargazers"><img src="https://img.shields.io/github/stars/liiilhhh02/pvz_trans?style=flat-square&color=3f8f4a" alt="Stars"></a>

[下载](#下载) · [平台状态](#平台状态) · [原理](#原理) · [常见问题](#常见问题) · [技术笔记](mac/MIGRATION_NOTES.md)

</div>

## 概述

杂交版只有 Windows 版。这个仓库让它在 macOS、Linux 和 iPhone 上运行：

- macOS：DMG，Intel 与 Apple Silicon 通用
- Linux：x86_64 目录，自带 .NET 运行时
- iPhone：NativeAOT 编译，需要自己的 Apple ID 签名

游戏文件不需要修改。原版程序集是纯 IL，pck 未加密且不含原生插件；移植时只替换对应平台的 Godot 运行时。

## 下载

预编译包在 [Releases](https://github.com/liiilhhh02/pvz_trans/releases/latest)。

| 平台 | 文件 | 大小 | 说明 |
|---|---|---|---|
| **macOS 12+**<br>Intel / Apple Silicon | [`PvzHybrid-macOS-universal-v0.34.dmg`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHybrid-macOS-universal-v0.34.dmg) | 367 MB | 挂载后拖进「应用程序」；未公证，首次右键打开 |
| **Linux x86_64** | [`PvzHybrid-linux-x86_64-v0.34.zip`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHybrid-linux-x86_64-v0.34.zip) | 352 MB | 解压后运行 `PvzHybrid.x86_64` |
| **iPhone** | 无预编译包 | — | 需要用自己的 Apple ID 重签，见 [iOS 安装](#ios-真机安装) |

Windows 和 Android 可以直接使用官方原版包。

### 配套工具（Web 版）

官方存档修改器和关卡构建器是 Tauri 应用，这里提供浏览器版。解压后 macOS 双击 `start.command`，Linux 执行 `./start.sh`，Windows 双击 `start.bat`。

| 工具 | 文件 | 大小 | 说明 |
|---|---|---:|---|
| 存档修改器 | [`PvzHE-SaveEditor-v0.34-web.zip`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHE-SaveEditor-v0.34-web.zip) | 261 KB | 选择 `save.res` 编辑；保存为下载副本 |
| 关卡构建器 | [`PvzHE-LevelBuilder-v0.34-web.zip`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHE-LevelBuilder-v0.34-web.zip) | 675 KB | 打开、编辑并另存关卡 JSON |

构建说明见 [`web-tools/`](web-tools/README.md)。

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

构建需要原版 pck 和 `PlantsVsZombies.dll`，仓库不附带游戏资源。

### macOS

1. 下载 DMG，双击挂载，把 App 拖进「应用程序」。
2. 首次打开：右键 → 打开，或执行 `xattr -dr com.apple.quarantine "/Applications/植物大战僵尸杂交版.app"`。

自行打包见 [`mac/MIGRATION_NOTES.md`](mac/MIGRATION_NOTES.md)。

### Linux

```bash
unzip PvzHybrid-linux-x86_64-v0.34.zip -d pvz
cd pvz && ./PvzHybrid.x86_64
```

自行构建见 [`linux/README.md`](linux/README.md)。构建脚本需要一份 Godot 重建工程，仓库不包含。

### iOS 真机安装

```bash
cd ios
./deploy_ios.sh            # 首次完整构建
./deploy_ios.sh --renew    # 证书续签
```

首次安装后到「设置 → 通用 → VPN与设备管理」信任证书。签名和证书问题见 [`ios/README.md`](ios/README.md)。

## 常见问题

<details>
<summary><b>macOS 提示「已损坏，无法打开」/「无法验证开发者」</b></summary>

包是 ad-hoc 签名、未公证。右键 → 打开，或执行 `xattr -dr com.apple.quarantine <App>`；不要点「移到废纸篓」。
</details>

<details>
<summary><b>进游戏黑屏、没声音、缺素材</b></summary>

通常是 pck 不对。确认用的是原版 pck，并且已经替换进包内。
</details>

<details>
<summary><b>需要安装 Godot、.NET 或 CrossOver 吗</b></summary>

玩游戏不需要，发布包自带引擎和 .NET 运行时。只有自己构建时才需要 Godot 4.7.2 mono 与 .NET SDK 9。
</details>

<details>
<summary><b>免费 Apple ID 的 7 天限制</b></summary>

开发证书和描述文件 7 天有效，到期后图标还在但打不开。执行 `./deploy_ios.sh --renew` 重签即可。
</details>

<details>
<summary><b>会不会影响原版、会不会封号</b></summary>

本仓库不修改游戏逻辑，也不注入进程，只替换运行时。联网和登录行为由游戏本身决定。
</details>

脚本在 `mac/`、`linux/`、`ios/`，工具构建在 `web-tools/`，迁移笔记在 `mac/MIGRATION_NOTES.md`。

## 许可证

脚本和文档采用 [GPL-3.0](LICENSE)（SPDX: GPL-3.0-only），复用或分发时需遵守该许可证。游戏本体、素材、程序集、pck，以及从官方工具包中提取的前端不在 GPL-3.0 范围内，权利归各自作者，详见 [NOTICE](NOTICE)。

## 致谢与免责

- 游戏名称、美术和音频归 EA / PopCap；杂交版代码与内容归其作者。
- 本仓库只包含迁移脚本和文档，不包含游戏源码、素材、程序集或 pck。发布包内含原版资源，仅用于个人研究，请勿再分发或商用。
- 请确认自己合法持有原版软件。使用和分发产生的后果由使用者承担。

## English

Run *Plants vs. Zombies Hybrid* 0.34 natively on macOS, Linux x86_64, and iPhone by reusing the original IL assembly and pck and swapping only the Godot runtime. Windows and Android use the official packages. It does not decompile the game or run a VM. Downloads are in Releases; build notes are in `mac/`, `linux/`, and `ios/`.
