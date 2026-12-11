from fastapi.testclient import TestClient
from market_research_agent.main import app
from market_research_agent import storage


def test_health():
    with TestClient(app) as client:
        response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_get_research_run(monkeypatch, tmp_path):
    monkeypatch.setattr(storage, "_db_path", lambda: tmp_path / "test.sqlite3")
    with TestClient(app) as client:
        created = client.post("/api/v1/research-runs", json={
            "company": "ClickPost", "competitors": ["ExampleCo"], "geography": "India",
            "research_questions": ["What are the core products?"]
        })
        assert created.status_code == 201
        run_id = created.json()["id"]
        assert created.json()["status"] == "draft"
        found = client.get(f"/api/v1/research-runs/{run_id}")
        assert found.status_code == 200
        assert found.json()["brief"]["competitors"] == ["ExampleCo"]
        history = client.get("/api/v1/research-runs")
        assert history.status_code == 200
        assert history.json()["total"] == 1


def test_missing_run_returns_404(monkeypatch, tmp_path):
    monkeypatch.setattr(storage, "_db_path", lambda: tmp_path / "test.sqlite3")
    with TestClient(app) as client:
        response = client.get("/api/v1/research-runs/missing")
    assert response.status_code == 404
