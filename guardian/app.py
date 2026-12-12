"""面板入口骨架（标准库 HTTP，无第三方依赖）。默认只绑本机。"""
import json, os
from http.server import BaseHTTPRequestHandler, HTTPServer
from .oci_quota import quota_summary

class H(BaseHTTPRequestHandler):
    def _json(self, code, obj):
        body = json.dumps(obj, ensure_ascii=False).encode()
        self.send_response(code)
        self.send_header("Content-Type", "application/json; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        path = self.path.split("?", 1)[0]
        if path == "/health":
            return self._json(200, {"ok": True})
        if path in ("/", "/api/summary"):
            return self._json(200, {"name": "Free Cloud Guardian", "oci": quota_summary()})
        return self._json(404, {"error": "not found"})

    def log_message(self, *a):
        pass

if __name__ == "__main__":
    host = os.environ.get("GUARDIAN_HOST", "127.0.0.1")
    port = int(os.environ.get("GUARDIAN_PORT", "9528"))
    HTTPServer((host, port), H).serve_forever()
