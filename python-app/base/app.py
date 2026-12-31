from http.server import BaseHTTPRequestHandler, HTTPServer

class Handler(BaseHTTPRequestHandler):
    def do_GET(self):
        body = b"""
        <html>
        <head><title>Python GitOps Lab</title></head>
        <body>
          <h1>Welcome to Ganesh's Python GitOps Lab!</h1>
          <h2>Deployed using Argo CD App-of-Apps</h2>
          <p>Cluster: kind-calico-lab</p>
          <p>Application: python-dev</p>
          <p>GitOps deployment successful!</p>
        </body>
        </html>
        """
        self.send_response(200)
        self.send_header("Content-Type", "text/html; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

HTTPServer(("0.0.0.0", 8080), Handler).serve_forever()

