from http.server import SimpleHTTPRequestHandler, HTTPServer
import os

class Handler(SimpleHTTPRequestHandler):
    def do_GET(self):
      self.send_response(200)
    self.send_header('Content-type','text/html')
    self.end_headers()
    self.wfile.write(b"<h1>GitOps Automated Deployment Live! Version:1.0</h1>")

if __name__ == '__main__':
    server = HTTPServer(('0.0.0.0',80),Handler)
    print("Serving on port 80...")
    server.serve_forever()
