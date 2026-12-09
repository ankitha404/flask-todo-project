
import pytest
from app import app, tasks


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_home_page(client):
    response = client.get("/")
    assert response.status_code == 200
    assert b"My To-Do List" in response.data


def test_add_task(client):
    tasks.clear()

    response = client.post(
        "/add",
        data={"task": "Complete DevOps project"}
    )

    assert response.status_code == 302
    assert "Complete DevOps project" in tasks


def test_empty_task(client):
    tasks.clear()

    client.post("/add", data={"task": ""})

    assert len(tasks) == 0


def test_health_check(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.data == b"OK"
