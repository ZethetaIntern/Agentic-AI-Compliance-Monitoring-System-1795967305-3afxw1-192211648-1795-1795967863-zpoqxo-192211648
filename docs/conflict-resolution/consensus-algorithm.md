# Confidence and Consensus Algorithm

**Deliverable:** D3  
**Algorithm:** Meridian Deterministic Evidence Consensus (MDEC)  
**Version:** 1.0  
**Date:** 2026-11-29

## 1. Design scope

MDEC ranks evidence-supported case signals; it does not calculate the probability that a person committed a legal violation. Identical normalized inputs and versioned configuration must yield identical scores, conflict labels, priority, and disposition. The algorithm is rule-based and weighted, not Bayesian or Dempster-Shafer: base rates and calibrated likelihood functions are not provided by the assignment, so probabilistic claims would be unsupported.

All numeric weights and bands in this document are proposed design parameters. They require Compliance, Model Risk, and Legal validation before operational use. The version used is attached to each decision.

## 2. Evidence normalization

For each evidence item, create five normalized factors in [0,1]:

- **P — Provenance:** 1.00 authenticated source record/official publication with stable locator; 0.75 trusted internal system with source identity; 0.50 user-entered or indirect reference; 0.00 unknown source.
- **I — Integrity:** 1.00 verified source signature/hash; 0.75 authenticated connector and checksum; 0.50 integrity metadata incomplete; 0.00 mismatch/tamper suspected (item is quarantined and cannot support alert suppression).
- **F — Freshness:** relative to the detector's declared valid-time window: 1.00 within target; 0.75 one window late; 0.50 materially delayed but still relevant; 0.25 stale and retained for context only; 0.00 outside relevant period. Every detector defines its target window before processing.
- **X — Independent corroboration:** 1.00 corroborated by at least two independent source systems; 0.50 one source; 0.00 duplicate-only or no independent confirmation. Duplicate copies of the same source do not count as corroboration.
- **K — Coverage/completeness:** fraction of required evidence fields present, computed as present required fields / total required fields. Requirements are detector-versioned; missing data stays missing.

Evidence confidence is `C_e = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K))`. For evidence sets, deduplicate by source identity and source event ID, compute the arithmetic mean of unique `C_e` values, then subtract 10 points for each unresolved material conflict, capped at 30 points. Clamp to [0,100].

`round_half_up` means nearest integer, with exact .5 rounded upward. A zero integrity factor, unknown provenance, or missing required data does not get silently imputed.

## 3. Risk score

Risk is a triage score, not a legal probability. A detector supplies integer factors 0–100 using a published scenario/domain rubric:

| Factor | Meaning |
|---|---|
| S | Potential business/customer/system impact if the observed pattern is substantiated. |
| A | Strength of the observed pattern against configured detection criteria. |
| E | Exposure scale using observable amount, customers, instruments, or reach, normalized by approved bands. |
| D | Duration/frequency/persistence of the observed pattern. |
| G | Control deviation, override, or policy-control gap evidenced in the case. |

`R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G)`. Any unavailable factor is marked unavailable; the case score is not emitted as final until the owning detector's documented missing-factor rule applies. Default missing rule: assign the missing factor 0 only for the numeric provisional score, set `LOW_COVERAGE`, and prohibit a “no alert” outcome based solely on that score. Human review is mandatory when an unavailable factor could change tier.

Risk bands: 0–24 informational; 25–49 low; 50–69 moderate; 70–84 high; 85–100 critical. Confidence bands: 0–39 low; 40–59 guarded; 60–79 supported; 80–100 strong. These bands classify workflow priority and evidence support only.

## 4. Agent consensus

1. Normalize each agent output to the same case, time window, detector family, risk factors, evidence IDs, and `supports / contradicts / abstains` stance.
2. Deduplicate evidence across agents. A second agent referencing the same source is not independent corroboration.
3. Assign contribution weight from the capability matrix: domain owner = 2; contracted corroborator = 1; agent with no capability = excluded. The coordinator records each weight and contract reference.
4. If all non-abstaining agents support the same disposition and maximum risk-score spread is <=20 points, compute `R_case = round_half_up(Σ(w_i R_i)/Σw_i)`. Compute case confidence from unique evidence under §2; agent scores are not averaged as if independent facts.
5. If exactly one domain owner reports a finding and no other agent was required by the routing contract, the owner finding is valid but marked `SINGLE_DOMAIN`; it is not mislabeled consensus.
6. A `contradicts` stance, opposite disposition, risk spread >20, or unresolved source/evidence conflict creates a conflict case. Do not average away the disagreement. Apply [conflict taxonomy](conflict-taxonomy.md), then human escalation as specified in D4.
7. If an agent times out, treat it as `UNAVAILABLE`, not a zero score or agreement. Route by remaining evidence and expose the missing coverage.

## 5. Priority mapping

Priority is computed after risk/conflict and hard triggers:

- **P1 Critical:** R>=85; or a configured urgent hard trigger supported by evidence (e.g., verified blocked property in a transaction under applicable sanctions authority, immediate safety/ongoing-harm condition). An uncertain potential P1 match is routed as P1 for human validation; it is not called a confirmed match.
- **P2 High:** R 70–84; or R>=50 with low confidence, unresolved material conflict, or time-sensitive external deadline.
- **P3 Medium:** R 50–69 with no P1/P2 trigger.
- **P4 Low:** R 25–49 with adequate data coverage and no urgent trigger.
- **P5 Informational:** R 0–24 or source/update context with no case-level alert; retain if policy requires.

If confidence <40 and impact factor S>=70, raise to at least P2 and require T2/T3 review; low confidence cannot downgrade high impact. Any integrity mismatch prevents automatic suppression and invokes D4. Priorities and service deadlines are in D2.

## 6. Deterministic suppression guard (CS-18)

TM may return `NO_FINDING` only when all are true: (a) pre-arrangement evidence is authenticated and timestamped before execution; (b) block trade identity, size, security, and counterparty match the source record; (c) contemporaneous desk documentation supports the disclosed rebalance purpose; (d) evidence hashes/integrity pass; (e) no contradictory evidence is present; (f) coverage of required checks K=1.00; and (g) confidence C>=80. Failure of any check yields `REVIEW_REQUIRED` (not automatic alert suppression). A verified legitimate case resolves as `SUPPRESSED_VERIFIED`, no alert and no human risk escalation, while still recording the audit disposition. This explicit exception is narrow to the scenario; it does not mean all block trades are safe.

## 7. Regulatory conflict handling (CS-19)

Regulatory statements are represented as sourced claims with jurisdiction, entity/activity scope, effective date if stated, source URL/locator, captured hash, and reviewer status. The algorithm cannot choose a law by a generic precedence rule. For CS-19, RU identifies each jurisdictional claim; conflict class is `CROSS_JURISDICTION_OBLIGATION`. Counsel verifies scope and available transfer/reporting mechanisms against authoritative sources, then records an authorized operational resolution with rationale. If facts or legal basis are missing, the scenario is incomplete until resolved; it may not invent a legal priority.

## 8. Reproducible decision record

Persist case snapshot hash; ordered evidence IDs and source hashes; P/I/F/X/K values; S/A/E/D/G values; formula/version; agent IDs/weights/stance; duplicates removed; conflict codes; risk/confidence/priority; threshold table version; missing/stale flags; human decision/role/reason; timestamp and timezone; preceding decision ID; resulting disposition. Re-running the same snapshot and versions must reproduce all machine-calculated values.

## 9. Worked calculation

Suppose (illustrative only) an agent records P=.90, I=1.00, F=.80, X=.50, K=1.00. `C_e = round_half_up(100×(.225+.25+.16+.10+.10)) = 84`. If scenario factors are S=80, A=75, E=60, D=50, G=70, then `R=round_half_up(24+18.75+12+7.5+7)=69`. The result is moderate risk with strong evidence support; it is not a legal conclusion. The numerical example is a specification illustration, not observed data.
