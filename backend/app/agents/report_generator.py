from app.agents.base import Agent, AgentResult
from app.models import Case, Evidence


class ReportGenerator(Agent):
    agent_id = "RG"

    async def run(self, case: Case, evidence: list[Evidence]) -> AgentResult:
        return AgentResult(
            self.agent_id,
            "READY",
            "Report can be generated from the persisted case snapshot.",
            "RG preserves agent attribution and does not alter severity or approve external distribution.",
            0,
            100,
            [e.id for e in evidence],
            [],
        )
