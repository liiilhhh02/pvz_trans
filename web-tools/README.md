# 植物大战僵尸杂交版存档修改器与关卡构建器（Web 版）

[项目首页](../README.md) · [存档位置](#存档位置) · [自行构建](#构建) · [使用限制](#限制)

在 macOS、Linux 或 Windows 上安装 Python 3，下载所需的 0.34 工具并解压，按[运行说明](#运行)在本地浏览器中打开。

- [下载存档修改器（Save Editor）](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-SaveEditor-v0.34-web.zip) 可读取 `save.res`。保存时浏览器会下载新副本。
- [下载关卡构建器（Level Builder）](https://github.com/liiilhhh02/pvz_trans/releases/download/v0.34/PvzHE-LevelBuilder-v0.34-web.zip) 可打开内置模板或已有的关卡 JSON，编辑后另存为新文件。

## 运行

Mac 用户双击 `start.command`，Linux 用户在终端执行 `./start.sh`，Windows 用户双击 `start.bat`。也可以在解压目录执行 `python3 serve.py`。启动器在随机本地端口起一个只读 HTTP 服务并打开浏览器。

## 存档位置

先退出游戏，备份原来的 `save.res`，再在存档修改器中点击「选择存档」。常见路径如下。

| 系统 | 存档文件 |
|---|---|
| macOS | `~/Library/Application Support/Godot/app_userdata/植物大战僵尸杂交版/Csharp/save.res` |
| Linux | `~/.local/share/godot/app_userdata/植物大战僵尸杂交版/Csharp/save.res` |
| Windows | `%APPDATA%\Godot\app_userdata\植物大战僵尸杂交版\Csharp\save.res` |

保存后，重新导入下载的副本核对修改结果。确认无误后，将副本命名为 `save.res` 并放回原位置，再启动游戏。若要从 Windows 转到 Mac，请参见[迁移存档](../mac/README.md#从-windows-迁移存档)。

## Web 版原理

《杂交版存档修改器》和《杂交版关卡构建器》的官方包是 **Tauri 2** 应用：

- Windows：x64 PE，前端与 Rust 后端一起编译进 exe；
- Android：arm64 `libtauri_app_lib.so`，同样不能直接在 macOS/Linux 运行。

做法是从官方包里取出 Tauri v2 的前端资源（资产表 + 每个文件独立的 Brotli 流），再补一层浏览器兼容代码，生成两个 Web 包。工具本身的逻辑没有改；存档编辑器的写盘、关卡构建器的文件读写由浏览器的选择和下载完成。

## 输入

| 文件 | 用途 |
|---|---|
| `杂交版存档修改器v0.34.zip` | 取 `杂交版存档修改器.exe` 中嵌入的前端 |
| `杂交版关卡构建器v0.34.zip` | 取 `pvzhe-level-builder.exe` 中嵌入的前端与 `config/` |

Android APK 不需要：Web 版使用同一份前端，不依赖 arm64 后端。

## 构建

```bash
pip install brotli
python3 web-tools/build.py \
  --save-zip ~/Downloads/杂交版存档修改器v0.34.zip \
  --level-zip ~/Downloads/杂交版关卡构建器v0.34.zip
```

产物在 `dist/web-tools/`（已被 `.gitignore` 忽略）：

```
PvzHE-SaveEditor-v0.34-web.zip
PvzHE-LevelBuilder-v0.34-web.zip
```

## 实现

- `extract_tauri.py`：解析 PE 节表与 Tauri 的 `(path_ptr, path_len, data_ptr, data_len)` 资产表，把每个 Brotli 流解到原路径。
- `shims/fs-shim.js`（存档编辑器）：用 `<input type=file>` 和下载实现 `showOpenFilePicker` / `showSaveFilePicker`；写入后更新句柄内容，保证工具保存后重新读取拿到的是新数据。
- `shims/tauri-shim.js`（关卡构建器）：用浏览器 API 实现前端调用的 Tauri 命令——配置文件、文件选择/读写、用户配置、缓存、快照、模板与保存确认框。
- `serve.py`：静态服务 + 自动打开浏览器，避免 `file://` 下绝对路径和 ES module 的限制。

## 验证

- 存档编辑器：载入真实 156,321 B `save.res`，金币 +1 后保存；下载文件同为 156,321 B、仅 1 字节差异；重新导入后数值保持。
- 关卡构建器：打开内置 `default.json`，改关卡名后另存；输出 JSON 的 `LevelName` 为新值。
- 两个包最终解压运行、`unzip -t`、`shasum -c` 均通过。

## 限制

- 目前提供的是 Web 版，原生 `.app` / `.appimage` 需要官方 Tauri 源码，或者另写 Electron/Tauri 外壳并重新实现后端命令。
- 浏览器不能静默写任意路径：保存会下载副本，需要手动覆盖。
- 关卡构建器的最近文件/缓存/模板存在 `localStorage`，换浏览器或清缓存会丢。
- 推荐 Chrome / Edge；Safari / Firefox 走兼容层，未实测。
- 工具前端与资源版权归原作者所有；本目录只包含提取/打包代码和兼容层，构建产物不入库。
