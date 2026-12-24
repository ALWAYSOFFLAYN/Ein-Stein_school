#!/usr/bin/env python3
"""CyberSpin classroom launcher. Only the exam page is served, on loopback."""
import argparse
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path
from urllib.parse import urlsplit
import webbrowser

PAGE = Path(__file__).with_name('index.html').read_bytes()

class ExamHandler(BaseHTTPRequestHandler):
    def send_page(self, body):
        if urlsplit(self.path).path not in ('/', '/index.html'):
            self.send_error(404)
            return
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.send_header('Content-Length', str(len(PAGE)))
        self.send_header('Cache-Control', 'no-store')
        self.send_header('Referrer-Policy', 'no-referrer')
        self.send_header('X-Content-Type-Options', 'nosniff')
        self.end_headers()
        if body:
            try:
                self.wfile.write(PAGE)
            except (BrokenPipeError, ConnectionResetError):
                pass

    def do_GET(self):
        self.send_page(True)

    def do_HEAD(self):
        self.send_page(False)

    def log_message(self, fmt, *args):
        pass

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--port', type=int, default=8765)
    parser.add_argument('--no-browser', action='store_true')
    args = parser.parse_args()
    if not 0 <= args.port <= 65535:
        parser.error('Choose a port from 0 to 65535.')
    try:
        server = ThreadingHTTPServer(('127.0.0.1', args.port), ExamHandler)
    except OSError:
        server = ThreadingHTTPServer(('127.0.0.1', 0), ExamHandler)
    with server:
        url = 'http://127.0.0.1:{}/'.format(server.server_port)
        print('CyberSpin is ready: ' + url, flush=True)
        print('Leave this window open. Press Ctrl+C to stop.', flush=True)
        if not args.no_browser:
            try:
                webbrowser.open_new_tab(url)
            except webbrowser.Error:
                pass
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass

if __name__ == '__main__':
    main()
