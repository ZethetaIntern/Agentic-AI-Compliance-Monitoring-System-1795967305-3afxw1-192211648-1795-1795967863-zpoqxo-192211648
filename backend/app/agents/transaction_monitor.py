import math
from datetime import datetime

from app.agents.base import Agent, AgentResult
from app.domain.scoring import evidence_confidence, risk_score
from app.models import Case, Evidence


class TransactionMonitor(Agent):
    agent_id = "TM"
    rule_version = "tm-patterns-1.0.0"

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
            # Provenance supplied with an evidence upload is an untrusted client claim.
            # No configured server-side source verifier exists, so suppression is disabled.
            confidence = evidence_confidence(tx)
            return AgentResult(
                self.agent_id,
                "REVIEW_REQUIRED",
                "Block-trade indicator requires review; source verification is unavailable.",
                "Client-supplied provenance and verification flags are not trusted. No independent server-side verifier is configured, so this evidence cannot suppress an alert.",
                51,
                confidence,
                [e.id for e in tx],
                ["CS18_VERIFICATION_INCOMPLETE", "INDEPENDENT_SOURCE_VERIFICATION_UNAVAILABLE"],
            )
        structured = []
        for item in tx:
            data = (item.provenance or {}).get("data", {})
            try:
                amount = float(data["amount"])
                timestamp = datetime.fromisoformat(str(data["timestamp"]))
                if math.isfinite(amount) and amount > 0 and timestamp.tzinfo is not None:
                    structured.append((item, amount, timestamp, str(data.get("account_id", ""))))
            except (KeyError, TypeError, ValueError):
                continue
        repeated_same_amount = any(
            account and sum(1 for _, value, _, other_account in structured if value == amount and other_account == account) >= 3
            for _, amount, _, account in structured
        )
        keyword_flag = any(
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
        flagged = keyword_flag or repeated_same_amount
        risk = risk_score(72 if flagged else 15, 70 if flagged else 20, 50, 45, 25)
        confidence = evidence_confidence(tx)
        return AgentResult(
            self.agent_id,
            "FINDING" if flagged else "NO_FINDING",
            "Transaction pattern requires review."
            if flagged
            else "No configured transaction indicator was found in the supplied records.",
            f"Deterministic rule set {self.rule_version} checked text indicators and validated structured transaction fields; not a determination of intent or wrongdoing.",
            risk if flagged else 0,
            confidence,
            [e.id for e in tx],
            (["SYNTHETIC_DEMO_DATA"] if any(e.demo for e in tx) else []) + [f"RULE_VERSION:{self.rule_version}"],
        )
