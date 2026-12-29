
import threading
from http.server import HTTPServer
from urllib.request import urlopen
from urllib.error import HTTPError

import pytest

from app import CodeLensHandler


@pytest.fixture
def server():
    http_server = HTTPServer(
        ("127.0.0.1", 0),
        CodeLensHandler
    )

    thread = threading.Thread(
        target=http_server.serve_forever
    )
    thread.start()

    host, port = http_server.server_address

    yield f"http://{host}:{port}"

    http_server.shutdown()
    thread.join()
    http_server.server_close()


def test_health_endpoint(server):
    with urlopen(server + "/api/health") as response:
        assert response.status == 200

        data = response.read().decode("utf-8")

        assert '"status": "success"' in data
        assert "healthy" in data


def test_home_endpoint(server):
    with urlopen(server + "/") as response:
        assert response.status == 200

        data = response.read().decode("utf-8")

        assert "CodeLens backend is running" in data


def test_unknown_endpoint(server):
    with pytest.raises(HTTPError) as error:
        urlopen(server + "/unknown")

    assert error.value.code == 404


def test_repository_missing_url(server):
    with pytest.raises(HTTPError) as error:
        urlopen(server + "/api/repository")

    assert error.value.code == 400

    data = error.value.read().decode("utf-8")

    assert "GitHub repository URL" in data
