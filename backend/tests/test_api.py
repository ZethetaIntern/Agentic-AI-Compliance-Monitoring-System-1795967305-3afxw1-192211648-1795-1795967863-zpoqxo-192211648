import re
from pathlib import Path

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy.pool import StaticPool

from app.core.config import get_settings
from app.db import Base, get_db
from app.llm.providers.gemini import GeminiProvider
from app.main import app


@pytest.fixture
def client():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    test_session = sessionmaker(bind=engine, expire_on_commit=False)

    def override_db():
        session = test_session()
        try:
            yield session
        finally:
            session.close()

    app.dependency_overrides[get_db] = override_db
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    Base.metadata.drop_all(engine)
    engine.dispose()


def test_case_analysis_review_and_report_lifecycle(client):
    created = client.post(
        "/api/v1/cases", json={"title": "API integration test", "description": "Synthetic only"}
    )
    assert created.status_code == 201
    case_id = created.json()["id"]
    evidence = client.post(
        f"/api/v1/cases/{case_id}/evidence",
        json={
            "kind": "TRANSACTION",
            "source": "test fixture",
            "summary": "unusual transaction frequency",
        },
    )
    assert evidence.status_code == 201
    analyzed = client.post(f"/api/v1/cases/{case_id}/analyze")
    assert analyzed.status_code == 200
    assert len(analyzed.json()["findings"]) == 4
    events = client.get(f"/api/v1/cases/{case_id}/events").json()
    assert [e["sequence"] for e in events] == list(range(1, len(events) + 1))
    assert client.get(f"/api/v1/cases/{case_id}/events/verify").json()["valid"]
    duplicate = client.post(f"/api/v1/cases/{case_id}/analyze")
    assert duplicate.status_code == 200
    assert len(client.get(f"/api/v1/cases/{case_id}").json()["findings"]) == 4
    review = client.post(
        f"/api/v1/cases/{case_id}/review",
        json={
            "reviewer": "Test reviewer",
            "decision": "NEEDS_MORE_EVIDENCE",
            "notes": "Verify source",
        },
    )
    assert review.status_code == 200
    reports = client.get(f"/api/v1/cases/{case_id}/reports").json()
    assert reports
    assert "Snapshot SHA-256:" in reports[0]["content"]
    pdf = client.get(f"/api/v1/reports/{reports[0]['id']}/download?format=pdf")
    assert pdf.status_code == 200 and pdf.headers["content-type"] == "application/pdf"
    csv_export = client.get(f"/api/v1/reports/{reports[0]['id']}/download?format=csv")
    assert csv_export.status_code == 200
    assert csv_export.headers["content-type"].startswith("text/csv")
    assert "case_id,agent_id,status" in csv_export.text


def test_csv_import_retains_invalid_rows(client):
    case = client.post(
        "/api/v1/cases", json={"title": "CSV integration test", "description": "Synthetic only"}
    ).json()
    response = client.post(
        f"/api/v1/imports/transactions?case_id={case['id']}",
        files={
            "file": (
                "sample.csv",
                b"amount,description\n12.5,normal\nnot-a-number,broken\n12.5,normal\n",
                "text/csv",
            )
        },
    )
    assert response.status_code == 200
    body = response.json()
    assert body["valid_rows"] == 1
    assert len(body["invalid_rows"]) == 2
    assert len(client.get(f"/api/v1/cases/{case['id']}/evidence").json()) == 1


@pytest.mark.parametrize("scenario_number", range(1, 21), ids=lambda n: f"CS-{n:02}")
def test_scenario_execution_is_traceable_and_evidence_bounded(client, monkeypatch, scenario_number):
    monkeypatch.setattr(GeminiProvider, "available", property(lambda self: False))
    scenario_id = f"CS-{scenario_number:02}"
    metadata = client.get("/api/v1/scenarios").json()
    item = next(row for row in metadata if row["id"] == scenario_id)
    assert item["documented"] is True
    assert item["automated_test"] is True
    result = client.post(f"/api/v1/scenarios/{scenario_id}/execute")
    assert result.status_code == 201
    assert result.json()["demo"] is True
    case_id = result.json()["case_id"]
    detail = client.get(f"/api/v1/cases/{case_id}").json()
    assert detail["demo"] is True
    assert "DEMO EXECUTION" in detail["title"]
    assert {finding["agent_id"] for finding in detail["findings"]} == {"TM", "CS", "RU", "RG"}
    assert detail["status"] in {"ANALYZED", "AWAITING_REVIEW", "REVIEW_REQUIRED"}

    evidence_ids = {evidence["id"] for evidence in detail["evidence"]}
    assert evidence_ids
    assert all(evidence["demo"] for evidence in detail["evidence"])
    assert all(
        finding["status"] in {"FINDING", "NO_FINDING", "UNAVAILABLE", "REVIEW_REQUIRED", "READY"}
        for finding in detail["findings"]
    )
    for finding in detail["findings"]:
        assert set(finding["evidence_ids"]) <= evidence_ids
        if finding["status"] == "FINDING":
            assert finding["evidence_ids"], f"unsupported finding in {scenario_id}"

    doc_path = (
        Path(__file__).resolve().parents[2] / "tests" / "scenarios" / scenario_id / "scenario.md"
    )
    doc = doc_path.read_text(encoding="utf-8")
    primary_header = next(line for line in doc.splitlines() if "Primary agents:" in line)
    primary = set(re.findall(r"TM|CS|RU|RG", primary_header.split("Primary agents:", 1)[1]))
    observed_domains = {
        evidence["provenance"].get("agent_domain")
        for evidence in detail["evidence"]
        if evidence["provenance"].get("agent_domain")
    }
    assert primary - {"RG"} <= observed_domains

    events = client.get(f"/api/v1/cases/{case_id}/events").json()
    event_types = [event["event_type"] for event in events]
    assert event_types.count("agent.completed") == 4
    assert event_types.index("analysis.started") < event_types.index("analysis.completed")
    assert event_types.index("analysis.completed") < event_types.index("report.generated")
    assert client.get(f"/api/v1/cases/{case_id}/events/verify").json()["valid"]
    reports = client.get(f"/api/v1/cases/{case_id}/reports").json()
    assert reports and detail["title"] in reports[0]["content"]
    assert "not a reproduction" in result.json()["note"]
    assert "legal finding" in result.json()["note"]
    assert client.get(f"/api/v1/reports/{reports[0]['id']}/download?format=csv").status_code == 200

    if scenario_id == "CS-18":
        tm = next(finding for finding in detail["findings"] if finding["agent_id"] == "TM")
        assert tm["status"] == "REVIEW_REQUIRED"
        assert "CS18_VERIFICATION_INCOMPLETE" in tm["uncertainty"]


def test_cs18_structured_verified_fixture_is_suppressed_without_escalation(client):
    case = client.post(
        "/api/v1/cases",
        json={
            "title": "DEMO CS-18 verified fixture",
            "description": "Synthetic only",
            "demo": True,
        },
    ).json()
    checks = {
        key: True
        for key in (
            "pre_arrangement_verified",
            "trade_identity_match",
            "supporting_documentation_verified",
            "integrity_verified",
            "no_contradiction",
            "coverage_complete",
            "source_authenticated",
        )
    }
    checks.update(
        {
            "timestamp": "2026-01-01T10:00:00Z",
            "independent_source_count": 2,
            "freshness_score": 1.0,
            "data": {
                "amount": 450000000,
                "description": "institutional block trade",
                "timestamp": "2026-01-01T10:00:00Z",
            },
        }
    )
    assert (
        client.post(
            f"/api/v1/cases/{case['id']}/evidence",
            json={
                "kind": "TRANSACTION",
                "source": "synthetic verified fixture",
                "summary": "legitimate $450M institutional block trade",
                "provenance": checks,
            },
        ).status_code
        == 201
    )
    result = client.post(f"/api/v1/cases/{case['id']}/analyze")
    assert result.status_code == 200
    tm = next(item for item in result.json()["findings"] if item["agent_id"] == "TM")
    assert tm["status"] == "NO_FINDING"
    assert "SUPPRESSED_VERIFIED" in tm["summary"]
    assert client.get(f"/api/v1/cases/{case['id']}").json()["status"] == "ANALYZED"
    open_for_case = [
        item for item in client.get("/api/v1/escalations").json() if item["case_id"] == case["id"]
    ]
    assert not open_for_case


def test_cs20_records_all_four_agents_and_report_provenance(client):
    result = client.post("/api/v1/scenarios/CS-20/execute")
    assert result.status_code == 201
    case_id = result.json()["case_id"]
    detail = client.get(f"/api/v1/cases/{case_id}").json()
    assert result.json()["demo"] is True
    assert {item["agent_id"] for item in detail["findings"]} == {"TM", "CS", "RU", "RG"}
    evidence_ids = {item["id"] for item in detail["evidence"]}
    assert {item["kind"] for item in detail["evidence"]} == {
        "TRANSACTION",
        "COMMUNICATION",
        "REGULATORY",
    }
    assert all(set(item["evidence_ids"]) <= evidence_ids for item in detail["findings"])
    events = client.get(f"/api/v1/cases/{case_id}/events").json()
    assert [
        event["details"].get("agent_id")
        for event in events
        if event["event_type"] == "agent.completed"
    ] == ["TM", "CS", "RU", "RG"]
    report = client.get(f"/api/v1/cases/{case_id}/reports").json()[0]
    assert report["content"] and detail["title"] in report["content"]
    assert client.get(f"/api/v1/cases/{case_id}/events/verify").json()["valid"]


def test_regulatory_source_requires_explicit_allowlist(client, monkeypatch):
    settings = get_settings()
    monkeypatch.setattr(
        "app.api.routes.get_settings",
        lambda: settings.model_copy(update={"regulatory_allowed_domains": "example.gov"}),
    )
    denied = client.post(
        "/api/v1/sources", json={"name": "Untrusted", "url": "https://example.com/rule"}
    )
    assert denied.status_code == 422
    accepted = client.post(
        "/api/v1/sources", json={"name": "Configured source", "url": "https://example.gov/rule"}
    )
    assert accepted.status_code == 201


def test_gemini_status_and_explicit_connectivity_probe(client, monkeypatch):
    unconfigured = get_settings().model_copy(update={"gemini_api_key": ""})
    monkeypatch.setattr("app.api.routes.get_settings", lambda: unconfigured)
    monkeypatch.setattr("app.llm.providers.gemini.get_settings", lambda: unconfigured)
    health = client.get("/api/v1/health").json()
    assert health["llm"]["configured"] is False
    assert health["llm"]["availability"] == "not_configured"
    probe = client.post("/api/v1/settings/provider-check").json()
    assert probe == {
        "provider": "gemini",
        "configured": False,
        "available": False,
        "status": "NOT_CONFIGURED",
        "model": None,
    }

    configured = unconfigured.model_copy(update={"gemini_api_key": "synthetic-test-key"})
    monkeypatch.setattr("app.api.routes.get_settings", lambda: configured)
    monkeypatch.setattr("app.llm.providers.gemini.get_settings", lambda: configured)
    monkeypatch.setattr("app.api.routes.GeminiProvider.available", property(lambda self: True))

    async def successful_probe(self):
        return None

    monkeypatch.setattr("app.api.routes.GeminiProvider.check_connectivity", successful_probe)
    live_status = client.post("/api/v1/settings/provider-check").json()
    assert live_status["configured"] is True
    assert live_status["available"] is True
    assert live_status["status"] == "AVAILABLE"
    assert "synthetic-test-key" not in str(live_status)
