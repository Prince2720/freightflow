from fastapi.testclient import TestClient
from app.main import app


def test_mock_prediction():
    r = TestClient(app).post("/api/v1/ai/delay/predict", json={"shipment_id": "S1"})
    assert r.status_code == 200
    assert r.json()["model_version"] == "mock"
