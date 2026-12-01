import asyncio
import hashlib
import json
import time
from datetime import timedelta

from sqlalchemy import select
from sqlalchemy.orm import Session

from app.agents.communication_scanner import CommunicationScanner
from app.agents.regulatory_tracker import RegulatoryTracker
from app.agents.report_generator import ReportGenerator
from app.agents.transaction_monitor import TransactionMonitor
from app.core.config import get_settings
from app.models import AuditEvent, Case, Escalation, Evidence, Finding, Report, now_utc
from app.services.audit import append_event

AGENTS = [TransactionMonitor(), CommunicationScanner(), RegulatoryTracker(), ReportGenerator()]


async def analyze_case(db: Session, case: Case) -> list[Finding]:
    evidence = list(db.query(Evidence).filter(Evidence.case_id == case.id).all())
    evidence_ids = sorted(e.id for e in evidence)
    previous_run = db.scalar(
        select(AuditEvent)
        .where(
            AuditEvent.case_id == case.id,
            AuditEvent.event_type.in_(["analysis.completed", "analysis.incomplete"]),
        )
        .order_by(AuditEvent.sequence.desc())
        .limit(1)
    )
    if (
        previous_run
        and previous_run.event_type == "analysis.completed"
        and previous_run.details.get("coverage_complete") is True
        and previous_run.details.get("evidence_ids") == evidence_ids
    ):
        append_event(
            db,
            case,
            "analysis.duplicate_skipped",
            {"source_event_id": previous_run.id, "evidence_ids": evidence_ids},
        )
        db.commit()
        prior_ids = previous_run.details.get("finding_ids", [])
        return (
            list(db.scalars(select(Finding).where(Finding.id.in_(prior_ids))).all())
            if prior_ids
            else []
        )
    append_event(db, case, "analysis.started", {"agent_order": [a.agent_id for a in AGENTS]})
    db.flush()
    findings = []
    failed_agents = []
    for agent in AGENTS:
        start = time.monotonic()
        try:
            result = await asyncio.wait_for(
                agent.run(case, evidence), timeout=get_settings().agent_timeout_seconds
            )
        except Exception as exc:  # noqa: BLE001 - isolate agent failures and keep case processing alive
            failed_agents.append(agent.agent_id)
            finding = Finding(
                case_id=case.id,
                agent_id=agent.agent_id,
                status="UNAVAILABLE",
                summary="Agent execution failed; coverage is incomplete.",
                explanation=f"Execution failed with {type(exc).__name__}; retry is available.",
                risk_score=0,
                confidence=0,
                evidence_ids=[],
                uncertainty=["AGENT_EXECUTION_FAILED", "ANALYSIS_COVERAGE_INCOMPLETE"],
                duration_ms=int((time.monotonic() - start) * 1000),
            )
            db.add(finding)
            db.flush()
            findings.append(finding)
            append_event(
                db,
                case,
                "agent.failed",
                {"agent_id": agent.agent_id, "finding_id": finding.id, "error_type": type(exc).__name__},
            )
            continue
        finding = Finding(
            case_id=case.id,
            agent_id=result.agent_id,
            status=result.status,
            summary=result.summary,
            explanation=result.explanation,
            risk_score=result.risk_score,
            confidence=result.confidence,
            evidence_ids=result.evidence_ids,
            uncertainty=result.uncertainty,
            model=result.model,
            token_usage=result.token_usage or {},
            duration_ms=int((time.monotonic() - start) * 1000),
        )
        db.add(finding)
        db.flush()
        findings.append(finding)
        append_event(
            db,
            case,
            "agent.completed",
            {"agent_id": result.agent_id, "finding_id": finding.id, "status": result.status},
        )
    material = [f for f in findings if f.status in {"FINDING", "REVIEW_REQUIRED"}]
    if material:
        case.risk_score = max(f.risk_score for f in material)
        case.confidence = max(f.confidence for f in material)
        case.priority = (
            "P1_CRITICAL"
            if case.risk_score >= 85
            else "P2_HIGH"
            if case.risk_score >= 70
            else "P3_MEDIUM"
            if case.risk_score >= 50
            else "P4_LOW"
        )
        case.status = (
            "AWAITING_REVIEW" if any(f.status == "FINDING" for f in material) else "REVIEW_REQUIRED"
        )
    elif failed_agents or any(f.status in {"UNAVAILABLE", "REVIEW_REQUIRED"} for f in findings):
        case.status = "REVIEW_REQUIRED"
    else:
        case.status = "ANALYZED"
    supporting = {
        evidence_id for f in findings if f.status == "FINDING" for evidence_id in f.evidence_ids
    }
    contradicting = {
        evidence_id for f in findings if f.status == "NO_FINDING" for evidence_id in f.evidence_ids
    }
    conflict = bool(supporting & contradicting) or any(f.uncertainty for f in material)
    if (
        case.status in {"AWAITING_REVIEW", "REVIEW_REQUIRED"}
        and not db.query(Escalation)
        .filter(Escalation.case_id == case.id, Escalation.status == "OPEN")
        .first()
    ):
        tier = (
            "T4" if case.priority == "P1_CRITICAL" else "T3" if case.priority == "P2_HIGH" else "T2"
        )
        reason = (
            "High-risk finding requires human review."
            if case.status == "AWAITING_REVIEW"
            else "Evidence coverage or verification is incomplete; human review is required."
        )
        escalation = Escalation(
            case_id=case.id,
            tier=tier,
            reason=reason,
            assigned_role="Compliance reviewer",
            due_at=now_utc()
            + timedelta(minutes=5 if tier == "T4" else 30 if tier == "T3" else 240),
        )
        db.add(escalation)
        db.flush()
        append_event(
            db,
            case,
            "escalation.created",
            {
                "escalation_id": escalation.id,
                "tier": tier,
                "reason": reason,
                "due_at": escalation.due_at,
            },
        )
    append_event(
        db,
        case,
        "analysis.incomplete" if failed_agents or any(f.status == "UNAVAILABLE" for f in findings) else "analysis.completed",
        {
            "risk_score": case.risk_score,
            "confidence": case.confidence,
            "priority": case.priority,
            "conflict": conflict,
            "evidence_ids": evidence_ids,
            "finding_ids": [f.id for f in findings],
            "failed_agents": failed_agents,
            "coverage_complete": not failed_agents and all(f.status != "UNAVAILABLE" for f in findings),
        },
    )
    snapshot = {
        "case_id": case.id,
        "title": case.title,
        "description": case.description,
        "risk_score": case.risk_score,
        "confidence": case.confidence,
        "coverage_complete": not failed_agents and all(f.status != "UNAVAILABLE" for f in findings),
        "priority": case.priority,
        "findings": [
            {
                "agent_id": f.agent_id,
                "status": f.status,
                "summary": f.summary,
                "evidence_ids": f.evidence_ids,
            }
            for f in findings
        ],
        "coverage": {
            "complete": not failed_agents and all(f.status != "UNAVAILABLE" for f in findings),
            "failed_agents": failed_agents,
            "unavailable_agents": [f.agent_id for f in findings if f.status == "UNAVAILABLE"],
        },
        "agent_disagreements": [
            {"evidence_id": evidence_id, "statuses": [f.status for f in findings if evidence_id in f.evidence_ids]}
            for evidence_id in evidence_ids
            if len({f.status for f in findings if evidence_id in f.evidence_ids}) > 1
        ],
        "human_decisions": [
            {"reviewer": review.reviewer, "decision": review.decision, "notes": review.notes,
             "created_at": review.created_at.isoformat()}
            for review in case.reviews
        ],
        "evidence": [
            {
                "id": e.id,
                "kind": e.kind,
                "source": e.source,
                "summary": e.summary,
                "provenance": e.provenance,
            }
            for e in evidence
        ],
    }
    snapshot["snapshot_sha256"] = hashlib.sha256(
        json.dumps(snapshot, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode()
    ).hexdigest()
    report = Report(
        case_id=case.id,
        title=f"Investigation summary: {case.title}",
        content="\n".join(
            [
                f"Case: {case.title}",
                f"Status: {case.status}",
                f"Risk: {case.risk_score} | Evidence confidence: {case.confidence}",
                f"Snapshot SHA-256: {snapshot['snapshot_sha256']}",
                f"Coverage complete: {snapshot['coverage']['complete']}",
                f"Unavailable agents: {', '.join(snapshot['coverage']['unavailable_agents']) or 'None'}",
                "",
                *[f"{f.agent_id} ({f.status}): {f.summary} — {f.explanation}" for f in findings],
                "",
                "Evidence source references:",
                *[
                    f"{item['id']}: {item['source']}"
                    for item in snapshot["evidence"]
                ],
                "",
                "Agent disagreements:",
                *[
                    f"{item['evidence_id']}: {', '.join(item['statuses'])}"
                    for item in snapshot["agent_disagreements"]
                ],
                "",
                "Human decisions recorded before this report:",
                *[
                    f"{item['reviewer']} — {item['decision']}: {item['notes']}"
                    for item in snapshot["human_decisions"]
                ],
                "",
                "This report is decision support, not a legal finding. Human review is required where indicated.",
            ]
        ),
        snapshot=snapshot,
    )
    db.add(report)
    append_event(
        db,
        case,
        "report.generated",
        {
            "report_id": report.id,
            "snapshot_agent_count": len(findings),
            "snapshot_sha256": snapshot["snapshot_sha256"],
        },
    )
    db.commit()
    return findings
