from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

routes = {
    "/": ("text/html; charset=utf-8", Path(__file__).with_name("index.html").read_bytes()),
    "/health": ("application/json", b'{"status":"ok","version":"1.0.0"}'),
}


class Handler(BaseHTTPRequestHandler):
    def do_HEAD(self):
        route = routes.get(self.path.partition("?")[0])
        if not route:
            self.send_error(404)
            return
        mime, body = route
        self.send_response(200)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        return body

    def do_GET(self):
        body = self.do_HEAD()
        if body:
            self.wfile.write(body)


if __name__ == "__main__":
    ThreadingHTTPServer(("0.0.0.0", 8080), Handler).serve_forever()
