#!/usr/bin/env python3
"""CyberSignal, a single-page loopback-only exam server. Python 3.8+, stdlib."""
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
import argparse
from pathlib import Path
import threading
from urllib.parse import urlsplit
import webbrowser

PAGE = Path(__file__).resolve().with_name("CyberSignal.html")
HOST = "127.0.0.1"
DEFAULT_PORT = 8790


class ExamHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        self.respond(True)

    def do_HEAD(self):
        self.respond(False)

    def respond(self, send_body):
        port = self.server.server_port
        if self.headers.get("Host", "").lower() not in (
            f"{HOST}:{port}", f"localhost:{port}"
        ):
            self.send_error(403)
            return
        path = urlsplit(self.path).path
        if path not in ("/", "/CyberSignal.html", "/index.html"):
            self.send_error(404)
            return
        data = self.server.exam_document
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Content-Type-Options", "nosniff")
        self.send_header("X-Frame-Options", "DENY")
        self.send_header("Referrer-Policy", "no-referrer")
        self.end_headers()
        if send_body:
            self.wfile.write(data)

    def log_message(self, fmt, *args):
        pass


def main():
    parser = argparse.ArgumentParser(description="Start CyberSignal locally.")
    parser.add_argument("--no-browser", action="store_true")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT)
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error("Choose a port from 0 to 65535.")
    if not PAGE.is_file():
        parser.error("Extract the entire ZIP before starting CyberSignal.")
    data = PAGE.read_bytes()
    try:
        server = ThreadingHTTPServer((HOST, args.port), ExamHandler)
    except OSError as exc:
        if args.port != DEFAULT_PORT:
            parser.error(str(exc))
        print("Port 8790 is busy. Using another local port for this session.")
        server = ThreadingHTTPServer((HOST, 0), ExamHandler)
    with server:
        server.exam_document = data
        url = f"http://{HOST}:{server.server_port}/"
        print(f"\n  CyberSignal  |  {url}\n  Keep this window open. Press Ctrl+C to stop.\n", flush=True)
        if not args.no_browser:
            threading.Timer(0.35, webbrowser.open, (url,)).start()
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            print("\nCyberSignal stopped.")


if __name__ == "__main__":
    main()

