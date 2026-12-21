"""Tori's local HTTP example. Serves fixed responses on loopback only."""

from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer


class Sample(BaseHTTPRequestHandler):
    def do_GET(self) -> None:
        greeting = self.path.partition("?")[0] == "/greeting"
        body = b"\x0a\x05Hello" if greeting else b"Hello from Tori"
        self.send_response(200)
        self.send_header("Content-Type", "application/x-protobuf" if greeting else "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8090), Sample) as server:
        print("Serving /greeting and /demo on http://127.0.0.1:8090. Press Ctrl+C to stop.")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
