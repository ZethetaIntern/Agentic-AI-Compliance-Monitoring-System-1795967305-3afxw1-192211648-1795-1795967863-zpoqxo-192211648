# Agent Capability Matrix, Boundaries, Gaps and SLAs

**Deliverable:** D5 — Agent capability and boundary definitions  
**Version:** 1.0  
**Date:** 2026-11-29

## Capability ownership

| Capability | TM | CS | RU | RG | Accountable owner / control |
|---|---|---|---|---|---|
| Trade/payment anomaly detection | Primary | Consult | Consult for rule context | Report | TM owns detection; humans own action. |
| Communication conduct/content indicators | Consult | Primary | Consult for source context | Report | CS owns scan; archive owner authorizes access. |
| Regulatory source monitoring | Consult | Consult | Primary | Report | RU tracks candidates; Legal/Reg Affairs validates. |
| Deterministic confidence feature calculation | Primary for transaction evidence | Primary for communication evidence | Primary for source provenance | Presents | D3 owns common formula and coordinator calculation. |
| Consensus and conflict adjudication | Contribute | Contribute | Contribute | Summarize | Coordinator applies D3; human resolves defined cases. |
| Case state and routing | None | None | None | None | Coordinator/platform owns orchestration. |
| Human escalation and overrides | No authority | No authority | No authority | Packages only | Authorized human roles under D4. |
| Report composition | Evidence provider | Evidence provider | Source provider | Primary | RG drafts; authorized reviewer approves release. |
| Regulatory filing/transaction hold/release | No | No | No | No | Separate authorized human and operational workflow. |
| Audit logging and integrity | Emit events | Emit events | Emit events | Emit events | Platform ledger service; security verifies. |

## Six pairwise boundary contracts

| Pair | Contract |
|---|---|
| TM ↔ CS | Coordinator correlates findings by case/time/instrument. TM provides transaction features and evidence refs; CS provides communication references and context. Neither may assert the other's domain facts. Disagreement is a D3 conflict; raw content is not sent to TM unless case-authorized. |
| TM ↔ RU | RU provides sourced candidate rule/update version and validation status; TM returns affected transaction/control context. RU cannot tune TM thresholds directly; only approved policy deployment can change detector configuration. |
| TM ↔ RG | TM sends immutable finding/version, score factors, data coverage, and references. RG renders the finding faithfully and may not change its score or suppress it. Corrections arrive as linked TM updates. |
| CS ↔ RU | CS provides communication evidence and requested jurisdiction/policy context; RU returns source-cited candidate requirements and status. RU does not classify communications; CS does not interpret regulation. Legal reviewer resolves applicability. |
| CS ↔ RG | CS provides only authorized, minimized communication evidence and redaction metadata. RG honors audience permissions and citations; it cannot retrieve the underlying message outside the evidence service. |
| RU ↔ RG | RU supplies source capture, exact locator, candidate impact, effective date as stated, and validation state. RG labels candidate/unvalidated interpretations and cannot present them as binding advice. |

All pair exchanges are routed through the coordinator and use the common versioned schema. No direct agent-to-agent network path is required.

## Gap analysis and mitigation

| Capability gap | Why four agents do not own it | Mitigation / accountable owner |
|---|---|---|
| Identity resolution and entity ownership graph | Requires authoritative client/KYC/reference data and licensed sources; not an agent conclusion. | Source-system owner provides verified identifiers; human reviewer handles ambiguous matches. |
| Legal interpretation and privilege | Requires qualified counsel and jurisdiction-specific facts. | Legal/Reg Affairs review lane; RU provides source packet only. |
| Trade execution, payment hold/release, SAR/STR filing | Consequential regulated operation with separate approvals and control systems. | Human-authorized workflow integration, dual control, explicit action audit. |
| Data-quality/clock integrity | Sources and clock services are external dependencies. | Gateway validation, data-quality indicators, NTP/clock monitoring, stale-data escalation. |
| Model governance and bias validation | Not solved by runtime agents. | Independent Model Risk/Compliance validation; stratified benchmark and change approvals before use. |
| Regulatory completeness across 23 regulators | Source catalog may be incomplete or delayed. | Named Regulatory Affairs owner, source inventory, stale-feed dashboard and periodic coverage attestation. |
| Consumer remediation and customer communication | Outside agent mandate. | Existing approved business process; human decision recorded in case. |
| Business continuity and incident response | Platform-wide responsibility. | SRE/Security incident procedures and recovery exercises under D1/D7. |

These are explicit coverage gaps, not “zero gaps.” Any later addition of an agent requires its own permissions, boundaries, threat review, schema, and human accountability; Stage 2 does not add agents.

## Agent performance SLA summary

Targets are proposed, aggregate design targets—not test results. Percentiles are measured from source event time when available and also from regional ingestion time.

| Agent | Workload target | Latency target | Availability target | Quality measurement |
|---|---|---|---|---|
| TM | 278 transaction events/s at 10× average; sustain 1.25× peak for 15 minutes as capacity goal | Finding p95 <=60s; p99 <=180s | >=99.9% monthly | Per-detector precision/recall, calibration, coverage and drift measured on approved labels before production; no values claimed. |
| CS | 99 communications/s at 10× average; sustain 1.25× peak for 15 minutes as capacity goal | Finding p95 <=5m; p99 <=15m | >=99.9% monthly | Stratified precision/recall and false-negative review; no values claimed. |
| RU | Configured source feed receipt -> candidate index <=15m; source outage detected within two polls, max 60m for critical source | Candidate impact packet within 4h of indexed update target | >=99.9% processing, source uptime excluded | Source coverage/freshness and human validation completeness; no values claimed. |
| RG | Dedicated queue; P1/P2 draft <=60s; other draft <=5m after complete snapshot | As stated | >=99.9% monthly | Evidence reference completeness and reviewer correction rate measured; no values claimed. |

## Traceability

Scenario agent mappings are in [the Stage 1 RTM](../requirements/requirements-traceability-matrix.md). Runtime permissions are specified in each agent document and [security architecture](../architecture/security-architecture.md). The message contract is in [D2](../protocols/communication-protocol.md).
