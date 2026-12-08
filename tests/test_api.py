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


def test_list_tasks_filters_by_done_status():
    with TestClient(app) as client:
        client.post(
            "/tasks",
            json={"title": "unfinished task", "done": False},
        )
        client.post(
            "/tasks",
            json={"title": "completed task", "done": True},
        )

        response = client.get("/tasks?done=true")

    assert response.status_code == 200
    assert all(task["done"] is True for task in response.json())
