import http.server

HOST = "0.0.0.0"
PORT = 443
HTML_FILE = "3 Number Generator.html"

class CustomHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/" or self.path == "/index.html":
            self.path = HTML_FILE
        return http.server.SimpleHTTPRequestHandler.do_GET(self)

httpd = http.server.HTTPServer((HOST, PORT), CustomHandler)

print(f"Serving HTTPS on https://{HOST}:{PORT}")
httpd.serve_forever()
