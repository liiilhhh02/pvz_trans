# v0.34 配套工具 · 跨平台 Web 版

《杂交版存档修改器》和《杂交版关卡构建器》的官方包是 **Tauri 2** 应用：

- Windows：x64 PE，前端与 Rust 后端一起编译进 exe；
- Android：arm64 `libtauri_app_lib.so`，同样不能直接在 macOS/Linux 运行。

这里不重写工具，也不伪造后端：把 Tauri v2 嵌在 PE 里的前端资源完整取出来（资产表 + 每个文件独立的 Brotli 流），再补一层浏览器兼容代码，产出两个自包含 Web 包。存档编辑器的写盘、关卡构建器的文件读写都通过浏览器选择/下载完成。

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

## 运行

解压后双击 `start.command`（macOS）、`./start.sh`（Linux）或 `start.bat`（Windows），也可以直接 `python3 serve.py`。启动器在随机本地端口起一个只读 HTTP 服务并打开浏览器。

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

- 这是 **Web 版**，不是原生 `.app` / `.appimage`。要原生包需要官方 Tauri 源码，或另写 Electron/Tauri 外壳并重新实现后端命令。
- 浏览器不能静默写任意路径：保存会下载副本，需要手动覆盖。
- 关卡构建器的最近文件/缓存/模板存在 `localStorage`，换浏览器或清缓存会丢。
- 推荐 Chrome / Edge；Safari / Firefox 走兼容层，未实测。
- 工具前端与资源版权归原作者所有；本目录只包含提取/打包代码和兼容层，构建产物不入库。
