#!/usr/bin/env python3
"""Serve the RM Que portfolio site on 127.0.0.1:8092 (tunnel-only, never direct)."""
import http.server
import os

os.chdir(os.path.join(os.path.dirname(os.path.abspath(__file__)), "public"))


class H(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header("Cache-Control", "no-cache")
        super().end_headers()


http.server.HTTPServer(("127.0.0.1", 8092), H).serve_forever()
