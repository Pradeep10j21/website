import http.server
import socketserver
import os
import urllib.parse
import base64

PORT = 8000
BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# 1x1 transparent PNG placeholder
PLACEHOLDER_PNG = base64.b64decode(
    b'iVBORw0KGgoAAAANSUhEUgAAAAEAAAABCAYAAAAfFcSJAAAADUlEQVR42mNk+M9QDwADhgGAWjR9awAAAABJRU5ErkJggg=='
)

class SPAHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=BASE_DIR, **kwargs)

    def do_GET(self):
        parsed_path = urllib.parse.urlparse(self.path)
        path = parsed_path.path
        
        # Determine the physical path requested
        filepath = os.path.join(BASE_DIR, path.lstrip('/'))
        
        # If it's a directory, check if index.html exists inside it
        if os.path.isdir(filepath):
            filepath = os.path.join(filepath, 'index.html')

        # If image file doesn't exist, return placeholder instead of 404
        if not os.path.exists(filepath) and path.lower().endswith(('.png', '.jpg', '.jpeg', '.gif', '.webp')):
            self.send_response(200)
            self.send_header('Content-type', 'image/png')
            self.send_header('Content-Length', len(PLACEHOLDER_PNG))
            self.end_headers()
            self.wfile.write(PLACEHOLDER_PNG)
            return

        # If the file doesn't exist and it's not an image, fallback to root index.html (for SPA routing)
        if not os.path.exists(filepath) and not path.endswith(('.woff2', '.woff', '.glb', '.exr', '.mp3', '.js', '.css', '.svg')):
            self.path = '/'
            
        super().do_GET()

    def do_POST(self):
        if self.path == '/log':
            content_length = int(self.headers.get('Content-Length', 0))
            if content_length > 0:
                post_data = self.rfile.read(content_length)
                try:
                    import json
                    log_data = json.loads(post_data.decode('utf-8'))
                    print(f"[BROWSER {log_data.get('type', 'LOG').upper()}] {log_data.get('msg', '')}")
                except Exception as e:
                    print(f"[BROWSER POST ERROR] {e}")
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()
            self.wfile.write(b'{"status": "ok"}')
            return
        # For other POST requests, return 405 Method Not Allowed
        self.send_response(405)
        self.send_header('Content-type', 'text/plain')
        self.end_headers()
        self.wfile.write(b'POST method not allowed for this path')

    def end_headers(self):
        self.send_header('Cache-Control', 'no-cache, no-store, must-revalidate')
        self.send_header('Pragma', 'no-cache')
        self.send_header('Expires', '0')
        super().end_headers()

Handler = SPAHTTPRequestHandler
Handler.extensions_map.update({
    '.wasm': 'application/wasm',
    '.glb': 'model/gltf-binary',
    '.gltf': 'model/gltf+json',
    '.js': 'application/javascript',
    '.mjs': 'application/javascript',
    '.css': 'text/css',
    '.html': 'text/html',
})

print(f"Starting SPA server on port {PORT} with correct MIME types.")
with socketserver.TCPServer(("0.0.0.0", PORT), Handler) as httpd:
    httpd.serve_forever()
