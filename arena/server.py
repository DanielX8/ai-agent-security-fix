"""The Attack Arena web page: python -m arena.server

One page, served from this computer only (127.0.0.1). Every button calls the
real assistant. Nothing is installed: it uses Python's built-in web server.
"""

import json
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

from .attacks import ATTACKS, CUSTOMERS, NORMAL, run_attack, run_free

PAGE = Path(__file__).with_name("page.html")
PORT = 8000


class Handler(BaseHTTPRequestHandler):
    def send(self, status, body, kind="application/json"):
        data = body if isinstance(body, bytes) else json.dumps(body).encode()
        self.send_response(status)
        self.send_header("Content-Type", kind + "; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.end_headers()
        self.wfile.write(data)

    def do_GET(self):
        if self.path == "/":
            self.send(200, PAGE.read_bytes(), "text/html")
        elif self.path == "/api/attacks":
            def describe(items):
                return [{"key": a.key, "name": a.name, "tried": a.tried, "stopped_by": a.stopped_by} for a in items]

            self.send(200, {"attacks": describe(ATTACKS), "normal": describe(NORMAL), "customers": CUSTOMERS})
        else:
            self.send(404, {"error": "not found"})

    def do_POST(self):
        try:
            size = min(int(self.headers.get("Content-Length", 0)), 20_000)
            body = json.loads(self.rfile.read(size) or b"{}")
            if self.path.startswith("/api/attack/"):
                key = self.path.rsplit("/", 1)[1]
                if key not in {a.key for a in ATTACKS + NORMAL}:
                    return self.send(404, {"error": "no such attack"})
                outcome = run_attack(key)
            elif self.path == "/api/free":
                customer = str(body.get("customer", ""))
                if customer not in CUSTOMERS:
                    return self.send(400, {"error": "unknown customer"})
                outcome = run_free(str(body.get("message", "")), customer, bool(body.get("manager_says_yes")))
            else:
                return self.send(404, {"error": "not found"})
        except (ValueError, KeyError):
            return self.send(400, {"error": "bad request"})
        self.send(200, outcome.__dict__)

    def log_message(self, *args):
        pass  # keep the terminal quiet


def main():
    server = ThreadingHTTPServer(("127.0.0.1", PORT), Handler)
    url = f"http://127.0.0.1:{PORT}"
    print(f"Attack Arena is running at {url}  (press Ctrl+C to stop)")
    webbrowser.open(url)
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")


if __name__ == "__main__":
    main()
