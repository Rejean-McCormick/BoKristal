"""Local demonstration query endpoint; no internet exposure, no user auth."""
import json
from importlib.resources import files
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import parse_qs, urlsplit
from .core import query, PackError


def serve(paths: list[Path], host: str = "127.0.0.1", port: int = 8765):
    if host not in ("127.0.0.1", "::1", "localhost"):
        raise ValueError("Demo server accepts localhost only: no authentication or TLS")

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            u = urlsplit(self.path)
            if u.path == "/":
                data = files("bokristal").joinpath("ui.html").read_bytes()
                self.send_response(200)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Security-Policy", "default-src 'self'; script-src 'unsafe-inline'; style-src 'unsafe-inline'; connect-src 'self'; object-src 'none'")
                self.send_header("X-Content-Type-Options", "nosniff")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers(); self.wfile.write(data)
                return
            if u.path == "/health":
                self._respond(200,{"status":"ok","mode":"local-demo"}); return
            if u.path != "/v1/query":
                self._respond(404,{"error":"not_found"}); return
            p = parse_qs(u.query)
            try:
                def get(k, d=""):
                    return p.get(k,[d])[0]
                result = query(paths, term=get("term"),subject=get("subject"),predicate=get("predicate"),limit=int(get("limit","20")))
                self._respond(200,result)
            except (ValueError, PackError):
                self._respond(400,{"error":"invalid_query"})
        def _respond(self, status, value):
            data = json.dumps(value,ensure_ascii=False,sort_keys=True).encode("utf-8")
            self.send_response(status)
            self.send_header("Content-Type","application/json; charset=utf-8")
            self.send_header("Cache-Control", "no-store")
            self.send_header("X-Content-Type-Options","nosniff")
            self.send_header("Content-Length",str(len(data)))
            self.end_headers(); self.wfile.write(data)
    with ThreadingHTTPServer((host,port),Handler) as httpd:
        print(f"BoKristal LOCAL demo at http://{host}:{port}/v1/query?term=...",flush=True)
        httpd.serve_forever()
