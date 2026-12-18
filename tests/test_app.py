import pytest

from app import app


@pytest.fixture
def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_health(client):
    response = client.get("/api/health")
    assert response.status_code == 200
    assert response.json["status"] == "ok"


def test_prediction(client):
    response = client.post("/api/predict", json={
        "month": 4,
        "humidity": 65,
        "pressure": 1013,
        "wind": 12,
        "cloud": 20,
    })
    assert response.status_code == 200
    assert "temperature" in response.json
    assert "rain_probability" in response.json


def test_invalid_prediction(client):
    response = client.post("/api/predict", json={
        "month": 13,
        "humidity": 65,
        "pressure": 1013,
        "wind": 12,
        "cloud": 20,
    })
    assert response.status_code == 400
