# Conflict Taxonomy and Resolution Rules

**Deliverable:** D3  
**Version:** 1.0  
**Date:** 2026-11-29

## Conflict classes

| Code | Class | Example | Default handling |
|---|---|---|---|
| C01 | Opposing agent findings | TM flags matched orders; CS finds communication context that contradicts the inferred pattern. | Preserve both; compare independent evidence; recompute only with traceable inputs; escalate if material. |
| C02 | Score/disposition divergence | Two relevant agents differ by >20 risk points or support opposite dispositions. | No simple averaging; record weights/spread and route by risk/uncertainty. |
| C03 | Evidence identity mismatch | Same account/instrument/time attributed to different subjects. | Quarantine affected evidence; seek source-system reconciliation. |
| C04 | Timestamp/ordering conflict | Source clock and ingestion timeline disagree or late events change sequence. | Use source timestamp plus clock-quality metadata; do not silently reorder; recompute and preserve prior version. |
| C05 | Provenance/integrity conflict | Hash mismatch, unsigned source, unverifiable record. | Integrity incident; evidence cannot support suppression; security review. |
| C06 | Missing/stale coverage | Required feed, channel, or period unavailable. | Mark `UNAVAILABLE`/`STALE`; do not treat absence as exculpatory evidence. |
| C07 | Regulatory source/version conflict | RU finds differing text, effective dates, consolidated versions, or source status. | Preserve both official captures; determine authoritative/version status with Regulatory Affairs. |
| C08 | Cross-jurisdiction obligation conflict | EU reporting and Singapore outbound personal-data constraints overlap. | RU builds source packet; counsel validates facts, scope, and lawful mechanism; records resolution. |
| C09 | Policy/rule version conflict | Agents process same case using different rule versions. | Coordinator pins case to version set; re-run affected step, preserve both outputs and change event. |
| C10 | Human/agent disagreement | Reviewer overrides or rejects agent assessment. | Human decision takes workflow effect within authority; preserve agent output, reason, reviewer, and feedback label. |
| C11 | Duplicate/correlation conflict | Replayed message or evidence linked to two cases. | Idempotency/dedupe; case-merge requires authorized human approval and audit. |
| C12 | Legitimate-activity versus anomaly | CS-18 pattern appears unusual but is documented institutional rebalancing. | Apply the narrow deterministic verification guard in MDEC; suppress only if every condition passes. |

## Resolution order

1. Verify identity, authorization, message version, and evidence integrity. Invalid inputs are quarantined rather than “resolved.”
2. Determine whether the disagreement concerns facts, timestamps, scoring, policy version, jurisdiction interpretation, or human authority; assign a conflict code.
3. Separate unique evidence from duplicated references and identify missing/stale inputs.
4. Recompute the deterministic score only after source facts are reconciled or the missing-data rule is applied.
5. Apply the domain-owner and corroborator weights from the capability matrix. Keep opposing stances visible; do not average a contradiction into apparent agreement.
6. Apply tie-breaks in order: verified source integrity; source authority/version status (for regulatory claims); direct source evidence over derived summaries; current valid-time evidence over stale evidence; domain owner over non-owner only for capability scope, never as a substitute for evidence.
7. If tie remains, label `UNRESOLVED`, preserve both views, maintain the higher priority, and escalate per D4. Legal conflicts require authorized Legal/Regulatory Affairs decision.
8. Record resolution, evidence, rationale, actor, and prior state in the tamper-evident audit trail.

## Explicit scenario treatment

- **CS-18:** C12 is closed as `SUPPRESSED_VERIFIED` only if authenticated pre-arrangement, matched block details, documented disclosed rebalance purpose, full required-check coverage, integrity pass, no contradiction, and C>=80. Otherwise route for human review. A false-positive suppression cannot be inferred from trade size alone.
- **CS-19:** C08 is a legal/jurisdiction conflict, not a machine tie-break. RU compares official sources; counsel validates entity, data, transaction, and transfer mechanism facts. A source-supported reviewer decision is required for scenario completion. No generic “stricter law wins” rule is allowed.
- **CS-20:** Cross-domain findings retain their source ownership. TM/CS/RU disagreement is explicit; RG summarizes but cannot resolve. Unresolved high-impact discrepancies escalate to D4.

## Conflict record fields

`conflictId`, `caseId`, code, openedAt, detection rule/version, parties, both message IDs, evidence IDs/hashes, position A/B, score delta, missing data, jurisdiction, priority before/after, tie-break sequence applied, human route, decision and rationale, reviewer authorization, resolvedAt, supersedes ID, audit event IDs. A conflict is closed only with a recorded disposition; “not reproducible” still requires evidence and reason.
