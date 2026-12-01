from datetime import datetime
from typing import Literal

from pydantic import BaseModel, Field


class CaseCreate(BaseModel):
    title: str = Field(min_length=3, max_length=240)
    description: str = Field(default="", max_length=10000)
    demo: bool = False


class ReviewCreate(BaseModel):
    reviewer: str = Field(min_length=2, max_length=160)
    decision: str = Field(pattern="^(ACKNOWLEDGED|CLOSED|NEEDS_MORE_EVIDENCE|ESCALATED)$")
    notes: str = Field(default="", max_length=10000)


class EvidenceCreate(BaseModel):
    kind: Literal["TRANSACTION", "COMMUNICATION", "REGULATORY", "OTHER"]
    source: str = Field(default="user submission", max_length=240)
    summary: str = Field(min_length=1, max_length=10000)
    provenance: dict = Field(default_factory=dict)


class SourceCreate(BaseModel):
    name: str = Field(min_length=2, max_length=200)
    url: str = Field(min_length=8, max_length=2048)


class FindingOut(BaseModel):
    id: str
    agent_id: str
    status: str
    summary: str
    explanation: str
    risk_score: int
    confidence: int
    evidence_ids: list[str]
    uncertainty: list[str]
    model: str | None
    token_usage: dict
    duration_ms: int
    created_at: datetime
    model_config = {"from_attributes": True}


class CaseOut(BaseModel):
    id: str
    title: str
    description: str
    status: str
    priority: str
    risk_score: int
    confidence: int
    assigned_reviewer: str | None
    demo: bool
    correlation_id: str
    created_at: datetime
    updated_at: datetime
    findings: list[FindingOut] = []
    model_config = {"from_attributes": True}
