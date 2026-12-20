import io
from fastapi.testclient import TestClient
from app.main import app
from app.database import initialise

def test_health():
    with TestClient(app) as client:
        assert client.get("/api/health").json()["status"] == "ok"

def test_link_create_and_search():
    with TestClient(app) as client:
        payload = {"title":"Microeconomics notes","description":"Semester notes",
                   "subject":"Economics","institution":"Example University",
                   "course":"BCom","url":"https://example.com/notes"}
        created = client.post("/api/resources", json=payload)
        assert created.status_code == 200
        result = client.get("/api/resources", params={"q":"Microeconomics"})
        assert any(x["title"] == "Microeconomics notes" for x in result.json())

def test_upload_and_download(tmp_path, monkeypatch):
    from app import main
    monkeypatch.setattr(main, "UPLOAD_DIR", tmp_path)
    with TestClient(app) as client:
        response = client.post("/api/resources/upload",
            data={"title":"Test PDF","subject":"Economics"},
            files={"file":("test.pdf", io.BytesIO(b"%PDF-test"), "application/pdf")})
        assert response.status_code == 200
        resource_id = response.json()["id"]
        downloaded = client.get(f"/api/resources/{resource_id}/download")
        assert downloaded.status_code == 200
        assert downloaded.content == b"%PDF-test"

def test_reject_unsupported_file():
    with TestClient(app) as client:
        response = client.post("/api/resources/upload",
            data={"title":"Bad file"},
            files={"file":("script.exe", io.BytesIO(b"bad"), "application/octet-stream")})
        assert response.status_code == 415
