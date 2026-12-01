from dataclasses import dataclass

from app.models import Case, Evidence


@dataclass
class AgentResult:
    agent_id: str
    status: str
    summary: str
    explanation: str
    risk_score: int
    confidence: int
    evidence_ids: list[str]
    uncertainty: list[str]
    model: str | None = None
    token_usage: dict | None = None


class Agent:
    agent_id = "BASE"

    async def run(self, case: Case, evidence: list[Evidence]) -> AgentResult:
        raise NotImplementedError
