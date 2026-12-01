from app.agents.base import Agent, AgentResult
from app.domain.scoring import evidence_confidence, risk_score
from app.models import Case, Evidence


class TransactionMonitor(Agent):
    agent_id = "TM"

    async def run(self, case: Case, evidence: list[Evidence]) -> AgentResult:
        tx = [e for e in evidence if e.kind == "TRANSACTION"]
        if not tx:
            return AgentResult(
                self.agent_id,
                "UNAVAILABLE",
                "No transaction evidence was supplied.",
                "Missing evidence is not a negative finding.",
                0,
                0,
                [],
                ["MISSING_TRANSACTION_EVIDENCE"],
            )
        text = " ".join(e.summary.lower() for e in tx)
        if "block" in text and any(marker in text for marker in ("trade", "execution", "million")):
            required = (
                "pre_arrangement_verified",
                "trade_identity_match",
                "supporting_documentation_verified",
                "integrity_verified",
                "no_contradiction",
                "coverage_complete",
                "source_authenticated",
            )
            verified = all(
                any((e.provenance or {}).get(key) is True for e in tx) for key in required
            )
            confidence = evidence_confidence(tx)
            if verified and confidence >= 80:
                return AgentResult(
                    self.agent_id,
                    "NO_FINDING",
                    "SUPPRESSED_VERIFIED: documented legitimate block-trade evidence passed every required check.",
                    "Narrow CS-18 suppression rule passed; disposition remains auditable. This does not generalize to other block trades.",
                    0,
                    100,
                    [e.id for e in tx],
                    ["SUPPRESSED_VERIFIED"],
                )
            return AgentResult(
                self.agent_id,
                "REVIEW_REQUIRED",
                "Block-trade indicator requires review because legitimacy evidence or confidence is insufficient.",
                "No automatic suppression: every verification check must pass and evidence confidence must be at least 80.",
                51,
                confidence,
                [e.id for e in tx],
                ["CS18_VERIFICATION_INCOMPLETE"],
            )
        flagged = any(
            w in text
            for w in (
                "unusual",
                "rapid",
                "structur",
                "concentration",
                "matched",
                "deposit",
                "spoof",
                "front-run",
            )
        )
        risk = risk_score(72 if flagged else 15, 70 if flagged else 20, 50, 45, 25)
        confidence = evidence_confidence(tx)
        return AgentResult(
            self.agent_id,
            "FINDING" if flagged else "NO_FINDING",
            "Transaction pattern requires review."
            if flagged
            else "No configured transaction indicator was found in the supplied records.",
            "Rule-based indicator scan over submitted evidence; not a determination of intent or wrongdoing.",
            risk if flagged else 0,
            confidence,
            [e.id for e in tx],
            ["SYNTHETIC_DEMO_DATA"] if any(e.demo for e in tx) else [],
        )
