from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_system_info_returns_service_metadata() -> None:
    response = client.get("/api/v1/system/info")

    assert response.status_code == 200
    payload = response.json()

    assert payload["name"] == "RelayOps"
    assert payload["version"] == "0.1.0"
    assert payload["environment"] == "development"
