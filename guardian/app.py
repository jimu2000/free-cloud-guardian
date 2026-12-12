"""面板入口骨架（标准库 HTTP，无第三方依赖）。"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .oci_quota import quota_summary
class H(BaseHTTPRequestHandler):
    def do_GET(self):
        body=json.dumps({"name":"Free Cloud Guardian","oci":quota_summary()},ensure_ascii=False).encode()
        self.send_response(200); self.send_header("Content-Type","application/json"); self.end_headers(); self.wfile.write(body)
    def log_message(self,*a): pass
if __name__=="__main__":
    HTTPServer(("127.0.0.1",9528),H).serve_forever()
