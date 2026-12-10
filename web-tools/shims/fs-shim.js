/* File System Access API fallback for browsers without it (Safari/Firefox),
   and a download-based writable so the browser build never needs a native picker. */
(() => {
  const toBytes = async (data) => {
    if (data instanceof Blob) return new Uint8Array(await data.arrayBuffer());
    if (data instanceof ArrayBuffer) return new Uint8Array(data);
    if (ArrayBuffer.isView(data)) return new Uint8Array(data.buffer, data.byteOffset, data.byteLength);
    return new TextEncoder().encode(String(data));
  };

  const triggerDownload = (blob, name) => {
    const url = URL.createObjectURL(blob);
    const a = document.createElement("a");
    a.href = url;
    a.download = name || "save.res";
    a.style.display = "none";
    document.body.appendChild(a);
    a.click();
    a.remove();
    setTimeout(() => URL.revokeObjectURL(url), 4000);
  };

  const makeHandle = (name, initialFile) => {
    let current = initialFile;
    return {
      kind: "file",
      name,
      async getFile() {
        return current;
      },
      async createWritable() {
        const chunks = [];
        let aborted = false;
        return {
          async write(data) {
            chunks.push(await toBytes(data));
          },
          async close() {
            if (aborted) return;
            const blob = new Blob(chunks, { type: "application/octet-stream" });
            current = new File([blob], name, { type: "application/octet-stream" });
            triggerDownload(blob, name);
          },
          async abort() {
            aborted = true;
          },
          async seek() {},
          async truncate() {},
        };
      },
    };
  };

  const pick = () =>
    new Promise((resolve, reject) => {
      const input = document.createElement("input");
      input.type = "file";
      input.accept = ".res,application/octet-stream";
      input.style.display = "none";
      document.body.appendChild(input);
      input.addEventListener("change", () => {
        const file = input.files && input.files[0];
        input.remove();
        if (!file) {
          reject(new DOMException("The user aborted a request.", "AbortError"));
          return;
        }
        resolve([makeHandle(file.name, file)]);
      });
      input.click();
    });

  window.showOpenFilePicker = pick;
  window.showSaveFilePicker = async (options = {}) => makeHandle(options.suggestedName || "save.res");
})();
