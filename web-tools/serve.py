#!/usr/bin/env python3
import http.server, os, threading, webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **kw):
        super().__init__(*a, directory=ROOT, **kw)
    def end_headers(self):
        self.send_header("Cache-Control", "no-store")
        super().end_headers()

with http.server.ThreadingHTTPServer(("127.0.0.1", 0), Handler) as httpd:
    url = f"http://127.0.0.1:{httpd.server_address[1]}/"
    print(f"服务已启动：{url}")
    print("关闭此窗口或按 Ctrl+C 结束。")
    threading.Timer(0.6, lambda: webbrowser.open(url)).start()
    try:
        httpd.serve_forever()
    except KeyboardInterrupt:
        pass
