import io

import pytest
from fastapi.testclient import TestClient

from app import database, main
from app.demo_data import seed_demo_data


@pytest.fixture
def client(tmp_path, monkeypatch):
    # Give every test an isolated database and upload directory.
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "test.db")
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(main, "UPLOADS_ENABLED", True)
    monkeypatch.setattr(main, "LINK_SUBMISSIONS_ENABLED", True)
    with TestClient(main.app) as test_client:
        yield test_client


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_link_create_and_search(client):
    payload = {
        "title": "Microeconomics notes",
        "description": "Semester notes",
        "subject": "Economics",
        "institution": "Example University",
        "course": "BCom",
        "url": "https://example.com/notes",
    }
    created = client.post("/api/resources", json=payload)
    assert created.status_code == 200

    result = client.get("/api/resources", params={"q": "Microeconomics"})
    assert [item["title"] for item in result.json()] == ["Microeconomics notes"]


def test_filter_by_subject(client):
    for title, subject in [
        ("Microeconomics", "Economics"),
        ("Business Law", "Law"),
    ]:
        response = client.post(
            "/api/resources",
            json={"title": title, "subject": subject, "url": "https://example.com"},
        )
        assert response.status_code == 200

    result = client.get("/api/resources", params={"subject": "Law"})
    assert [item["title"] for item in result.json()] == ["Business Law"]


def test_upload_and_download(client):
    response = client.post(
        "/api/resources/upload",
        data={"title": "Test PDF", "subject": "Economics"},
        files={"file": ("test.pdf", io.BytesIO(b"%PDF-test"), "application/pdf")},
    )
    assert response.status_code == 200
    resource_id = response.json()["id"]

    downloaded = client.get(f"/api/resources/{resource_id}/download")
    assert downloaded.status_code == 200
    assert downloaded.content == b"%PDF-test"


def test_duplicate_upload_is_rejected(client):
    upload = {
        "file": ("same.pdf", io.BytesIO(b"%PDF-same"), "application/pdf"),
    }
    first = client.post("/api/resources/upload", data={"title": "First"}, files=upload)
    assert first.status_code == 200

    duplicate = client.post(
        "/api/resources/upload",
        data={"title": "Duplicate"},
        files={"file": ("copy.pdf", io.BytesIO(b"%PDF-same"), "application/pdf")},
    )
    assert duplicate.status_code == 409


def test_reject_unsupported_file(client):
    response = client.post(
        "/api/resources/upload",
        data={"title": "Bad file"},
        files={"file": ("script.exe", io.BytesIO(b"bad"), "application/octet-stream")},
    )
    assert response.status_code == 415


def test_reject_file_over_size_limit(client):
    oversized = b"x" * (main.MAX_UPLOAD_BYTES + 1)
    response = client.post(
        "/api/resources/upload",
        data={"title": "Oversized"},
        files={"file": ("large.pdf", io.BytesIO(oversized), "application/pdf")},
    )
    assert response.status_code == 413

def test_link_rejects_blank_title(client):
    response = client.post(
        "/api/resources",
        json={"title": "   ", "url": "https://example.com"},
    )
    assert response.status_code == 422


def test_upload_rejects_blank_title(client):
    response = client.post(
        "/api/resources/upload",
        data={"title": "   "},
        files={"file": ("notes.pdf", io.BytesIO(b"%PDF-test"), "application/pdf")},
    )
    assert response.status_code == 422

def test_missing_resource_returns_404(client):
    response = client.get("/api/resources/9999")
    assert response.status_code == 404


def test_missing_upload_returns_404(client):
    response = client.get("/api/resources/9999/download")
    assert response.status_code == 404

def test_reject_file_with_mismatched_content(client):
    response = client.post(
        "/api/resources/upload",
        data={"title": "Fake PDF"},
        files={"file": ("fake.pdf", io.BytesIO(b"this is not a PDF"), "application/pdf")},
    )
    assert response.status_code == 415
    assert "content does not match" in response.json()["detail"]


def test_accept_utf8_text_file(client):
    response = client.post(
        "/api/resources/upload",
        data={"title": "Study notes"},
        files={"file": ("notes.txt", io.BytesIO("Semester notes".encode()), "text/plain")},
    )
    assert response.status_code == 200


def test_uploads_are_disabled_by_default(monkeypatch, tmp_path):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "disabled.db")
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(main, "UPLOADS_ENABLED", False)
    with TestClient(main.app) as client:
        response = client.post(
            "/api/resources/upload",
            data={"title": "Disabled upload"},
            files={"file": ("notes.txt", io.BytesIO(b"sample"), "text/plain")},
        )
    assert response.status_code == 503


def test_binary_signatures_are_interpreted_correctly():
    assert main.validate_file_content(".jpg", b"\xff\xd8\xffimage-data")
    assert not main.validate_file_content(".jpg", b"\\xff\\xd8\\xff")
    assert main.validate_file_content(".docx", b"PK\x03\x04package")
    assert not main.validate_file_content(".docx", b"PK\\x03\\x04package")


def test_link_submissions_are_disabled_by_default(monkeypatch, tmp_path):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "links-disabled.db")
    monkeypatch.setattr(main, "LINK_SUBMISSIONS_ENABLED", False)
    with TestClient(main.app) as client:
        response = client.post(
            "/api/resources",
            json={"title": "Blocked link", "url": "https://example.com"},
        )
    assert response.status_code == 503


def test_home_explains_uploads_are_disabled_by_default(monkeypatch, tmp_path):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "home-disabled.db")
    monkeypatch.setattr(main, "UPLOADS_ENABLED", False)
    with TestClient(main.app) as client:
        response = client.get("/")
    assert response.status_code == 200
    assert "File uploads are disabled in this environment." in response.text
    assert '<form id="upload" hidden>' in response.text


def test_file_downloads_are_disabled_by_default(monkeypatch, tmp_path):
    monkeypatch.setattr(database, "DB_PATH", tmp_path / "downloads-disabled.db")
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path / "uploads")
    monkeypatch.setattr(main, "UPLOADS_ENABLED", False)
    with TestClient(main.app) as client:
        response = client.get("/api/resources/1/download")
    assert response.status_code == 503


def test_demo_seed_is_repeatable(client):
    assert seed_demo_data() == 5
    assert seed_demo_data() == 0

    response = client.get("/api/resources", params={"channel": "Demo dataset"})
    assert response.status_code == 200
    assert len(response.json()) == 5
    assert all("Demo:" in item["title"] for item in response.json())
