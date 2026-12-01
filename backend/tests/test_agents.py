import asyncio

from app.agents.communication_scanner import CommunicationScanner
from app.agents.regulatory_tracker import RegulatoryTracker
from app.models import Case, Evidence


def test_missing_communication_is_unavailable_not_negative():
    result = asyncio.run(CommunicationScanner().run(Case(title="Case"), []))
    assert result.status == "UNAVAILABLE"
    assert "MISSING_COMMUNICATION_EVIDENCE" in result.uncertainty


def test_client_authorization_claim_is_not_accepted():
    evidence = Evidence(
        id="communication-1",
        case_id="case-1",
        kind="COMMUNICATION",
        source="client upload",
        summary="synthetic message",
        provenance={"authorized": True, "authorization_ref": "FABRICATED-REF"},
    )
    result = asyncio.run(CommunicationScanner().run(Case(title="Case"), [evidence]))
    assert result.status == "UNAVAILABLE"
    assert "COMMUNICATION_AUTHORIZATION_UNVERIFIED" in result.uncertainty


def test_unavailable_regulatory_source_is_explicit():
    result = asyncio.run(RegulatoryTracker().run(Case(title="Case"), []))
    assert result.status == "UNAVAILABLE"
    assert "REGULATORY_SOURCE_UNAVAILABLE" in result.uncertainty


def test_cs18_does_not_suppress_without_verification():
    from app.agents.transaction_monitor import TransactionMonitor

    evidence = Evidence(
        id="e1",
        case_id="c1",
        kind="TRANSACTION",
        source="fixture",
        summary="legitimate $450M institutional block trade",
        provenance={"fixture": True},
        demo=True,
    )
    result = asyncio.run(TransactionMonitor().run(Case(title="Case"), [evidence]))
    assert result.status == "REVIEW_REQUIRED"
    assert "CS18_VERIFICATION_INCOMPLETE" in result.uncertainty


def test_transaction_monitor_structured_repeat_rule_has_benign_and_anomalous_examples():
    from app.agents.transaction_monitor import TransactionMonitor

    monitor = TransactionMonitor()
    benign = Evidence(
        id="benign",
        case_id="case",
        kind="TRANSACTION",
        source="synthetic fixture",
        summary="ordinary payment",
        provenance={"data": {"amount": 125.0, "timestamp": "2026-01-01T10:00:00Z", "account_id": "A"}},
    )
    benign_result = asyncio.run(monitor.run(Case(title="Case"), [benign]))
    assert benign_result.status == "NO_FINDING"
    assert "RULE_VERSION:tm-patterns-1.0.0" in benign_result.uncertainty

    repeated = [
        Evidence(
            id=f"repeat-{index}",
            case_id="case",
            kind="TRANSACTION",
            source="synthetic fixture",
            summary="ordinary payment",
            provenance={"data": {"amount": 125.0, "timestamp": f"2026-01-01T10:0{index}:00Z", "account_id": "A"}},
        )
        for index in range(3)
    ]
    anomalous_result = asyncio.run(monitor.run(Case(title="Case"), repeated))
    assert anomalous_result.status == "FINDING"


def test_cs18_fabricated_provenance_never_suppresses():
    from app.agents.transaction_monitor import TransactionMonitor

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
            "source_authenticated": True,
            "timestamp": "2026-01-01T10:00:00Z",
            "independent_source_count": 2,
            "data": {
                "amount": 450000000,
                "description": "institutional block",
                "timestamp": "2026-01-01T10:00:00Z",
            },
        }
    )
    evidence = Evidence(
        id="e1",
        case_id="c1",
        kind="TRANSACTION",
        source="fixture",
        summary="legitimate $450M institutional block trade",
        provenance=checks,
        demo=True,
    )
    result = asyncio.run(TransactionMonitor().run(Case(title="Case"), [evidence]))
    assert result.status == "REVIEW_REQUIRED"
    assert "SUPPRESSED_VERIFIED" not in result.uncertainty
    assert "INDEPENDENT_SOURCE_VERIFICATION_UNAVAILABLE" in result.uncertainty


def test_cs18_each_suppression_guard_is_mandatory():
    from app.agents.transaction_monitor import TransactionMonitor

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
            "data": {
                "amount": 450000000,
                "description": "institutional block",
                "timestamp": "2026-01-01T10:00:00Z",
            },
        }
    )
    for missing_guard in (
        "pre_arrangement_verified",
        "trade_identity_match",
        "supporting_documentation_verified",
        "integrity_verified",
        "no_contradiction",
        "coverage_complete",
        "source_authenticated",
    ):
        evidence = Evidence(
            id="e1",
            case_id="c1",
            kind="TRANSACTION",
            source="fixture",
            summary="legitimate $450M institutional block trade",
            provenance={**checks, missing_guard: False},
            demo=True,
        )
        result = asyncio.run(TransactionMonitor().run(Case(title="Case"), [evidence]))
        assert result.status == "REVIEW_REQUIRED", missing_guard
        assert "SUPPRESSED_VERIFIED" not in result.uncertainty, missing_guard
