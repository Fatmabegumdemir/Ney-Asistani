from http.server import BaseHTTPRequestHandler, HTTPServer
from pathlib import Path
import webbrowser

class Page(BaseHTTPRequestHandler):
    def do_GET(self):
        data = Path(__file__).with_name("ney.html").read_bytes()
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.end_headers()
        self.wfile.write(data)

if __name__ == "__main__":
    with HTTPServer(("127.0.0.1", 0), Page) as server:
        webbrowser.open(f"http://127.0.0.1:{server.server_port}/")
        server.serve_forever()
