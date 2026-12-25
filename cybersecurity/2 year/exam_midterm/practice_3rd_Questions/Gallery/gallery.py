import sys
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from photos import PHOTOS
from interface import page

FIXED = "--before" not in sys.argv  # Для постоянной защиты задайте FIXED = True.

# Виртуальная папка Gallery и соседняя заметка. Все данные вымышлены.
TREE = {
    "Gallery": PHOTOS,
    "note": """Операция «Снежный шар»

Не публиковать до 29 декабря, 18:00 МСК.

31 декабря запускаем новогоднее обновление «Искры». Если встряхнуть телефон, в чате пойдёт снег, а последнее сообщение превратится в подарок.

В полночь подарок раскроется. Внутри — голосовое поздравление и секретный набор стикеров «Полярная почта».

Код для закрытого теста — SNOWBALL-27.""",
}
ALLOWED = set(TREE["Gallery"])  # В галерее только sea и hills.
FILES = {**TREE["Gallery"], "note": TREE["note"]}


class Gallery(BaseHTTPRequestHandler):
    def do_GET(self):
        if self.path == "/":
            return self.reply(200, page(FIXED), "text/html")
        if self.path == "/up":
            # Запрещаем выход из Gallery и при прямом запросе.
            if FIXED:
                return self.reply(403, "Доступ запрещён")
            return self.reply(200, page(FIXED, parent=True), "text/html")
        if not self.path.startswith("/preview/"):
            return self.reply(404, "Не найдено")

        item = self.path[len("/preview/"):]
        # Ошибка в режиме --before — читатель может получить даже note.
        # Исправление — проверять ID в Python ДО чтения из FILES.
        # Отключение кнопки «Вверх» само по себе не защищает заметку.
        if FIXED and item not in ALLOWED:
            return self.reply(403, "Доступ запрещён")
        if item not in FILES:
            return self.reply(404, "Не найдено")
        self.reply(200, FILES[item])

    def reply(self, status, data, mime="text/plain"):
        if isinstance(data, bytes):
            mime = "image/jpeg"
        else:
            data = data.encode("utf-8")
            mime += "; charset=utf-8"
        self.send_response(status)
        self.send_header("Content-Type", mime)
        self.send_header("Content-Length", str(len(data)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(data)


if __name__ == "__main__":
    with ThreadingHTTPServer(("127.0.0.1", 8000), Gallery) as server:
        print("http://127.0.0.1:8000  •  Стоп — Ctrl+C")
        try:
            server.serve_forever()
        except KeyboardInterrupt:
            pass
