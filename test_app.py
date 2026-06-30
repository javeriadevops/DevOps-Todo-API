import pytest
from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client


def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json()["status"] == "ok"


def test_create_todo(client):
    response = client.post("/todos", json={"title": "Buy milk"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["title"] == "Buy milk"
    assert data["done"] is False


def test_create_todo_missing_title(client):
    response = client.post("/todos", json={})
    assert response.status_code == 400


def test_get_todos(client):
    client.post("/todos", json={"title": "Task 1"})
    response = client.get("/todos")
    assert response.status_code == 200
    assert isinstance(response.get_json(), list)
