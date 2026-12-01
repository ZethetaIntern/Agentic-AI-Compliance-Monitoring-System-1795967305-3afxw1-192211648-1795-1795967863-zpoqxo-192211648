import csv
import hashlib
import io
import ipaddress
import json
import math
import re
import socket
from collections import Counter
from datetime import UTC, datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit

import httpx
from fastapi import APIRouter, Depends, File, HTTPException, Query, UploadFile
from fastapi.responses import Response
from reportlab.lib.pagesizes import letter
from reportlab.pdfgen import canvas
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.core.config import get_settings
from app.db import get_db
from app.llm.providers.gemini import GeminiProvider, GeminiProviderError
from app.models import (
    AuditEvent,
    Case,
    Escalation,
    Evidence,
    Finding,
    ImportedRecord,
    RegulatorySource,
    RegulatoryVersion,
    Report,
    Review,
)
from app.orchestrator.coordinator import analyze_case
from app.schemas import CaseCreate, EvidenceCreate, ReviewCreate, SourceCreate
from app.services.audit import append_event, verify_events

router = APIRouter()


def csv_safe(value):
    """Neutralize spreadsheet formula prefixes in untrusted exported values."""
    if not isinstance(value, str):
        return value
    probe = value.lstrip(" \t\r\n")
    if probe.startswith(("=", "+", "-", "@")):
        return "'" + value
    return value


def case_or_404(db: Session, case_id: str) -> Case:
    case = db.get(Case, case_id)
    if not case:
        raise HTTPException(404, "Case not found")
    return case


@router.get("/health")
def health(db: Session = Depends(get_db)):
    db.execute(select(1))
    settings = get_settings()
    return {
        "status": "ok",
        "database": "connected",
        "llm": {
            "provider": settings.llm_provider,
            "configured": settings.llm_available,
            "availability": "not_configured" if not settings.llm_available else "not_probed",
            "model": settings.gemini_model if settings.llm_available else None,
        },
        "demo_mode": settings.demo_mode,
    }


@router.get("/agents")
def agents(db: Session = Depends(get_db)):
    names = {
        "TM": "Transaction Monitor",
        "CS": "Communication Scanner",
        "RU": "Regulatory Update Tracker",
        "RG": "Report Generator",
    }
    output = []
    for key, name in names.items():
        last = db.scalar(
            select(Finding)
            .where(Finding.agent_id == key)
            .order_by(Finding.created_at.desc())
            .limit(1)
        )
        output.append(
            {
                "id": key,
                "name": name,
                "status": "READY" if key != "RU" else "SOURCE_ON_DEMAND",
                "last_execution": last.created_at if last else None,
                "last_result": last.status if last else None,
            }
        )
    return output


@router.get("/agents/{agent_id}/activity")
def agent_activity(agent_id: str, db: Session = Depends(get_db)):
    if agent_id not in {"TM", "CS", "RU", "RG"}:
        raise HTTPException(404, "Agent not found")
    rows = db.scalars(
        select(Finding)
        .where(Finding.agent_id == agent_id)
        .order_by(Finding.created_at.desc())
        .limit(100)
    ).all()
    return [
        {
            "id": f.id,
            "case_id": f.case_id,
            "status": f.status,
            "summary": f.summary,
            "confidence": f.confidence,
            "risk_score": f.risk_score,
            "duration_ms": f.duration_ms,
            "model": f.model,
            "created_at": f.created_at,
            "uncertainty": f.uncertainty,
        }
        for f in rows
    ]


@router.get("/sources")
def sources(db: Session = Depends(get_db)):
    configured = db.scalars(
        select(RegulatorySource).order_by(RegulatorySource.created_at.desc())
    ).all()
    rows = db.scalars(
        select(Evidence)
        .where(Evidence.kind == "REGULATORY")
        .order_by(Evidence.created_at.desc())
        .limit(200)
    ).all()
    return {
        "configured_sources": [
            {
                "id": s.id,
                "name": s.name,
                "url": s.url,
                "hostname": s.hostname,
                "active": s.active,
                "status": s.last_status,
                "last_checked_at": s.last_checked_at,
                "last_error": s.last_error,
            }
            for s in configured
        ],
        "case_evidence": [
            {
                "id": e.id,
                "source": e.source,
                "summary": e.summary,
                "provenance": e.provenance,
                "demo": e.demo,
                "retrieved_at": e.created_at,
                "status": "UNVERIFIED — reviewer validation required",
            }
            for e in rows
        ],
    }


@router.post("/sources", status_code=201)
def add_regulatory_source(payload: SourceCreate, db: Session = Depends(get_db)):
    parts = urlsplit(payload.url)
    try:
        port = parts.port
    except ValueError as exc:
        raise HTTPException(422, "Source URL contains an invalid port") from exc
    allowed = {
        d.strip().lower() for d in get_settings().regulatory_allowed_domains.split(",") if d.strip()
    }
    hostname = (parts.hostname or "").lower()
    if (
        parts.scheme != "https"
        or not hostname
        or parts.username
        or parts.password
        or port not in (None, 443)
    ):
        raise HTTPException(
            422, "Source URL must use HTTPS on the default port and contain no credentials"
        )
    if hostname not in allowed:
        raise HTTPException(422, "Source hostname is not in REGULATORY_ALLOWED_DOMAINS")
    try:
        addresses = {item[4][0] for item in socket.getaddrinfo(hostname, 443, type=socket.SOCK_STREAM)}
        if not addresses or any(not ipaddress.ip_address(address).is_global for address in addresses):
            raise HTTPException(422, "Source hostname resolves to a non-public address")
    except socket.gaierror as exc:
        raise HTTPException(422, "Source hostname could not be resolved safely") from exc
    if db.scalar(select(RegulatorySource).where(RegulatorySource.url == payload.url)):
        raise HTTPException(409, "Source URL is already configured")
    record = RegulatorySource(name=payload.name, url=payload.url, hostname=hostname)
    db.add(record)
    db.commit()
    return {
        "id": record.id,
        "name": record.name,
        "url": record.url,
        "hostname": hostname,
        "status": record.last_status,
    }


@router.post("/sources/{source_id}/check")
async def check_regulatory_source(
    source_id: str, case_id: str | None = Query(default=None), db: Session = Depends(get_db)
):
    source = db.get(RegulatorySource, source_id)
    if not source or not source.active:
        raise HTTPException(404, "Active regulatory source not found")
    target_case = case_or_404(db, case_id) if case_id else None
    source.last_checked_at = datetime.now(UTC)
    try:
        async with (
            httpx.AsyncClient(follow_redirects=False, timeout=15.0) as client,
            client.stream(
                "GET", source.url, headers={"User-Agent": "ComplianceSourceTracker/0.1"}
            ) as response,
        ):
            if response.is_redirect:
                raise ValueError("Redirects are disabled for allowlisted sources")
            response.raise_for_status()
            chunks = []
            size = 0
            async for chunk in response.aiter_bytes():
                size += len(chunk)
                if size > 2 * 1024 * 1024:
                    raise ValueError("Source response exceeds the 2 MB limit")
                chunks.append(chunk)
            body = b"".join(chunks)
            last_modified = response.headers.get("last-modified")
        content_hash = hashlib.sha256(body).hexdigest()
        prior = db.scalar(
            select(RegulatoryVersion)
            .where(RegulatoryVersion.source_id == source.id)
            .order_by(RegulatoryVersion.retrieved_at.desc())
            .limit(1)
        )
        is_new = prior is None or prior.content_hash != content_hash
        text = body.decode("utf-8", errors="replace")
        title_match = re.search(r"<title[^>]*>(.*?)</title>", text, flags=re.IGNORECASE | re.DOTALL)
        title = (
            re.sub(r"\s+", " ", title_match.group(1)).strip()[:500] if title_match else source.name
        )
        version = RegulatoryVersion(
            source_id=source.id,
            content_hash=content_hash,
            title=title,
            excerpt=text[:4000],
            publication_date=None,
            is_new_version=is_new,
        )
        db.add(version)
        source.last_status = "UPDATED" if is_new else "UNCHANGED"
        source.last_error = None
        if target_case:
            evidence = Evidence(
                case_id=target_case.id,
                kind="REGULATORY",
                source=source.url,
                summary=f"Retrieved source {title}; content hash {content_hash}; new version: {is_new}.",
                provenance={
                    "source_id": source.id,
                    "version_id": version.id,
                    "content_hash": content_hash,
                    "retrieved_at": source.last_checked_at.isoformat(),
                    "last_modified_header": last_modified,
                    "publication_date": None,
                    "validated": False,
                },
                demo=target_case.demo,
            )
            db.add(evidence)
            append_event(
                db,
                target_case,
                "regulatory.source_retrieved",
                {
                    "source_id": source.id,
                    "version_id": version.id,
                    "content_hash": content_hash,
                    "new_version": is_new,
                },
            )
        db.commit()
        return {
            "source_id": source.id,
            "version_id": version.id,
            "status": source.last_status,
            "content_hash": content_hash,
            "title": title,
            "publication_date": None,
            "last_modified_header": last_modified,
            "review_required": True,
        }
    except (httpx.HTTPError, ValueError) as exc:
        source.last_status = "UNAVAILABLE"
        source.last_error = type(exc).__name__
        db.commit()
        return {
            "source_id": source.id,
            "status": source.last_status,
            "error": source.last_error,
            "coverage": "unavailable",
            "review_required": False,
        }


@router.get("/dashboard/summary")
def dashboard_summary(db: Session = Depends(get_db)):
    total = db.scalar(select(func.count(Case.id))) or 0
    open_count = (
        db.scalar(select(func.count(Case.id)).where(Case.status.in_(["OPEN", "AWAITING_REVIEW"])))
        or 0
    )
    review_count = (
        db.scalar(select(func.count(Case.id)).where(Case.status == "AWAITING_REVIEW")) or 0
    )
    escalated = (
        db.scalar(select(func.count(Case.id)).where(Case.priority.in_(["P1_CRITICAL", "P2_HIGH"])))
        or 0
    )
    recent = db.scalars(select(Case).order_by(Case.updated_at.desc()).limit(6)).all()
    priorities = db.execute(
        select(Case.priority, func.count(Case.id)).group_by(Case.priority)
    ).all()
    since = datetime.now(UTC) - timedelta(days=6)
    recent_dates = db.scalars(select(Case.created_at).where(Case.created_at >= since)).all()
    day_counts = Counter(date.date().isoformat() for date in recent_dates if date)
    trend = [
        {
            "date": (since.date() + timedelta(days=offset)).isoformat(),
            "count": day_counts.get((since.date() + timedelta(days=offset)).isoformat(), 0),
        }
        for offset in range(7)
    ]
    cases_without_evidence = (
        db.scalar(select(func.count(Case.id)).where(~Case.id.in_(select(Evidence.case_id)))) or 0
    )
    unavailable_runs = (
        db.scalar(select(func.count(Finding.id)).where(Finding.status == "UNAVAILABLE")) or 0
    )
    escalation_count = (
        db.scalar(select(func.count(Escalation.id)).where(Escalation.status == "OPEN")) or 0
    )
    return {
        "total_cases": total,
        "open_cases": open_count,
        "awaiting_review": review_count,
        "escalated": escalated,
        "open_escalations": escalation_count,
        "cases_without_evidence": cases_without_evidence,
        "unavailable_agent_runs": unavailable_runs,
        "case_trend": trend,
        "risk_distribution": {p: n for p, n in priorities},
        "recent_cases": [
            {
                "id": c.id,
                "title": c.title,
                "status": c.status,
                "priority": c.priority,
                "updated_at": c.updated_at,
                "demo": c.demo,
            }
            for c in recent
        ],
        "demo_data_present": any(c.demo for c in recent),
    }


@router.get("/cases")
def list_cases(
    search: str = "",
    status: str = "",
    priority: str = "",
    limit: int = 50,
    offset: int = 0,
    db: Session = Depends(get_db),
):
    query = select(Case)
    if search:
        query = query.where(Case.title.ilike(f"%{search}%"))
    if status:
        query = query.where(Case.status == status)
    if priority:
        query = query.where(Case.priority == priority)
    total = db.scalar(select(func.count()).select_from(query.subquery())) or 0
    rows = db.scalars(
        query.order_by(Case.updated_at.desc()).limit(min(max(limit, 1), 100)).offset(max(offset, 0))
    ).all()
    return {
        "items": [
            {
                "id": c.id,
                "title": c.title,
                "description": c.description,
                "status": c.status,
                "priority": c.priority,
                "risk_score": c.risk_score,
                "confidence": c.confidence,
                "assigned_reviewer": c.assigned_reviewer,
                "demo": c.demo,
                "created_at": c.created_at,
                "updated_at": c.updated_at,
                "evidence_count": len(c.evidence),
            }
            for c in rows
        ],
        "total": total,
        "limit": limit,
        "offset": offset,
    }


@router.post("/cases", status_code=201)
def create_case(payload: CaseCreate, db: Session = Depends(get_db)):
    case = Case(title=payload.title, description=payload.description, demo=payload.demo)
    db.add(case)
    db.flush()
    append_event(db, case, "case.created", {"demo": case.demo})
    db.commit()
    return {
        "id": case.id,
        "title": case.title,
        "status": case.status,
        "correlation_id": case.correlation_id,
        "demo": case.demo,
    }


@router.get("/cases/{case_id}")
def get_case(case_id: str, db: Session = Depends(get_db)):
    c = case_or_404(db, case_id)
    return {
        "id": c.id,
        "title": c.title,
        "description": c.description,
        "status": c.status,
        "priority": c.priority,
        "risk_score": c.risk_score,
        "confidence": c.confidence,
        "assigned_reviewer": c.assigned_reviewer,
        "demo": c.demo,
        "correlation_id": c.correlation_id,
        "created_at": c.created_at,
        "updated_at": c.updated_at,
        "findings": [
            {
                "id": f.id,
                "agent_id": f.agent_id,
                "status": f.status,
                "summary": f.summary,
                "explanation": f.explanation,
                "risk_score": f.risk_score,
                "confidence": f.confidence,
                "evidence_ids": f.evidence_ids,
                "uncertainty": f.uncertainty,
                "model": f.model,
                "token_usage": f.token_usage,
                "duration_ms": f.duration_ms,
                "created_at": f.created_at,
            }
            for f in c.findings
        ],
        "evidence": [
            {
                "id": e.id,
                "kind": e.kind,
                "source": e.source,
                "summary": e.summary,
                "provenance": e.provenance,
                "demo": e.demo,
                "created_at": e.created_at,
            }
            for e in c.evidence
        ],
        "reviews": [
            {
                "id": r.id,
                "reviewer": r.reviewer,
                "decision": r.decision,
                "notes": r.notes,
                "created_at": r.created_at,
            }
            for r in c.reviews
        ],
    }


@router.post("/cases/{case_id}/evidence", status_code=201)
def add_evidence(case_id: str, payload: EvidenceCreate, db: Session = Depends(get_db)):
    c = case_or_404(db, case_id)
    kind = payload.kind
    item = Evidence(
        case_id=c.id,
        kind=kind,
        source=payload.source,
        summary=payload.summary,
        provenance=payload.provenance,
        demo=c.demo,
    )
    db.add(item)
    append_event(
        db, c, "evidence.added", {"evidence_id": item.id, "kind": kind, "source": item.source}
    )
    db.commit()
    return {"id": item.id, "kind": item.kind, "source": item.source, "summary": item.summary}


@router.post("/cases/{case_id}/analyze")
async def analyze(case_id: str, db: Session = Depends(get_db)):
    case = case_or_404(db, case_id)
    findings = await analyze_case(db, case)
    return {
        "case_id": case.id,
        "status": case.status,
        "coverage_complete": all(f.status != "UNAVAILABLE" for f in findings),
        "unavailable_agents": [f.agent_id for f in findings if f.status == "UNAVAILABLE"],
        "priority": case.priority,
        "risk_score": case.risk_score,
        "confidence": case.confidence,
        "findings": [
            {
                "id": f.id,
                "agent_id": f.agent_id,
                "status": f.status,
                "summary": f.summary,
                "duration_ms": f.duration_ms,
            }
            for f in findings
        ],
    }


@router.get("/cases/{case_id}/evidence")
def list_evidence(case_id: str, db: Session = Depends(get_db)):
    case_or_404(db, case_id)
    rows = db.scalars(
        select(Evidence).where(Evidence.case_id == case_id).order_by(Evidence.created_at)
    ).all()
    return [
        {
            "id": e.id,
            "kind": e.kind,
            "source": e.source,
            "summary": e.summary,
            "provenance": e.provenance,
            "demo": e.demo,
            "created_at": e.created_at,
        }
        for e in rows
    ]


@router.get("/cases/{case_id}/events")
def list_events(case_id: str, db: Session = Depends(get_db)):
    case_or_404(db, case_id)
    rows = db.scalars(
        select(AuditEvent).where(AuditEvent.case_id == case_id).order_by(AuditEvent.sequence)
    ).all()
    return [
        {
            "id": e.id,
            "sequence": e.sequence,
            "event_type": e.event_type,
            "actor": e.actor,
            "correlation_id": e.correlation_id,
            "details": e.details,
            "previous_hash": e.previous_hash,
            "event_hash": e.event_hash,
            "created_at": e.created_at,
        }
        for e in rows
    ]


@router.get("/cases/{case_id}/events/verify")
def verify_case_events(case_id: str, db: Session = Depends(get_db)):
    case_or_404(db, case_id)
    rows = db.scalars(
        select(AuditEvent).where(AuditEvent.case_id == case_id).order_by(AuditEvent.sequence)
    ).all()
    valid, invalid_sequence = verify_events(rows)
    return {
        "case_id": case_id,
        "valid": valid,
        "event_count": len(rows),
        "invalid_sequence": invalid_sequence,
        "note": "Local hash-chain integrity check only; no independent immutable checkpoint is configured.",
    }


@router.post("/cases/{case_id}/review")
def review_case(case_id: str, payload: ReviewCreate, db: Session = Depends(get_db)):
    case = case_or_404(db, case_id)
    review = Review(
        case_id=case.id, reviewer=payload.reviewer, decision=payload.decision, notes=payload.notes
    )
    case.assigned_reviewer = payload.reviewer
    if payload.decision == "CLOSED":
        case.status = "CLOSED"
    elif payload.decision == "NEEDS_MORE_EVIDENCE":
        case.status = "INVESTIGATING"
    elif payload.decision == "ESCALATED":
        case.status = "ESCALATED"
    else:
        case.status = "INVESTIGATING"
    db.add(review)
    escalations = db.scalars(
        select(Escalation).where(Escalation.case_id == case.id, Escalation.status == "OPEN")
    ).all()
    for escalation in escalations:
        escalation.status = "OPEN" if payload.decision == "NEEDS_MORE_EVIDENCE" else "RESOLVED"
    append_event(
        db,
        case,
        "human.review_recorded",
        {
            "reviewer_label": payload.reviewer,
            "reviewer_identity_authenticated": False,
            "decision": payload.decision,
            "notes": payload.notes,
        },
        actor=payload.reviewer,
    )
    db.commit()
    return {"id": review.id, "case_id": case.id, "decision": review.decision, "status": case.status}


@router.get("/escalations")
def list_escalations(status: str = "OPEN", db: Session = Depends(get_db)):
    query = select(Escalation)
    if status:
        query = query.where(Escalation.status == status)
    rows = db.scalars(query.order_by(Escalation.created_at.desc()).limit(200)).all()
    return [
        {
            "id": e.id,
            "case_id": e.case_id,
            "tier": e.tier,
            "reason": e.reason,
            "status": e.status,
            "assigned_role": e.assigned_role,
            "due_at": e.due_at,
            "created_at": e.created_at,
        }
        for e in rows
    ]


@router.get("/cases/{case_id}/reports")
def case_reports(case_id: str, db: Session = Depends(get_db)):
    case_or_404(db, case_id)
    rows = db.scalars(
        select(Report).where(Report.case_id == case_id).order_by(Report.created_at.desc())
    ).all()
    return [
        {"id": r.id, "title": r.title, "content": r.content, "created_at": r.created_at}
        for r in rows
    ]


@router.get("/reports")
def reports(db: Session = Depends(get_db)):
    rows = db.scalars(select(Report).order_by(Report.created_at.desc()).limit(100)).all()
    return [
        {"id": r.id, "case_id": r.case_id, "title": r.title, "created_at": r.created_at}
        for r in rows
    ]


@router.get("/reports/{report_id}/download")
def download_report(report_id: str, format: str = "pdf", db: Session = Depends(get_db)):
    report = db.get(Report, report_id)
    if not report:
        raise HTTPException(404, "Report not found")
    if format == "txt":
        return Response(
            report.content,
            media_type="text/plain",
            headers={"Content-Disposition": f'attachment; filename="report-{report.id}.txt"'},
        )
    if format == "csv":
        output = io.StringIO()
        writer = csv.writer(output)
        writer.writerow(
            ["case_id", "agent_id", "status", "summary", "risk_score", "confidence", "evidence_ids"]
        )
        for item in report.snapshot.get("findings", []):
            writer.writerow(
                [
                    report.case_id,
                    item.get("agent_id"),
                    item.get("status"),
                    csv_safe(item.get("summary")),
                    report.snapshot.get("risk_score"),
                    report.snapshot.get("confidence"),
                    ";".join(item.get("evidence_ids", [])),
                ]
            )
        return Response(
            output.getvalue(),
            media_type="text/csv",
            headers={"Content-Disposition": f'attachment; filename="report-{report.id}.csv"'},
        )
    if format != "pdf":
        raise HTTPException(422, "Supported formats: pdf, txt, csv")
    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=letter)
    y = 750
    for line in (report.title + "\n\n" + report.content).splitlines():
        if y < 60:
            pdf.showPage()
            y = 750
        pdf.drawString(50, y, line[:110])
        y -= 16
    pdf.save()
    return Response(
        buffer.getvalue(),
        media_type="application/pdf",
        headers={"Content-Disposition": f'attachment; filename="report-{report.id}.pdf"'},
    )


@router.post("/imports/{kind}")
async def import_csv(
    kind: str,
    file: UploadFile = File(...),
    case_id: str | None = Query(default=None),
    db: Session = Depends(get_db),
):
    if kind not in {"transactions", "communications"}:
        raise HTTPException(404, "Import kind must be transactions or communications")
    if not file.filename or not file.filename.lower().endswith(".csv"):
        raise HTTPException(415, "Upload a CSV file")
    limit = get_settings().max_upload_mb * 1024 * 1024
    content = await file.read(limit + 1)
    if len(content) > limit:
        raise HTTPException(413, f"Maximum upload size is {get_settings().max_upload_mb} MB")
    try:
        decoded = content.decode("utf-8-sig")
    except UnicodeDecodeError as exc:
        raise HTTPException(422, "CSV must be UTF-8 encoded") from exc
    reader = csv.DictReader(io.StringIO(decoded))
    required = (
        {"amount", "description", "timestamp"}
        if kind == "transactions"
        else {"content", "timestamp", "authorization_ref"}
    )
    if not reader.fieldnames or not required.issubset(set(reader.fieldnames)):
        raise HTTPException(422, f"CSV requires columns: {', '.join(sorted(required))}")
    target_case = case_or_404(db, case_id) if case_id else None
    rows, errors, seen = [], [], set()
    for number, row in enumerate(reader, start=2):
        error = None
        if not row.get("description" if kind == "transactions" else "content", "").strip():
            error = "required text field is empty"
        if kind == "transactions":
            try:
                amount = float(row.get("amount", ""))
                if not math.isfinite(amount) or amount <= 0:
                    error = "amount must be a finite positive number"
            except ValueError:
                error = "amount must be numeric"
            try:
                transaction_time = datetime.fromisoformat(row.get("timestamp", ""))
                if transaction_time.tzinfo is None:
                    error = "timestamp must include a timezone"
            except ValueError:
                error = "timestamp must be an ISO 8601 date-time"
        else:
            try:
                datetime.fromisoformat(row.get("timestamp", ""))
            except ValueError:
                error = "timestamp must be an ISO 8601 date-time"
        fingerprint = json.dumps(row, sort_keys=True)
        if fingerprint in seen:
            error = "duplicate row"
        seen.add(fingerprint)
        record = ImportedRecord(
            kind=kind.upper(),
            source_file=file.filename[:240],
            row_number=number,
            data=row,
            error=error,
        )
        db.add(record)
        if error:
            errors.append({"row": number, "error": error})
        else:
            rows.append(row)
            if target_case:
                kind_name = "TRANSACTION" if kind == "transactions" else "COMMUNICATION"
                desc = (
                    row.get("description", "") if kind == "transactions" else row.get("content", "")
                )
                provenance = {"source_file": file.filename, "row_number": number, "data": row}
                db.add(
                    Evidence(
                        case_id=target_case.id,
                        kind=kind_name,
                        source=f"CSV upload: {file.filename} row {number}",
                        summary=desc[:10000],
                        provenance=provenance,
                        demo=target_case.demo,
                    )
                )
    if target_case:
        append_event(
            db,
            target_case,
            "csv.imported",
            {
                "kind": kind,
                "source_file": file.filename,
                "valid_rows": len(rows),
                "invalid_rows": len(errors),
            },
        )
    db.commit()
    return {
        "source_file": file.filename,
        "case_id": target_case.id if target_case else None,
        "valid_rows": len(rows),
        "invalid_rows": errors,
        "stored_rows": len(rows) + len(errors),
        "note": "Valid rows are linked to the selected case when case_id is provided. Invalid rows are retained with their validation error; nothing is silently discarded.",
    }


@router.get("/scenarios")
def list_scenarios():
    root = Path(__file__).resolve().parents[3] / "tests" / "scenarios"
    items = []
    for path in sorted(root.glob("CS-*/scenario.md")):
        first = path.read_text(encoding="utf-8").splitlines()[0]
        items.append(
            {
                "id": path.parent.name,
                "title": first.lstrip("# "),
                "documented": True,
                "automated_test": (
                    Path(__file__).resolve().parents[2] / "tests" / "test_api.py"
                ).exists(),
            }
        )
    return items


@router.post("/scenarios/{scenario_id}/execute", status_code=201)
async def execute_scenario(scenario_id: str, db: Session = Depends(get_db)):
    path = Path(__file__).resolve().parents[3] / "tests" / "scenarios" / scenario_id / "scenario.md"
    if not path.is_file() or not scenario_id.startswith("CS-"):
        raise HTTPException(404, "Scenario documentation not found")
    lines = path.read_text(encoding="utf-8").splitlines()
    title = lines[0].lstrip("# ")
    objective_idx = next((i for i, line in enumerate(lines) if line.startswith("## 1.")), 0)
    objective_end = next(
        (i for i in range(objective_idx + 1, len(lines)) if lines[i].startswith("## ")), len(lines)
    )
    fixture = " ".join(
        line.strip()
        for line in lines[objective_idx + 1 : objective_end]
        if line.strip() and not line.startswith("**")
    )[:2000]
    header = next((line for line in lines[:8] if "Primary agents:" in line), "")
    primary = re.search(r"Primary agents:\*\*\s*([^|]+)", header)
    agent_ids = set(re.findall(r"TM|CS|RU", primary.group(1) if primary else ""))
    evidence_lines = []
    evidence_start = next((i for i, line in enumerate(lines) if line.startswith("## 2.")), 0)
    evidence_end = next(
        (i for i in range(evidence_start + 1, len(lines)) if lines[i].startswith("## ")), len(lines)
    )
    evidence_lines = [
        line.strip(" -*")
        for line in lines[evidence_start:evidence_end]
        if line.strip().startswith("-") and "EV-" in line
    ]
    detection_text = " ".join(
        line.strip()
        for line in lines[evidence_start:evidence_end]
        if line.strip()
        and not line.startswith(("##", "**"))
        and "Evidence set:" not in line
        and not line.strip().startswith("-")
    )[:2000]
    case = Case(
        title=f"DEMO EXECUTION — {title}",
        description=f"Scenario documentation execution. Synthetic fixture only. {fixture}",
        demo=True,
    )
    db.add(case)
    db.flush()
    source_ref = {
        "document_path": str(path.relative_to(path.parents[3])),
        "scenario_id": scenario_id,
        "fixture": True,
    }
    # These are synthetic text fixtures taken from the preserved scenario document. The text
    # remains attributed to its originating domain; it is not converted to a legal conclusion.
    for agent_id, kind in (("TM", "TRANSACTION"), ("CS", "COMMUNICATION"), ("RU", "REGULATORY")):
        if agent_id in agent_ids:
            snippets = [fixture, detection_text, *evidence_lines]
            for index, snippet in enumerate(snippets):
                if snippet.strip():
                    db.add(
                        Evidence(
                            case_id=case.id,
                            kind=kind,
                            source=f"Scenario fixture {scenario_id} · {agent_id} · item {index + 1}",
                            summary=snippet[:2000],
                            provenance={**source_ref, "agent_domain": agent_id},
                            demo=True,
                        )
                    )
    append_event(
        db,
        case,
        "scenario.execution_started",
        {"scenario_id": scenario_id, "fixture": True, "primary_agents": sorted(agent_ids)},
    )
    db.commit()
    await analyze_case(db, case)
    return {
        "scenario_id": scenario_id,
        "case_id": case.id,
        "demo": True,
        "status": case.status,
        "priority": case.priority,
        "note": "This is an application execution over synthetic scenario text, not a reproduction of a documented outcome or a legal finding.",
    }


@router.get("/settings/status")
def settings_status(db: Session = Depends(get_db)):
    settings = get_settings()
    return {
        "backend": "connected",
        "database": "connected" if db.execute(select(1)) else "unknown",
        "llm_provider": settings.llm_provider,
        "llm_configured": settings.llm_available,
        "llm_availability": "not_configured" if not settings.llm_available else "not_probed",
        "model": settings.gemini_model if settings.llm_available else None,
        "demo_mode": settings.demo_mode,
        "upload_limit_mb": settings.max_upload_mb,
        "security_note": "Prototype API authorization is not enabled. Do not expose publicly or submit regulated customer data.",
    }


@router.post("/settings/provider-check")
async def provider_check():
    """Explicit minimal connectivity probe; uses no case data and returns no secrets."""
    settings = get_settings()
    provider = GeminiProvider()
    if not provider.available:
        return {
            "provider": settings.llm_provider,
            "configured": False,
            "available": False,
            "status": "NOT_CONFIGURED",
            "model": None,
        }
    try:
        await provider.check_connectivity()
    except GeminiProviderError as exc:
        return {
            "provider": settings.llm_provider,
            "configured": True,
            "available": False,
            "status": exc.code,
            "model": settings.gemini_model,
        }
    return {
        "provider": settings.llm_provider,
        "configured": True,
        "available": True,
        "status": "AVAILABLE",
        "model": settings.gemini_model,
    }
