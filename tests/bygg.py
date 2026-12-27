"""Bygger en testkopia av index.html där spelets variabler går att nå från testerna.

Spelets skript ligger i ett block { ... }. Testkopian tar bort blocket, så att
page.evaluate("S.eggs") och liknande fungerar. index.html ändras aldrig."""
import pathlib
s = (pathlib.Path(__file__).parent.parent / 'index.html').read_text()
i = s.rindex('<script>\n{\n')
t = s[:i] + '<script>\n' + s[i + 11:]
j = t.rindex('}\n</script>')
# Servera bara testsidan på en ledig lokal port, även när file:// är avstängt.
from http.server import BaseHTTPRequestHandler, HTTPServer
from threading import Thread
page = (t[:j] + t[j + 2:]).encode()
class TestPage(BaseHTTPRequestHandler):
    def do_GET(self):
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write(page)
    def log_message(self, *args):
        pass
server = HTTPServer(('127.0.0.1', 0), TestPage)
Thread(target=server.serve_forever, daemon=True).start()
URL = f'http://127.0.0.1:{server.server_port}/'
