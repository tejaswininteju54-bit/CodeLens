
import json
import threading
from http.server import HTTPServer
from urllib.request import Request, urlopen
from urllib.error import HTTPError
from unittest.mock import patch

import pytest

from app import CodeLensHandler


# Start a temporary server for API testing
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


# AI analysis endpoint tests

def test_analyze_empty_code(server):
    data = b'{"code": "", "language": "python"}'

    request = Request(
        server + "/api/analyze",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with pytest.raises(HTTPError) as error:
        urlopen(request)

    assert error.value.code == 400


def test_analyze_invalid_json(server):
    data = b"invalid json"

    request = Request(
        server + "/api/analyze",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with pytest.raises(HTTPError) as error:
        urlopen(request)

    assert error.value.code == 400


def test_analyze_success(server):
    data = json.dumps({
        "code": "print('Hello World')",
        "language": "python"
    }).encode("utf-8")

    with patch(
        "app.analyze_code_with_ai",
        return_value="This code prints Hello World."
    ):
        request = Request(
            server + "/api/analyze",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with urlopen(request) as response:
            result = json.loads(
                response.read().decode("utf-8")
            )

            assert response.status == 200
            assert result["status"] == "success"
            assert "Hello World" in result["analysis"]


def test_analyze_oversized_request(server):
    data = b" " * 200001

    request = Request(
        server + "/api/analyze",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with pytest.raises(HTTPError) as error:
        urlopen(request)

    assert error.value.code == 413


def test_analyze_non_object_json(server):
    data = b'["hello", "world"]'

    request = Request(
        server + "/api/analyze",
        data=data,
        headers={"Content-Type": "application/json"},
        method="POST"
    )

    with pytest.raises(HTTPError) as error:
        urlopen(request)

    assert error.value.code == 400


def test_analyze_ai_error(server):
    data = json.dumps({
        "code": "print('Hello')",
        "language": "python"
    }).encode("utf-8")

    with patch(
        "app.analyze_code_with_ai",
        side_effect=ValueError("AI service unavailable")
    ):
        request = Request(
            server + "/api/analyze",
            data=data,
            headers={"Content-Type": "application/json"},
            method="POST"
        )

        with pytest.raises(HTTPError) as error:
            urlopen(request)

        assert error.value.code == 502


# Basic API endpoint tests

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


def test_repository_invalid_github_url(server):
    with pytest.raises(HTTPError) as error:
        urlopen(
            server + "/api/repository?url=https://google.com"
        )

    assert error.value.code == 400


def test_source_missing_file_path(server):
    with pytest.raises(HTTPError) as error:
        urlopen(
            server + "/api/source?url=https://github.com/psf/requests"
        )

    assert error.value.code == 400


def test_source_invalid_github_url(server):
    with pytest.raises(HTTPError) as error:
        urlopen(
            server + "/api/source?url=https://google.com&path=main.py"
        )

    assert error.value.code == 400
