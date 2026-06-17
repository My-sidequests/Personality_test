import http.server
import threading
import webbrowser
import os

PORT = 8080
DIR  = os.path.dirname(os.path.abspath(__file__))

class Handler(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, directory=DIR, **kwargs)
    def log_message(self, *args):
        pass  # silent

def serve():
    with http.server.HTTPServer(("", PORT), Handler) as httpd:
        httpd.serve_forever()

threading.Thread(target=serve, daemon=True).start()
webbrowser.open(f"http://localhost:{PORT}")
print(f"Typage — http://localhost:{PORT}  (Ctrl+C to stop)")

try:
    threading.Event().wait()
except KeyboardInterrupt:
    print("\nServeur arrêté.")
