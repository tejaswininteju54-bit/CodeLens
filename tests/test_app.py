
import pytest

from app import parse_repository_url, get_repository_files, get_source_code


def test_valid_github_url():
    owner, repo = parse_repository_url(
        "https://github.com/psf/requests"
    )

    assert owner == "psf"
    assert repo == "requests"


def test_valid_github_url_with_git_extension():
    owner, repo = parse_repository_url(
        "https://github.com/psf/requests.git"
    )

    assert owner == "psf"
    assert repo == "requests"


def test_invalid_url():
    with pytest.raises(ValueError):
        parse_repository_url("https://google.com")


def test_invalid_github_url_format():
    with pytest.raises(ValueError):
        parse_repository_url("https://github.com/psf")


def test_empty_url():
    with pytest.raises(ValueError):
        parse_repository_url("")

from unittest.mock import patch

from app import get_repository_files


def test_repository_file_detection():
    mock_response = {
        "tree": [
            {"type": "blob", "path": "main.py", "size": 100},
            {"type": "blob", "path": "index.html", "size": 200},
            {"type": "blob", "path": "style.css", "size": 150},
            {"type": "tree", "path": "src"},
            {"type": "blob", "path": "README.md", "size": 50}
        ]
    }

    with patch("app.send_github_request", return_value=mock_response):
        files, languages = get_repository_files(
            "test-owner",
            "test-repo",
            "main"
        )

    assert len(files) == 4
    assert "Python" in languages
    assert "HTML" in languages
    assert "CSS" in languages
    assert "Markdown" not in languages


def test_empty_repository():
    mock_response = {"tree": []}

    with patch("app.send_github_request", return_value=mock_response):
        files, languages = get_repository_files(
            "test-owner",
            "empty-repo",
            "main"
        )

    assert files == []
    assert languages == []

import base64


def test_source_code_retrieval():
    sample_code = "print('Hello CodeLens!')"

    encoded_code = base64.b64encode(
        sample_code.encode("utf-8")
    ).decode("utf-8")

    mock_response = {
        "type": "file",
        "encoding": "base64",
        "content": encoded_code
    }

    with patch("app.send_github_request", return_value=mock_response):
        result = get_source_code(
            "test-owner",
            "test-repo",
            "main.py"
        )

    assert result == sample_code


def test_source_code_rejects_directory():
    mock_response = {
        "type": "dir"
    }

    with patch("app.send_github_request", return_value=mock_response):
        with pytest.raises(ValueError):
            get_source_code(
                "test-owner",
                "test-repo",
                "src"
            )
