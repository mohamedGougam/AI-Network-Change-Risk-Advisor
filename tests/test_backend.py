from fastapi.testclient import TestClient

from backend.main import app

client = TestClient(app)


def test_root_endpoint_returns_running_status():
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {
        "application": "AI Network Change Risk Advisor",
        "status": "running",
    }


def test_analyze_change_returns_risk_result():
    payload = {
        "change_title": "Router firmware update",
        "change_description": "Upgrade edge routers before maintenance window",
        "affected_service": "Identity Service",
        "change_type": "Maintenance",
    }
    response = client.post("/analyze-change", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert 0 <= data["risk_score"] <= 100
    assert data["risk_level"] in {"Low", "Medium", "High"}
    assert "Risk assessment" in data["summary"]
