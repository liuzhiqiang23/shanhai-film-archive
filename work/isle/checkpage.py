from http.server import BaseHTTPRequestHandler,HTTPServer
from pathlib import Path
class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path not in ['/','/lake.html']:
            self.send_error(404);return
        content=Path('lake.html').read_bytes()
        self.send_response(200)
        self.send_header('Content-Type','text/html; charset=utf-8')
        self.send_header('Content-Length',str(len(content)))
        self.send_header('Cache-Control','no-store')
        self.end_headers()
        self.wfile.write(content)
server=HTTPServer(('127.0.0.1',48621),Page)
server.timeout=240
while True:
    server.handle_request()

