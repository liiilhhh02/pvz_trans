# 植物大战僵尸杂交版 Linux 版下载、运行与构建

[项目首页](../README.md) · [运行要求](#运行) · [自行构建](#构建) · [存档位置](../web-tools/README.md#存档位置)

使用 x86_64 Linux 和 glibc 2.34 或更高版本，下载 [PvzHybrid-linux-x86_64-v0.35.zip](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.35/PvzHybrid-linux-x86_64-v0.35.zip)。解压后运行 `./PvzHybrid.x86_64`。请保留同目录的 PCK 和数据文件夹。

v0.35 在 Ubuntu 22.04 x86_64 容器中通过启动与资源加载测试，使用 Xvfb 和 Mesa llvmpipe 软件渲染。未做实体显卡和关卡通关测试。在线功能需要系统 CA 证书。

## 构建

v0.35 的 Windows DLL 使用 ReadyToRun。请准备同版本 Windows ZIP、Android APK 和 [Godot 4.8 stable 的 Mono 导出模板](https://github.com/godotengine/godot/releases/download/4.8-stable/Godot_v4.8-stable_mono_export_templates.tpz)。在仓库根目录运行以下命令，脚本会按需获取 .NET 10 Linux 运行时。

```bash
python3 linux/package_linux.py --zip PvzHybrid-Windows-v0.35.zip \
  --apk PvzHybrid-Android-v0.35.apk --templates Godot_v4.8-stable_mono_export_templates.tpz \
  --out dist/PvzHybrid-linux-x86_64-v0.35.zip
```

### 旧版 0.30 / 0.34 构建记录

和 iOS 使用同样的两份输入：原版 IL 程序集和原版 pck。区别是桌面 Linux 允许 JIT，不需要 NativeAOT，CLR 直接运行原版程序集，行为和 Windows 一致。

脚本默认读取 0.30 的 pck。构建 0.34 时，将 `ORIG_PCK` 指向对应版本的 pck，并把同版本的 `PlantsVsZombies.dll` 放入 `linux/assets/`。在装有 Godot 4.7.2 mono 的构建机上执行以下命令（当前构建机为 macOS）。

```bash
cd linux
./build_linux.sh
```

> [!IMPORTANT]
> 脚本需要一个 **Godot 重建工程**（`PVZ_REBUILD`，默认 `~/Downloads/pvz-rebuild`），本仓库不包含它：pck 里的 `.cs` 是空占位，没有源码可导出。使用上方发布包可跳过此步骤。

脚本依次做这些事：

1. 如果导出模板里没有 `linux_release.x86_64`，从 `TEMPLATES_TPZ` 解压安装（默认 `$HOME/Downloads/pvz/godot472/templates_full.tpz`）
2. 把 `assets/PlantsVsZombies.dll` 同步到工程，缺 `UseOriginalIl` target 时补上
3. 往 `export_presets.cfg` 注入 Linux 预设（x86_64，`embed_pck=false`）
4. 导出到 `linux/build/linux/`
5. 用原版 pck 覆盖导出的 pck
6. 校验 `data_*_linuxbsd_x86_64/PlantsVsZombies.dll` 的 md5 和原版一致

可用环境变量：`PVZ_REBUILD`、`GODOT_BIN`、`TEMPLATES_TPZ`、`ORIG_PCK`、`OUT`。

## 运行

把整个输出目录拷到 Linux x86_64 机器：

```bash
cd build/linux
./PvzHybrid.x86_64
```

`PvzHybrid.x86_64`、`PvzHybrid.pck`、`data_PlantsVsZombies_linuxbsd_x86_64/` 必须在同一个目录。.NET 运行时已经打包在 `data_*` 里，系统不需要另外安装。

要求：

- x86_64，glibc 2.31 及以上
- X11 或 Wayland，显卡驱动支持 Vulkan 或 OpenGL
- 解压后请预留至少 1 GB 空间

打包分发：

```bash
tar czf PvzHybrid-linux-x86_64.tar.gz -C build/linux .
```

## 验证情况

[v0.34 发布记录](https://github.com/liiilhhh02/pvz_trans/releases/tag/v0.34)确认了 ELF 架构、pck 与程序集的一致性。2026-12-22 云机实测未发现火炬坚果或普通僵尸缺层（Mesa OpenGL 软件渲染；未测实体显卡）。以下为 2026-10-18 的 v0.30 构建记录。

- `PvzHybrid.x86_64` 是 ELF 64-bit LSB executable，x86-64，GNU/Linux 5.15
- `data_PlantsVsZombies_linuxbsd_x86_64/` 包含 `PlantsVsZombies.dll`、`libcoreclr.so`、`libhostfxr.so`
- 程序集 md5 为 `79a144ada57e6aa6b6643c65baade87c`，与原版一致
- pck 已替换为 479MB 原版

如果启动异常，先看显卡驱动和 glibc 版本。

## 与 iOS 的差异

| 项目 | iOS | Linux |
|---|---|---|
| 运行方式 | NativeAOT，禁止 JIT | CoreCLR，JIT |
| 签名 | 必须，免费证书 7 天 | 不需要 |
| 程序集 | 原版 IL 经 ilc 编译 | 原版 IL 直接运行 |
| 分发 | devicectl 安装 | 拷贝目录或 tar.gz |

## 免责声明

本目录只包含构建脚本。游戏资源与程序集的版权归原作者及权利方所有，使用前请确认自己持有原版。因使用本脚本产生的任何后果由使用者自行承担。
