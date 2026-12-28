# -*- coding: utf-8 -*-
"""Lightweight local preview server with genuine HTTP 404 support (UTI-05)."""

import http.server
import os
import socketserver

PORT = 8080
DIST = os.path.join(os.path.dirname(os.path.abspath(__file__)), "dist")


class RxLogixHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIST, **kwargs)

    def send_error(self, code, message=None, explain=None):
        if code == 404:
            is_ja = self.path.startswith("/ja/")
            p = os.path.join(DIST, "ja", "404.html") if is_ja else os.path.join(DIST, "404.html")
            if os.path.exists(p):
                with open(p, "rb") as f:
                    data = f.read()
                self.send_response(404)
                self.send_header("Content-Type", "text/html; charset=utf-8")
                self.send_header("Content-Length", str(len(data)))
                self.end_headers()
                self.wfile.write(data)
                return
        super().send_error(code, message, explain)


if __name__ == "__main__":
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer(("127.0.0.1", PORT), RxLogixHandler) as httpd:
        print(f"Serving RxLogix dist/ at http://127.0.0.1:{PORT}/")
        httpd.serve_forever()
