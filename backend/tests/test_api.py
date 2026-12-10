from fastapi.testclient import TestClient

from app.main import app


client = TestClient(app)


def test_health_reports_demo_mode():
    response = client.get("/health")
    assert response.status_code == 200
    body = response.json()
    assert body["status"] == "ok"
    assert body["demo_mode"] is True
    assert body["tiger_cloud_connected"] is False


def test_dashboard_has_demo_source():
    response = client.get("/api/v1/dashboard?days=30")
    assert response.status_code == 200
    body = response.json()
    assert body["source"] == "fictional-demo"
    assert body["summary"]["total_sales"] >= 0
    assert len(body["trends"]) >= 0


def test_result_limits_are_enforced():
    assert client.get("/api/v1/products/top?limit=51").status_code == 422
    assert client.get("/api/v1/sales/trends?days=91").status_code == 422


def test_assistant_is_explicitly_demo():
    response = client.post(
        "/api/v1/assistant/query",
        json={"question": "Which branch generated the highest revenue?", "limit": 5},
    )
    assert response.status_code == 200
    body = response.json()
    assert body["mode"] == "demo"
    assert body["source"] == "fictional-demo"
    assert body["sql"]
