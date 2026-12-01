import hashlib
import json
from datetime import UTC, datetime
from uuid import uuid4

from fastapi.encoders import jsonable_encoder
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models import AuditEvent, Case


def _timestamp(value: datetime) -> str:
    if value.tzinfo is None:
        value = value.replace(tzinfo=UTC)
    return value.astimezone(UTC).isoformat(timespec="microseconds").replace("+00:00", "Z")


def _hash_event(
    *,
    event_id: str,
    case_id: str,
    event_type: str,
    actor: str,
    correlation_id: str,
    sequence: int,
    details: dict,
    previous_hash: str | None,
    created_at: datetime,
) -> str:
    body = {
        "event_id": event_id,
        "case_id": case_id,
        "event_type": event_type,
        "actor": actor,
        "correlation_id": correlation_id,
        "sequence": sequence,
        "details": details,
        "previous_hash": previous_hash,
        "created_at": _timestamp(created_at),
    }
    return hashlib.sha256(
        json.dumps(body, sort_keys=True, separators=(",", ":"), default=str).encode()
    ).hexdigest()


def append_event(
    db: Session, case: Case, event_type: str, details: dict, actor: str = "system"
) -> AuditEvent:
    db.execute(select(Case.id).where(Case.id == case.id).with_for_update())
    details = jsonable_encoder(details)
    previous = db.scalar(
        select(AuditEvent)
        .where(AuditEvent.case_id == case.id)
        .order_by(AuditEvent.sequence.desc())
        .limit(1)
    )
    previous_hash = previous.event_hash if previous else None
    sequence = previous.sequence + 1 if previous else 1
    occurred_at = datetime.now(UTC)
    event_id = str(uuid4())
    digest = _hash_event(
        event_id=event_id,
        case_id=case.id,
        event_type=event_type,
        actor=actor,
        correlation_id=case.correlation_id,
        sequence=sequence,
        details=details,
        previous_hash=previous_hash,
        created_at=occurred_at,
    )
    event = AuditEvent(
        id=event_id,
        case_id=case.id,
        event_type=event_type,
        actor=actor,
        correlation_id=case.correlation_id,
        sequence=sequence,
        details=details,
        previous_hash=previous_hash,
        event_hash=digest,
        created_at=occurred_at,
    )
    db.add(event)
    db.flush()
    return event


def verify_events(events: list[AuditEvent]) -> tuple[bool, int | None]:
    previous = None
    for expected, event in enumerate(events, start=1):
        if event.sequence != expected or event.previous_hash != previous:
            return False, event.sequence
        calculated = _hash_event(
            event_id=event.id,
            case_id=event.case_id,
            event_type=event.event_type,
            actor=event.actor,
            correlation_id=event.correlation_id,
            sequence=event.sequence,
            details=event.details,
            previous_hash=event.previous_hash,
            created_at=event.created_at,
        )
        if calculated != event.event_hash:
            return False, event.sequence
        previous = event.event_hash
    return True, None
