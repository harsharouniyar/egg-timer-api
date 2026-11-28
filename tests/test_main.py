
from fastapi.testclient import TestClient
from egg_timer_api.main import app

client = TestClient(app)


def test_home():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json()["message"] == "Egg Timer API is running"


def test_start_timer():
    response = client.post("/timer/start", json={"seconds": 60})
    assert response.status_code == 200
    assert response.json()["duration"] == 60


def test_timer_status():
    client.post("/timer/start", json={"seconds": 60})
    response = client.get("/timer/status")
    assert response.status_code == 200
    assert response.json()["status"] == "running"


def test_stop_timer():
    client.post("/timer/start", json={"seconds": 60})
    response = client.post("/timer/stop")
    assert response.status_code == 200
    assert response.json()["message"] == "Timer stopped"


def test_invalid_duration():
    response = client.post("/timer/start", json={"seconds": -5})
    assert response.status_code == 422
