"""Интеграционный тест: настоящий HTTP-сервер и запрос по сети."""
import json
import threading
import urllib.request

from werkzeug.serving import make_server

from app import app


def test_server_responds_over_http():
    server = make_server("127.0.0.1", 0, app)
    thread = threading.Thread(target=server.serve_forever)
    thread.start()
    try:
        url = f"http://127.0.0.1:{server.server_port}/health"
        with urllib.request.urlopen(url, timeout=5) as response:
            assert json.load(response) == {"status": "healthy"}
    finally:
        server.shutdown()
        thread.join()
