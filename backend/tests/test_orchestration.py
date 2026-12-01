import asyncio
from itertools import pairwise

from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session
from sqlalchemy.pool import StaticPool

from app.db import Base
from app.models import AuditEvent, Case, Evidence, Finding, Report
from app.orchestrator.coordinator import analyze_case
from app.services.audit import verify_events


def test_coordinator_persists_agent_results_audit_and_report():
    engine = create_engine(
        "sqlite://", connect_args={"check_same_thread": False}, poolclass=StaticPool
    )
    Base.metadata.create_all(engine)
    with Session(engine, expire_on_commit=False) as db:
        case = Case(title="Synthetic test case", description="test", demo=True)
        db.add(case)
        db.flush()
        db.add(
            Evidence(
                case_id=case.id,
                kind="TRANSACTION",
                source="test fixture",
                summary="unusual deposit pattern",
                provenance={"fixture": True},
                demo=True,
            )
        )
        db.commit()
        result = asyncio.run(analyze_case(db, case))
        assert {f.agent_id for f in result} == {"TM", "CS", "RU", "RG"}
        assert db.scalar(select(Finding).where(Finding.agent_id == "TM")).status == "FINDING"
        assert db.scalar(select(Finding).where(Finding.agent_id == "CS")).status == "UNAVAILABLE"
        events = db.scalars(
            select(AuditEvent).where(AuditEvent.case_id == case.id).order_by(AuditEvent.sequence)
        ).all()
        assert [event.sequence for event in events] == list(range(1, len(events) + 1))
        assert verify_events(events) == (True, None)
        for previous, current in pairwise(events):
            assert current.previous_hash == previous.event_hash
        events[1].details = {**events[1].details, "tampered": True}
        assert verify_events(events) == (False, events[1].sequence)
        events[1].details.pop("tampered")
        report = db.scalar(select(Report).where(Report.case_id == case.id))
        assert report and report.snapshot["case_id"] == case.id
        assert case.status == "AWAITING_REVIEW"
