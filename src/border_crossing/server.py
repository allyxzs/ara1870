"""HTTP server bound to 127.0.0.1 only (stdlib)."""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer
from .core import analyze, demo
from .web import PAGE

PORT = 18700

def route(method, path, body=b""):
    if method == "GET" and path == "/":
        return 200, "text/html; charset=utf-8", PAGE.encode()
    if method == "GET" and path == "/api/health":
        return 200, "application/json", json.dumps({"ok": True, "agente": "ara1870", "porta": PORT}).encode()
    if method == "GET" and path == "/api/demo":
        return 200, "application/json", json.dumps(demo()).encode()
    if method == "POST" and path == "/api/check":
        try:
            result = analyze(json.loads(body or b"{}"))
            return 200, "application/json", json.dumps(result).encode()
        except Exception as exc:
            return 400, "application/json", json.dumps({"error": str(exc)}).encode()
    return 404, "application/json", b'{"error":"not_found"}'

class Handler(BaseHTTPRequestHandler):
    def _handle(self, method):
        length = int(self.headers.get("Content-Length") or 0)
        status, ctype, payload = route(method, self.path.split("?")[0], self.rfile.read(length) if length else b"")
        self.send_response(status); self.send_header("Content-Type", ctype)
        self.send_header("Content-Length", str(len(payload))); self.end_headers(); self.wfile.write(payload)
    def do_GET(self): self._handle("GET")
    def do_POST(self): self._handle("POST")
    def log_message(self, *args): pass

def serve():
    print(f"ARA 1870 Border Crossing Planner at http://127.0.0.1:{PORT}", flush=True)
    HTTPServer(("127.0.0.1", PORT), Handler).serve_forever()
