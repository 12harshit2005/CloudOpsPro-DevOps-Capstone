import pytest
from app.main import create_app

@pytest.fixture()
def client():
    app = create_app()
    app.config["TESTING"] = True
    with app.test_client() as client:
        yield client

def test_health(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"

def test_create_and_list_task(client):
    created = client.post("/tasks", json={"title": "Prepare capstone"})
    assert created.status_code == 201
    assert created.json["title"] == "Prepare capstone"
    listed = client.get("/tasks")
    assert listed.status_code == 200
    assert listed.json["count"] >= 1

def test_reject_invalid_task(client):
    response = client.post("/tasks", json={"title": "   "})
    assert response.status_code == 400

def test_metrics(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"cloudops_http_requests_total" in response.data
