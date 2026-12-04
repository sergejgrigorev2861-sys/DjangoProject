from http.server import HTTPServer, BaseHTTPRequestHandler
import urllib.parse


class MyHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # На любой GET-запрос отдаем страницу contacts.html
        try:
            # Обязательное требование: чтение через контекстный менеджер
            with open('templates/contacts.html', 'r', encoding='utf-8') as file:
                content = file.read()

            self.send_response(200)
            # Обязательное требование: Content-Type: text/html
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()

            # Отправляем прочитанный HTML
            self.wfile.write(content.encode('utf-8'))

        except FileNotFoundError:
            # Бонусное задание (Доп. функционал): обработка 404
            self.send_response(404)
            self.send_header('Content-Type', 'text/html; charset=utf-8')
            self.end_headers()
            self.wfile.write(b"<h1>404: Page Not Found</h1>")

    def do_POST(self):
        # Читаем длину тела запроса
        content_length = int(self.headers.get('Content-Length', 0))
        # Читаем само тело запроса
        post_data = self.rfile.read(content_length).decode('utf-8')

        # Требование: выводим данные в консоль
        print(f"\n--- Получен POST-запрос ---")
        print(post_data)
        print(f"---------------------------\n")

        # Отвечаем браузеру, чтобы страница не зависла
        self.send_response(200)
        self.send_header('Content-Type', 'text/html; charset=utf-8')
        self.end_headers()
        self.wfile.write("<h1>Данные успешно получены! Проверьте консоль.</h1>".encode('utf-8'))


if __name__ == '__main__':
    # Запускаем сервер на 8000 порту
    server = HTTPServer(('localhost', 8000), MyHandler)
    print("Сервер запущен на http://localhost:8000")
    print("Для остановки нажмите Ctrl+C")
    server.serve_forever()
