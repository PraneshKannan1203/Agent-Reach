from datetime import datetime, timezone

from fastapi.testclient import TestClient
from market_research_agent.main import app
from market_research_agent import storage
from market_research_agent.collectors.base import CollectionResult
from market_research_agent.schemas import ResearchBriefCreate, SourceDocument, SourceStatus
from market_research_agent.services import research
from market_research_agent.services.reporting import build_report


def _sample_result(brief, errors=None):
    return CollectionResult(
        documents=[SourceDocument(
            id="",
            run_id="",
            subject=brief.company,
            source_name="wikipedia",
            url="https://en.wikipedia.org/wiki/ClickPost",
            title="ClickPost",
            publisher="Wikipedia",
            source_updated_at=datetime(2026, 12, 11, tzinfo=timezone.utc),
            retrieved_at=datetime(2026, 12, 12, tzinfo=timezone.utc),
            excerpt="A logistics software company.",
            content_hash="test-hash",
        )],
        errors=errors or [],
    )


def test_health():
    with TestClient(app) as client:
        response = client.get("/api/v1/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_create_and_get_research_run(monkeypatch, tmp_path):
    monkeypatch.setattr(storage, "_db_path", lambda: tmp_path / "test.sqlite3")
    monkeypatch.setattr(research.WebCollector, "collect", lambda self, brief: _sample_result(brief))
    with TestClient(app) as client:
        created = client.post("/api/v1/research-runs", json={
            "company": "ClickPost", "competitors": ["ExampleCo"], "geography": "India",
            "research_questions": ["What are the core products?"]
        })
        assert created.status_code == 201
        run_id = created.json()["id"]
        assert created.json()["status"] == "completed"
        assert created.json()["sources"][0]["url"] == "https://en.wikipedia.org/wiki/ClickPost"
        assert created.json()["sources"][0]["citation_id"] == "E1"
        assert "[E1]" in created.json()["report"]
        found = client.get(f"/api/v1/research-runs/{run_id}")
        assert found.status_code == 200
        assert found.json()["brief"]["competitors"] == ["ExampleCo"]
        assert found.json()["sources"][0]["excerpt"] == "A logistics software company."
        history = client.get("/api/v1/research-runs")
        assert history.status_code == 200
        assert history.json()["total"] == 1


def test_partial_collection_is_disclosed(monkeypatch, tmp_path):
    monkeypatch.setattr(storage, "_db_path", lambda: tmp_path / "partial.sqlite3")
    monkeypatch.setattr(
        research.WebCollector, "collect",
        lambda self, brief: _sample_result(brief, ["One company could not be searched."]),
    )
    with TestClient(app) as client:
        response = client.post("/api/v1/research-runs", json={"company": "ClickPost"})
    assert response.status_code == 201
    result = response.json()
    assert result["status"] == "partial"
    assert result["source_statuses"][0]["status"] == "partial"
    assert "could not be searched" in result["source_statuses"][0]["error_message"]


def test_web_collector_normalizes_public_api_response(monkeypatch):
    from market_research_agent.collectors import web

    class FakeResponse:
        def __enter__(self):
            return self

        def __exit__(self, *_args):
            return False

        def read(self):
            return (
                b'{"query":{"pages":[{"title":"ClickPost",'
                b'"canonicalurl":"https://en.wikipedia.org/wiki/ClickPost",'
                b'"extract":"A logistics software company.",'
                b'"revisions":[{"timestamp":"2026-12-11T22:37:53Z"}]}]}}'
            )

    monkeypatch.setattr(web, "urlopen", lambda *_args, **_kwargs: FakeResponse())
    result = web.WebCollector().collect(research.ResearchBriefCreate(company="ClickPost"))
    assert len(result.documents) == 1
    document = result.documents[0]
    assert document.publisher == "Wikipedia"
    assert document.source_updated_at.isoformat() == "2026-12-11T22:37:53+00:00"
    assert document.url == "https://en.wikipedia.org/wiki/ClickPost"
    assert result.errors == []


def test_report_citation_order_matches_source_order():
    brief = ResearchBriefCreate(company="Zulu", competitors=["Alpha"])
    zulu = _sample_result(brief).documents[0]
    alpha = zulu.model_copy(update={
        "id": "alpha-id",
        "subject": "Alpha",
        "title": "Alpha",
        "url": "https://en.wikipedia.org/wiki/Alpha",
    })
    status = SourceStatus(
        source_name="wikipedia", status="completed", result_count=2,
        updated_at=datetime(2026, 12, 12, tzinfo=timezone.utc),
    )
    report = build_report(brief, [zulu, alpha], status)
    assert "### [E1] Alpha" in report
    assert "### [E2] ClickPost" in report


def test_no_results_are_marked_failed_and_explained(monkeypatch, tmp_path):
    monkeypatch.setattr(storage, "_db_path", lambda: tmp_path / "empty.sqlite3")
    monkeypatch.setattr(
        research.WebCollector, "collect",
        lambda self, brief: CollectionResult(documents=[], errors=[]),
    )
    with TestClient(app) as client:
        response = client.post("/api/v1/research-runs", json={"company": "Unknown"})
    assert response.status_code == 201
    result = response.json()
    assert result["status"] == "failed"
    assert "no matching pages" in result["source_statuses"][0]["error_message"]
    assert "No evidence pages" in result["report"]


def test_missing_run_returns_404(monkeypatch, tmp_path):
    monkeypatch.setattr(storage, "_db_path", lambda: tmp_path / "test.sqlite3")
    with TestClient(app) as client:
        response = client.get("/api/v1/research-runs/missing")
    assert response.status_code == 404
