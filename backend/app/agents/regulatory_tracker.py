from app.agents.base import Agent, AgentResult
from app.models import Case, Evidence


class RegulatoryTracker(Agent):
    agent_id = "RU"

    async def run(self, case: Case, evidence: list[Evidence]) -> AgentResult:
        refs = [e for e in evidence if e.kind == "REGULATORY"]
        if not refs:
            return AgentResult(
                self.agent_id,
                "UNAVAILABLE",
                "No configured regulatory source record is linked to this case.",
                "Source coverage is unavailable; no regulation or effective date was inferred.",
                0,
                0,
                [],
                ["REGULATORY_SOURCE_UNAVAILABLE"],
            )
        return AgentResult(
            self.agent_id,
            "REVIEW_REQUIRED",
            "Regulatory source material is available for reviewer validation.",
            "Candidate source reference only. RU does not determine applicability or legal obligations.",
            45,
            80,
            [e.id for e in refs],
            ["LEGAL_VALIDATION_REQUIRED"],
        )
