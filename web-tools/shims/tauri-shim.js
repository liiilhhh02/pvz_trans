/* Minimal Tauri v2 backend for the level builder's browser build.
   Implements only the commands the frontend calls; file picks use <input type=file>
   and saves use a download, so it works in any modern browser. */
(() => {
  if (window.__TAURI_INTERNALS__) return;

  const files = new Map();
  let seq = 0;
  const LS = "pvzhe-level-builder:";

  const readLS = (key, fallback = null) => {
    try {
      const raw = localStorage.getItem(LS + key);
      return raw === null ? fallback : JSON.parse(raw);
    } catch {
      return fallback;
    }
  };
  const writeLS = (key, value) => {
    try {
      localStorage.setItem(LS + key, JSON.stringify(value));
      return true;
    } catch {
      return false;
    }
  };
  const delLS = (key) => {
    try {
      localStorage.removeItem(LS + key);
    } catch {}
  };

  const fakePath = (name) => {
    const id = `browser://${++seq}/${encodeURIComponent(name || "level.json")}`;
    return id;
  };

  function pickFile(options = {}) {
    return new Promise((resolve) => {
      const input = document.createElement("input");
      input.type = "file";
      input.accept = options.filters?.[0]?.extensions?.map((e) => "." + e).join(",") || ".json,application/json";
      input.style.display = "none";
      document.body.appendChild(input);
      input.addEventListener("change", () => {
        const file = input.files && input.files[0];
        input.remove();
        if (!file) return resolve(null);
        const path = fakePath(file.name);
        files.set(path, file);
        resolve(path);
      });
      input.click();
    });
  }

  function downloadText(name, text) {
    const blob = new Blob([text], { type: "application/json;charset=utf-8" });
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = name || "level.json";
    a.style.display = "none";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 4000);
  }

  async function readText(path) {
    const file = files.get(path);
    if (!file) throw new Error(`无法读取文件：${path}`);
    return await file.text();
  }

  async function readBinary(path) {
    const file = files.get(path);
    if (!file) throw new Error(`无法读取文件：${path}`);
    return Array.from(new Uint8Array(await file.arrayBuffer()));
  }

  function fileName(path) {
    try {
      const u = new URL(path);
      return decodeURIComponent(u.pathname.split("/").pop() || "level.json");
    } catch {
      return String(path).split(/[/\\]/).pop() || "level.json";
    }
  }

  function saveDialog(options = {}) {
    // A browser cannot silently overwrite a chosen file; hand back a virtual path
    // and let save_file_to_path trigger a normal download.
    return Promise.resolve(fakePath(fileName(options.defaultPath || "level.json")));
  }

  async function saveText(path, content) {
    const file = files.get(path);
    if (file && file.__handle && file.__handle.createWritable) {
      const w = await file.__handle.createWritable();
      await w.write(content);
      await w.close();
      return null;
    }
    downloadText(fileName(path), content);
    return null;
  }

  function confirmDialog(action) {
    return new Promise((resolve) => {
      const overlay = document.createElement("div");
      overlay.style.cssText =
        "position:fixed;inset:0;background:rgba(0,0,0,.45);display:flex;align-items:center;justify-content:center;z-index:999999;font:14px/1.5 system-ui,sans-serif";
      const box = document.createElement("div");
      box.style.cssText =
        "background:#fff;color:#222;border-radius:10px;padding:20px 22px;min-width:320px;box-shadow:0 12px 40px rgba(0,0,0,.3)";
      box.innerHTML = `<div style="font-size:16px;font-weight:600;margin-bottom:8px">未保存的修改</div><div style="color:#555;margin-bottom:16px">当前关卡有未保存的修改，是否保存？</div>`;
      const row = document.createElement("div");
      row.style.cssText = "display:flex;gap:8px;justify-content:flex-end";
      for (const [label, value, primary] of [
        ["取消", "Cancel", false],
        ["不保存", "DontSave", false],
        ["保存", "Save", true],
      ]) {
        const b = document.createElement("button");
        b.textContent = label;
        b.style.cssText = `padding:6px 14px;border-radius:6px;border:1px solid #ccc;cursor:pointer;${
          primary ? "background:#2563eb;color:#fff;border-color:#2563eb" : "background:#fff;color:#222"
        }`;
        b.onclick = () => {
          overlay.remove();
          resolve(value);
        };
        row.appendChild(b);
      }
      box.appendChild(row);
      overlay.appendChild(box);
      document.body.appendChild(overlay);
    });
  }

  function invoke(cmd, args = {}) {
    switch (cmd) {
      case "load_default_data":
        return fetch("/config/default.json").then((r) => r.json());
      case "load_options":
        return fetch("/config/options.json").then((r) => r.json());
      case "load_templates":
        return fetch("/config/templates.json").then((r) => r.json());
      case "load_validate_script":
        return fetch("/config/validate.js").then((r) => r.text());

      case "read_text_file_from_path":
        return readText(args.filePath);
      case "read_binary_file_from_path":
        return readBinary(args.filePath);
      case "save_file_to_path":
        return saveText(args.filePath, args.content);

      case "show_save_confirm_dialog":
        return confirmDialog(args.action);

      case "load_user_config":
        return Promise.resolve(readLS("user-config", {}));
      case "save_user_config":
        writeLS("user-config", args.config);
        return Promise.resolve(null);

      case "load_cache_data":
        return Promise.resolve(readLS("cache", null));
      case "save_cache_data":
        writeLS("cache", args.data);
        return Promise.resolve(null);

      case "load_config_snapshot":
        return Promise.resolve(readLS("snapshot", null));
      case "save_config_snapshot":
        writeLS("snapshot", args.snapshot);
        return Promise.resolve(null);
      case "load_snapshot_item":
        return Promise.resolve(readLS("snapshot:" + args.id, null));
      case "save_snapshot_item":
        writeLS("snapshot:" + args.id, args.snapshot);
        return Promise.resolve(null);
      case "delete_snapshot_item":
        delLS("snapshot:" + args.id);
        return Promise.resolve(null);

      case "load_zombie_distribution_templates":
        return Promise.resolve(readLS("zombie-templates", []));
      case "save_zombie_distribution_templates":
        writeLS("zombie-templates", args.templates);
        return Promise.resolve(null);
      case "load_preset_packet_probability_templates":
        return Promise.resolve(readLS("probability-templates", []));
      case "save_preset_packet_probability_templates":
        writeLS("probability-templates", args.templates);
        return Promise.resolve(null);

      case "plugin:dialog|open":
        return pickFile(args.options || {});
      case "plugin:dialog|save":
        return saveDialog(args.options || {});
      case "plugin:dialog|message":
        alert(args.message || "");
        return Promise.resolve(null);
      case "plugin:dialog|confirm":
        return Promise.resolve(confirm(args.message || ""));
      case "plugin:opener|open_url":
        window.open(args.url, "_blank", "noopener");
        return Promise.resolve(null);
      case "plugin:app|version":
        return Promise.resolve("0.34.0");
      case "plugin:app|name":
        return Promise.resolve("pvzhe-level-builder");
      case "plugin:os|platform":
        return Promise.resolve("web");
      default:
        if (cmd.startsWith("plugin:window|") || cmd.startsWith("plugin:webview|")) {
          return Promise.resolve(null);
        }
        if (cmd.startsWith("plugin:event|")) {
          return Promise.resolve(0);
        }
        console.warn("[tauri-shim] unhandled command:", cmd, args);
        return Promise.resolve(null);
    }
  }

  const callbacks = new Map();
  let cbId = 0;

  window.__TAURI_INTERNALS__ = {
    invoke,
    transformCallback(cb, once = false) {
      const id = ++cbId;
      callbacks.set(id, { cb, once });
      return id;
    },
    unregisterCallback(id) {
      callbacks.delete(id);
    },
    metadata: {
      currentWindow: { label: "main" },
      currentWebview: { windowLabel: "main", label: "main" },
    },
    convertFileSrc(path) {
      return path;
    },
  };
})();
