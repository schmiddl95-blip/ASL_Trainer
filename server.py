#!/usr/bin/env python3
# Starte mit: python3 server.py
# Dann öffne: http://localhost:8080/gesture-crystal.html

import http.server, ssl, os

os.chdir(os.path.dirname(os.path.abspath(__file__)))

class Handler(http.server.SimpleHTTPRequestHandler):
    def end_headers(self):
        self.send_header('Cross-Origin-Opener-Policy', 'same-origin')
        self.send_header('Cross-Origin-Embedder-Policy', 'require-corp')
        super().end_headers()
    def log_message(self, fmt, *args):
        print(f"  {args[0]} {args[1]}")

print("Server läuft auf http://localhost:8080")
print("Öffne: http://localhost:8080/gesture-crystal.html")
http.server.HTTPServer(('', 8080), Handler).serve_forever()
