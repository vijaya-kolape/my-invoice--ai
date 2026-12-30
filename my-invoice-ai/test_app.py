from fastapi.testclient import TestClient

import etl
from app import app

client = TestClient(app)
GOOD = {"vendor": " A ", "invoice_number": "x1", "date": "", "subtotal": 100, "tax": 18, "total": 118}


def test_correct_total():
    assert etl.transform(GOOD)["status"] == "ok"


def test_wrong_total():
    assert etl.transform(dict(GOOD, total=500))["status"] == "needs_review"


def test_upload_and_duplicate(tmp_path, monkeypatch):
    monkeypatch.setenv("DEMO", "1")
    monkeypatch.setenv("DB_PATH", str(tmp_path / "t.db"))
    files = {"file": ("a.pdf", b"%PDF-1.4", "application/pdf")}
    assert client.post("/invoices", files=files).status_code == 200
    assert client.post("/invoices", files=files).status_code == 409
    assert len(client.get("/invoices").json()) == 1


def test_not_pdf():
    files = {"file": ("a.txt", b"hello", "text/plain")}
    assert client.post("/invoices", files=files).status_code == 400
    