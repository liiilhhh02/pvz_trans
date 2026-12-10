<div align="center">

<img src="docs/banner.png" alt="植物大战僵尸杂交版 · macOS / Linux / iPhone" width="100%">

# 植物大战僵尸杂交版 · 全平台移植

**在 macOS、Linux 和 iPhone 上运行《植物大战僵尸杂交版 0.34》**<br>
使用原版程序集和 pck，配合对应平台的 Godot 4.7 运行时；不需要 CrossOver、虚拟机或串流。

[![Release](https://img.shields.io/github/v/release/liiilhhh02/pvz_trans?style=flat-square&label=release&color=3f8f4a)](https://github.com/liiilhhh02/pvz_trans/releases/latest)
<img src="https://img.shields.io/badge/macOS-12%2B%20Universal-3f8f4a?style=flat-square" alt="macOS 12+ Universal">
<img src="https://img.shields.io/badge/Linux-x86__64-3f8f4a?style=flat-square" alt="Linux x86_64">
<img src="https://img.shields.io/badge/iOS-NativeAOT-3f8f4a?style=flat-square" alt="iOS NativeAOT">
<img src="https://img.shields.io/badge/Godot-4.7%20Mono-478cbf?style=flat-square" alt="Godot 4.7 Mono">
<a href="https://github.com/liiilhhh02/pvz_trans/stargazers"><img src="https://img.shields.io/github/stars/liiilhhh02/pvz_trans?style=flat-square&color=3f8f4a" alt="Stars"></a>

[下载](#下载) · [平台状态](#平台状态) · [实机截图](#实机截图) · [原理](#原理) · [常见问题](#常见问题) · [技术笔记](mac/MIGRATION_NOTES.md)

</div>

## 概述

杂交版只有 Windows 版。这个仓库把游戏带到 macOS、Linux 和 iPhone：

- macOS：DMG，Intel 与 Apple Silicon 通用
- Linux：x86_64 目录，自带 .NET 运行时，不依赖系统 dotnet
- iPhone：用 NativeAOT 编译成真机代码，使用自己的 Apple ID 签名安装

游戏文件不需要修改。`PlantsVsZombies.dll` 是纯托管 IL，`pck` 未加密且不含原生插件；移植时只替换平台相关的 Godot 运行时。

## 下载

预编译包在 [Releases](https://github.com/liiilhhh02/pvz_trans/releases/latest)。

| 平台 | 文件 | 大小 | 说明 |
|---|---|---|---|
| **macOS 12+**<br>Intel / Apple Silicon | [`PvzHybrid-macOS-universal-v0.34.dmg`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHybrid-macOS-universal-v0.34.dmg) | 367 MB | 挂载后拖进「应用程序」。ad-hoc 签名、未公证，首次打开需右键 → 打开 |
| **Linux x86_64** | [`PvzHybrid-linux-x86_64-v0.34.zip`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHybrid-linux-x86_64-v0.34.zip) | 352 MB | 解压后 `./PvzHybrid.x86_64`；可执行文件、pck、`data_*` 目录必须放在一起 |
| **iPhone** | 无预编译包 | — | 免费 Apple ID 的证书 7 天过期，必须用自己的账号重签，见 [iOS 安装](#ios-真机安装) |

> [!NOTE]
> Windows 和 Android 可以直接使用官方原版包，本仓库没有改动这两个平台的包。

### 配套工具（Web 版）

官方的 v0.34 存档修改器与关卡构建器是 Tauri 应用，Windows 版和 Android 版都不能直接在 macOS/Linux 上运行。这里提供基于其前端的浏览器版：解压后 macOS 双击 `start.command`、Linux 执行 `./start.sh`、Windows 双击 `start.bat`。

| 工具 | 文件 | 大小 | 说明 |
|---|---|---:|---|
| 存档修改器 | [`PvzHE-SaveEditor-v0.34-web.zip`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHE-SaveEditor-v0.34-web.zip) | 261 KB | 选择 `save.res` 编辑；保存会下载副本，需手动覆盖原文件 |
| 关卡构建器 | [`PvzHE-LevelBuilder-v0.34-web.zip`](https://github.com/liiilhhh02/pvz_trans/releases/latest/download/PvzHE-LevelBuilder-v0.34-web.zip) | 675 KB | 打开/保存关卡 JSON；配置与模板已内置 |

构建代码、兼容层与限制见 [`web-tools/`](web-tools/README.md)。

## 平台状态

| 平台 | 状态 | 验证情况 |
|---|---|---|
| macOS 12+（Universal） | 已实测 | 0.26.1 / 0.28.1 / 0.29 / 0.30 / 0.34 五个版本打包通过；0.34 启动自测通过（hostfxr → .NET → GodotPlugins → 游戏代码）；0.30 连续 8 次冷启动均成功，断网启动和挂机 600 秒正常；0.30 的 DMG 从只读卷运行通过 |
| Linux x86_64（glibc ≥ 2.31） | 构建已验证 | 产物为 ELF x86-64，程序集 md5 与原版一致，pck 已替换为原版；作者手上没有 Linux 主机，尚未实机启动 |
| iPhone 真机（iOS 16+） | 已实测（0.30） | 2026-10-18 在 iPhone 17 Pro Max 上：NativeAOT 发布、xcodebuild、`devicectl` 安装与启动均成功；0.34 未重新做真机验证 |
| iOS 模拟器 | 不支持 | 模拟器 Metal 不支持 image cube arrays，Godot Metal 渲染器起不来 |
| Windows / Android | 原版即可 | 本仓库未修改 |

已知问题：

- macOS 上偶发启动崩溃（`.ips` 显示 SIGBUS 在 .NET 终结器线程回调引擎原生码），调试期 10 次左右出现 1 次，随后 10 轮连续测试未复现；没有游戏源码，暂时无法进一步定位。
- iOS 上游戏内的模组编辑器不可用：它依赖 Roslyn 运行时编译，NativeAOT 不支持动态代码生成。基础游戏仍可正常游玩。
- 所有包都未做 Apple 公证，跨机分发只能右键打开。

## 实机截图

<div align="center">

<img src="docs/macos-menu.png" alt="macOS 上运行的《植物大战僵尸杂交版》主菜单" width="100%">

<sub>macOS 0.30 实机运行：系统原生窗口，直接加载原版 pck</sub>

</div>

## 原理

Godot 的导出产物可以分成游戏数据、托管程序集和平台运行时三层。前两层是跨平台的：

1. `PlantsVsZombies.dll` 是纯 IL（`IlOnly=true`、`ImplMap=0`），AssemblyRef 里没有 Windows 专有程序集。在 0.30 上，Windows 版和 Android 版只差 21 字节：PE machine、时间戳和 MVID。程序集里没有平台分支。
2. `pck` 未加密，也没有 `.dll`、`.so` 或 `.gdextension`。场景、贴图、字体和配置都能被其他平台的 Godot 4.7 读取，文件本身不需要改。
3. 桌面平台可以直接用 CoreCLR 运行原版 IL；iOS 不允许 JIT，所以用 NativeAOT 编译成 `ios-arm64`。
4. macOS 上需要修改程序集的 PE machine：从 `0x8664`/`0xaa64` 改成 AnyCPU（`0x14C`），否则 CoreCLR 会以 `0x80132006` 拒绝绑定。只改文件头，IL 不变。

更完整的验证过程、数据目录结构和日志排错见 [`mac/MIGRATION_NOTES.md`](mac/MIGRATION_NOTES.md)。

## 快速开始

### macOS

1. 下载 DMG，双击挂载，把 App 拖进「应用程序」。
2. 首次打开：右键 → 打开（或 `xattr -dr com.apple.quarantine "/Applications/植物大战僵尸杂交版.app"`）。

要求 macOS 12+。不要用 Windows 工具重新打包，否则会丢失符号链接和权限，打开时提示「已损坏」。

<details>
<summary><b>从源包重新打包（换版本 / 自定义）</b></summary>

需要 Windows 导出 zip + Android APK（或只用 zip），脚本会自动下载引擎模板和 .NET 运行时：

```bash
cd mac
python3 port_pvz_mac.py --zip 0.34.zip --apk 0.34.APK --dmg --dmg-format ULMO
```

`--inspect` 只体检不出包，`--offline` 复用缓存，`--universal` 产出 Intel + Apple Silicon 通用包。
</details>

### Linux

用发布包：

```bash
unzip PvzHybrid-linux-x86_64-v0.34.zip -d pvz
cd pvz && ./PvzHybrid.x86_64
```

从源码构建：

```bash
cd linux
./build_linux.sh          # 需要 Godot 4.7.2 mono；缺少 Linux 导出模板会自动安装
```

> [!IMPORTANT]
> `build_linux.sh` 和 `deploy_ios.sh` 都需要一份 **Godot 重建工程**（`project.godot`、`PlantsVsZombies.csproj`、`.sln`、导出预设）。这份工程不在本仓库里，因为 pck 中的 `.cs` 是空占位、没有源码。脚本用 `PVZ_REBUILD` 指向工程根目录（默认 `~/Downloads/pvz-rebuild`）。只想要成品的话，用发布包即可。

### iOS 真机安装

前置：macOS + Xcode（已登录 Apple ID）+ Godot 4.7.2 mono + .NET SDK 9 + 一份重建工程。

```bash
cd ios
./deploy_ios.sh            # 首次完整构建，2-3 分钟
./deploy_ios.sh --renew    # 免费证书 7 天过期后续签，约 30 秒
```

首次安装后到「设置 → 通用 → VPN与设备管理」信任证书。续签请保持设备连接并解锁，不要先删 App，覆盖安装会保留存档。

细节、签名排错与证书限制见 [`ios/README.md`](ios/README.md)。

## 需要自备的文件

仓库不附带游戏资源。从原版 Windows 发布包中取：

```
植物大战僵尸杂交版发布版0.34.0.Csharp.pck          # 约 559 MB，用 ORIG_PCK 指定
data_PlantsVsZombies_windows_x86_64/PlantsVsZombies.dll
```

DLL 放到 `ios/assets/` 和 `linux/assets/`（两处可以是同一个文件）。

pck 要用原版那份。自己从工程导出的 pck 只有 61 MB 左右，缺素材，进游戏会黑屏。

## 常见问题

<details>
<summary><b>macOS 提示「已损坏，无法打开」/「无法验证开发者」</b></summary>

包是 ad-hoc 签名、未公证。右键 → 打开，或执行 `xattr -dr com.apple.quarantine <App>`；不要点「移到废纸篓」。
</details>

<details>
<summary><b>进游戏黑屏、没声音、缺素材</b></summary>

通常是 pck 不对：确认用的是原版约 559 MB 的 pck，并且已经替换进包内（macOS 是 `Contents/Resources/<exe>.pck`）。
</details>

<details>
<summary><b>需要安装 Godot、.NET 或 CrossOver 吗</b></summary>

玩游戏不需要，发布包自带引擎和 .NET 运行时。只有自己构建时才需要 Godot 4.7.2 mono 与 .NET SDK 9。
</details>

<details>
<summary><b>免费 Apple ID 的 7 天限制</b></summary>

开发证书和描述文件都是 7 天有效，到期后图标还在但打不开。执行 `./deploy_ios.sh --renew` 重签即可。免费账号同时最多 3 个自签 App、每周最多 10 个 App ID。
</details>

<details>
<summary><b>升级到新版本（如 0.35）</b></summary>

macOS：换 zip/APK 重跑 `port_pvz_mac.py`。iOS / Linux：替换 pck 与 DLL 后重新构建。目前测过的五个版本使用相同的引擎、.NET 版本和目录结构，脚本可以直接复用。
</details>

<details>
<summary><b>会不会影响原版、会不会封号</b></summary>

本仓库不修改游戏逻辑，也不注入进程，只替换运行时。联网和登录行为由游戏本身决定；在 macOS 0.30 上断网启动可以进入游戏。
</details>

## 目录

| 路径 | 内容 |
|---|---|
| [`mac/`](mac/) | 打包 `.app` / DMG、稳定性自测、包体检工具，以及迁移笔记 |
| [`ios/`](ios/) | 真机安装与重签脚本、原版 IL 的 MSBuild target、日志抓取 |
| [`linux/`](linux/) | Linux x86_64 构建脚本 |
| [`docs/`](docs/) | 仓库头图、社交预览图与实机截图 |

脚本未声明开源许可证（默认保留所有权利）。要复用或分发脚本，请先开 Issue 联系作者。

## 致谢与免责

- 《植物大战僵尸》的名称、美术、音频等权利归 EA / PopCap 所有；杂交版的代码与内容归其作者所有。
- 本仓库只包含迁移脚本与文档，不包含游戏源码、素材、程序集或 pck。发布页中的整合包内含原版资源，仅用于个人迁移研究，请勿再分发或商用。
- 使用前请确认你已合法持有原版软件。编译、安装、分发的行为及其后果由使用者自行承担。

## English

Run *Plants vs. Zombies Hybrid* 0.34 natively on macOS (Universal), Linux x86_64, and iPhone. The game's managed assembly is pure IL with no P/Invoke, and its `.pck` is unencrypted. This project reuses both and swaps only the platform-specific Godot runtime; it does not decompile the game, run a VM, or stream it. Grab the macOS DMG or Linux build from Releases. The iOS build needs re-signing with your own Apple ID via NativeAOT. Build scripts and notes live in `mac/`, `linux/`, and `ios/`.
