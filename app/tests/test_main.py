from fastapi.testclient import TestClient

from main import MESSAGE, app

client = TestClient(app)


def test_root():
    r = client.get("/")
    assert r.status_code == 200
    assert r.json()["message"] == MESSAGE


def test_health():
    assert client.get("/health/live").json() == {"status": "alive"}
    assert client.get("/health/ready").json() == {"status": "ready"}


def test_readings_alert():
    r = client.post("/readings", json={"device_id": "th-kitchen", "temperature_c": 35})
    assert r.json()["alert"] is True
    r = client.post("/readings", json={"device_id": "th-kitchen", "temperature_c": 21.5})
    assert r.json()["alert"] is False
