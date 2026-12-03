from fastapi.testclient import TestClient
from src.main import app
from src import main


def test_healthz_does_not_touch_database():
    with TestClient(app) as client:
        response = client.get("/healthz")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_readyz_fails_closed_when_db_unavailable(monkeypatch):
    with TestClient(app) as client:

        def unavailable_cursor():
            raise RuntimeError("database unavailable")

        monkeypatch.setattr(main, "cursor", unavailable_cursor)

        response = client.get("/readyz")

    assert response.status_code == 503
