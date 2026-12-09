from reloading import reloading
from datetime import datetime
from http.server import BaseHTTPRequestHandler, HTTPServer

PORT = 8080


class Handler(BaseHTTPRequestHandler):

  @reloading
  def do_GET(self):
    now = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
#     now = datetime.now().strftime("The time is %H:%M, UTC")
    print(f"[{now}] Получен запрос: {self.path}", flush=True)

    self.send_response(200)
    self.send_header("Content-type", "text/plain; charset=utf-8")
    self.end_headers()
    self.wfile.write(now.encode("utf-8"))

  # Отключаем стандартный двойной лог от BaseHTTPRequestHandler, чтобы не дублировать строки
  def log_message(self, format, *args):
    pass


server = HTTPServer(("0.0.0.0", PORT), Handler)
print(f"Сервер запущен и слушает порт {PORT}...", flush=True)
server.serve_forever()