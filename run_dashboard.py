from http.server import ThreadingHTTPServer, SimpleHTTPRequestHandler
import os
import webbrowser

ROOT = os.path.dirname(os.path.abspath(__file__))
os.chdir(ROOT)

server = ThreadingHTTPServer(("127.0.0.1", 8000), SimpleHTTPRequestHandler)
print("Dashboard disponível em http://127.0.0.1:8000/dashboard_cnak.html")
webbrowser.open("http://127.0.0.1:8000/dashboard_cnak.html")

try:
    server.serve_forever()
except KeyboardInterrupt:
    server.server_close()
    print("Servidor encerrado.")
