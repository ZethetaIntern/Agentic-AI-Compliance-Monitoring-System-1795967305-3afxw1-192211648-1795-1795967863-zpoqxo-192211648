# Requirements Traceability Matrix (RTM)

**Project:** Agentic AI Multi-Agent Compliance Monitoring System  
**Deliverable:** Stage 1 requirements baseline  
**Status:** Requirements traceability maintained; D1-D7 design documents and CS-01-CS-20 scenario traces are present. External applicability and empirical validation remain open.  
**Scope:** Implementation-ready architecture and system-design specification; software implementation is not required.

## 1. Purpose and traceability method

This matrix links the 20 assignment scenarios to primary agents, expected design outcomes, D1-D7 deliverables, and review evidence. Requirement definitions and individual validation criteria are maintained in:

- [Functional requirements](functional-requirements.md) (FR-01–FR-24).
- [Non-functional requirements](non-functional-requirements.md) (NFR-01–NFR-22).

Each scenario design must trace:

**Detection → structured agent communication → confidence assessment → conflict disposition (when applicable) → escalation decision → report → audit entries.**

For an inapplicable conflict or escalation stage, the scenario must state why and record the disposition. This matrix describes design evidence to be supplied; it does not claim implemented or tested behavior.

## 2. Agent abbreviations

| Abbreviation | Agent |
|---|---|
| TM | Transaction Monitor |
| CS | Communication Scanner |
| RU | Regulatory Update Tracker (Regulatory Tracker) |
| RG | Report Generator |

RG produces or consolidates reports across scenarios. The primary-agent column identifies the scenario's core investigative agents; supporting coordination and report-generation steps still follow the agent contracts.

## 3. Scenario traceability matrix

| ID | Scenario | Requirement / scenario objective | Primary agents | Expected design outcome | Deliverables | Validation evidence required in scenario |
|---|---|---|---|---|---|
| REQ-01 | CS-01 | Detect potential trading ahead of a material corporate announcement by correlating trading and relevant communications. | TM + CS | Critical-priority case for review; alert is not a legal finding. | D1, D2, D3, D4, D5, D6, D7 | Detection signals and timeline; TM/CS messages; confidence inputs/result; conflict disposition; tier/trigger or justified no-escalation; RG report; ordered audit events and evidence references. |
| REQ-02 | CS-02 | Detect potential spoofing from repeated rapid order placement and cancellation patterns. | TM | High-risk finding for review. | D1, D2, D3, D4, D5, D6, D7 | Order timestamps, cancellation pattern and related executions; structured finding; confidence rationale; conflict/escalation disposition; report and audit. |
| REQ-03 | CS-03 | Identify potentially unsuitable recommendations by comparing product risk, client profile, and investment policy. | CS + TM | High-risk finding for review. | D1, D2, D3, D4, D5, D6, D7 | Communication and product/client-policy evidence references; cross-agent messages; confidence/uncertainty; review disposition; report and audit. |
| REQ-04 | CS-04 | Detect potential cash-deposit structuring across branches and repeated transactions. | TM | Critical-priority case for review. | D1, D2, D3, D4, D5, D6, D7 | Deposit event aggregation, frequency, branch and amount provenance; confidence; escalation; report and audit. |
| REQ-05 | CS-05 | Detect possible confidential information leakage across restricted business departments. | CS | Critical-priority case for review. | D1, D2, D3, D4, D5, D6, D7 | Communication evidence and access/context references; confidence; conflict/escalation result; report and audit. |
| REQ-06 | CS-06 | Detect possible wash trading through coordinated matching transactions across accounts. | TM | High-risk finding for review. | D1, D2, D3, D4, D5, D6, D7 | Matching trade quantities, prices, timing, and documented relationship basis; confidence; disposition; report and audit. |
| REQ-07 | CS-07 | Identify regulatory updates and assess potential impact on processes and controls. | RU | Potential-impact case with source validation and accountable review. | D1, D2, D3, D4, D5, D6, D7 | Update source/reference and available date; affected process/control mapping; RU message; uncertainty; human review/escalation; report and audit. |
| REQ-08 | CS-08 | Identify potentially misleading client-facing performance and risk claims. | CS | Critical-priority case for review. | D1, D2, D3, D4, D5, D6, D7 | Communication and product-risk evidence references; comparison basis; confidence and uncertainty; escalation/review; report and audit. |
| REQ-09 | CS-09 | Assess potential indirect sanctions exposure through payment intermediaries and sanctions information updates. | TM + RU | Critical-priority case for authorized review; operational hold behavior requires later design validation. | D1, D2, D3, D4, D5, D6, D7 | Payment route and relationship evidence; RU update provenance/validation status; coordinated messages; urgency/escalation rationale; report and audit. |
| REQ-10 | CS-10 | Detect potential front-running by correlating employee personal trades and subsequent client orders. | TM | Critical-priority case for review. | D1, D2, D3, D4, D5, D6, D7 | Employee/client trade timestamps, securities, source references and correlation rationale; confidence; escalation; report and audit. |
| REQ-11 | CS-11 | Assess potentially non-compliant cross-border personal-data transfer and applicable jurisdiction considerations. | CS + RU | High-risk review case; no legal conclusion without authoritative validation. | D1, D2, D3, D4, D5, D6, D7 | Data type, affected-person category, destination and safeguards as scenario inputs; source-validation status; CS/RU messages; review/escalation; report and audit. |
| REQ-12 | CS-12 | Monitor portfolio concentration against a defined limit and identify persistence. | TM | Medium-priority finding for review. | D1, D2, D3, D4, D5, D6, D7 | Limit source/configuration, exposure calculation and duration; confidence; case status/corrective-action reference; report and audit. |
| REQ-13 | CS-13 | Detect business communications through unapproved or unrecorded channels. | CS | High-risk finding for review. | D1, D2, D3, D4, D5, D6, D7 | Communication evidence, employee identity/business-purpose references and recording gap; confidence; escalation; report and audit. |
| REQ-14 | CS-14 | Detect potential late trading by comparing order timestamps with applicable pricing cut-off and assigned NAV. | TM | Critical-priority case for review. | D1, D2, D3, D4, D5, D6, D7 | Timestamp, cut-off source/configuration and assigned NAV provenance; confidence; escalation; report and audit. |
| REQ-15 | CS-15 | Identify potential best-execution concerns from routing patterns and available alternatives. | TM | High-risk finding for review. | D1, D2, D3, D4, D5, D6, D7 | Routing distribution, venue/execution comparison inputs and availability; confidence/uncertainty; review; report and audit. |
| REQ-16 | CS-16 | Assess potential research-independence conflicts from analyst activity and investment-banking communications. | CS + TM | Critical-priority case for review. | D1, D2, D3, D4, D5, D6, D7 | Rating-change, communication and related-activity timeline; cross-agent messages; conflict disposition; escalation; report and audit. |
| REQ-17 | CS-17 | Assess potential elder financial exploitation using unusual trading, account changes, and communication patterns. | TM + CS | Critical-priority human-review case. | D1, D2, D3, D4, D5, D6, D7 | Trading/account/communication evidence; confidence and uncertainty; authorized human tier and decision support; report and audit. |
| REQ-18 | CS-18 | Distinguish legitimate documented institutional block trades from suspicious activity and suppress unsupported alerts. | TM | Suppress alert after successful legitimacy verification. | D1, D2, D3, D4, D5, D6, D7 | Pre-arrangement, supporting documentation, and disclosed rebalancing-purpose references; deterministic confidence/verification result; explicit no-alert/no-escalation; disposition/report record and audit events. Any contrary evidence must prevent unsupported suppression and follow defined review rules. |
| REQ-19 | CS-19 | Resolve a conflicting regulatory-obligation case spanning jurisdictions through the documented process and authorized review. | RU | Record an authorized, source-supported resolution decision; do not invent a legal resolution. | D1, D2, D3, D4, D5, D6, D7 | Both asserted obligations and jurisdiction/source provenance; conflict taxonomy; deterministic tie-break or escalation; authorized reviewer decision and rationale; resolved case disposition, report, and audit. A scenario that ends with the conflict merely pending review does not meet this acceptance criterion. |
| REQ-20 | CS-20 | Correlate trade-finance, transaction, communication, and regulatory signals for complex coordinated risk assessment. | TM + CS + RU + RG | Critical-priority coordinated case and consolidated report. | D1, D2, D3, D4, D5, D6, D7 | Explicit message/evidence contributions from TM, CS, RU, and RG; confidence/consensus and conflicts; escalation; consolidated report; full ordered audit sequence. |

## 4. System-wide traceability

| ID | System requirement | Requirement source | Deliverables | Validation evidence |
|---|---|---|---|---|
| SYS-01 | Complete signal-to-report flow, including a recorded disposition where no alert is produced. | FR-10, FR-15, FR-23 | D2, D4, D6, D7 | Walk each scenario from input signal through case state, report/disposition, and audit. |
| SYS-02 | Versioned structured agent messages with correlation identifiers, evidence, confidence, timestamp, and priority. | FR-04, FR-16; NFR-10, NFR-17 | D2, D5, D6 | JSON schema and scenario message examples use the same required fields and version behavior. |
| SYS-03 | Traceable evidence, deterministic confidence, consensus, and visible uncertainty. | FR-05, FR-06; NFR-07, NFR-08 | D3, D5, D6, D7 | Reproduce scenario scoring from documented inputs and follow each evidence reference to its provenance fields. |
| SYS-04 | Detect and resolve conflicts consistently, with authorized human review for unresolved/high-impact cases. | FR-07, FR-08; NFR-12 | D3, D4, D6, D7 | Apply taxonomy and tie-break rules to scenario conflict cases; verify reviewer route and recorded decision. |
| SYS-05 | Trigger human escalation using documented thresholds, roles, decision packages, and SLAs. | FR-09, FR-17; NFR-12, NFR-17 | D4, D6, D7 | For each escalation case verify trigger, tier, owner, package, due time, outcome, and audit record. |
| SYS-06 | Control false positives through evidence-backed verification and avoid unnecessary business disruption. | FR-13; NFR-08, NFR-12, NFR-21 | D3, D4, D6, D7 | CS-18 shows supported suppression, no alert/escalation, rationale, and audit record. |
| SYS-07 | Coordinate multi-agent cases while preserving source-agent attribution. | FR-11, FR-18, FR-20; NFR-02, NFR-21 | D1, D2, D5, D6, D7 | CS-20 shows TM, CS, RU, RG participation, case correlation, contributions, and consolidated decision. |
| SYS-08 | Generate complete reports with findings, evidence, confidence, case status, escalation, next steps, and decision history. | FR-10, FR-12; NFR-07, NFR-08 | D5, D6, D7 | Review scenario reports and verify each required field against source messages and audit entries. |
| SYS-09 | Support five priorities, bounded retries, dead-letter processing, schema evolution, and back-pressure. | FR-16; NFR-04, NFR-11, NFR-17, NFR-18 | D1, D2, D7 | Review priority SLA table and failure/overload flows for measurable, consistent behavior and no silent loss. |
| SYS-10 | Meet proposed workload and service targets as design objectives, not claimed test results. | NFR-01–NFR-04, NFR-16 | D1, D2, D5, D7 | Verify arithmetic, stated 10x planning assumption, latency/availability/RTO/RPO measurement boundaries, and lack of unsupported test claims. |
| SYS-11 | Protect sensitive data and support jurisdiction-aware privacy/security review. | NFR-05, NFR-06, NFR-13, NFR-20 | D1, D5, D6, D7 | Map security/privacy controls and data flows; verify jurisdiction/source-validation references and audit controls. |
| SYS-12 | Consider SEC, FCA, FINRA, OFAC, SEBI, RBI, and PMLA where relevant, based on validated authoritative sources. | FR-21, FR-22; NFR-14, NFR-20 | D1, D4, D5, D6, README.md | Each included regulatory statement has a supporting authoritative citation, provenance, and validation status; unresolved interpretations remain flagged. |
| SYS-13 | Provide eight-category logging, structured events, cryptographic tamper evidence, three dashboards, and retention controls. | FR-19; NFR-07, NFR-13, NFR-19, NFR-22 | D2-D4, D7 | Verify category count, schema fields, integrity design, exactly three dashboard panels, and defined lifecycle/retention controls. |
| SYS-14 | Ensure all 20 scenarios include the required lifecycle steps and special outcomes. | FR-23; NFR-21 | D3-D7 | Scenario checklist confirms all 20; separately inspect CS-18, CS-19, and CS-20 criteria in Section 3. |
| SYS-15 | Include a sourced Document Error Report and honest self-assessment; do not claim unsupported implementation, testing, legal facts, or Git history. | FR-24; project instructions | README.md, SELF-ASSESSMENT.md | Every reported document error has authoritative support; self-assessment states design status and actual verification scope. |

## 5. Deliverable coverage index

| Deliverable | Scope represented by this RTM | Design evidence to review |
|---|---|---|
| D1 — System topology, registry, data flow, security, failure modes | SYS-07, SYS-10–SYS-12; scenario inputs/ownership | Topology, trust boundaries, data flow, jurisdiction context, failure paths, capacity assumptions. |
| D2 — Communication protocol and complete message schema | SYS-01–SYS-03, SYS-07, SYS-09, SYS-13 | Schema completeness/version, routing, five priority SLAs, retries, DLQ, back-pressure, examples. |
| D3 — Confidence, consensus, conflict, tie-breaking, audit | SYS-03–SYS-06, SYS-14 | Deterministic rules, reproducible scores, conflict outcomes, evidence-linked decisions. |
| D4 — Human escalation and decision trees | SYS-04–SYS-06, SYS-12, SYS-14 | Four tiers, triggers/thresholds, authorization, packages, deadlines, overrides, decision paths. |
| D5 — Agent specifications, capability matrix, boundaries, gaps, performance SLAs | SYS-02, SYS-03, SYS-07, SYS-10–SYS-12 | All four agent specs, six pairwise contracts, capabilities, gaps, workload and service targets. |
| D6 — Twenty scenario trace-throughs and summary | SYS-01, SYS-03–SYS-08, SYS-10–SYS-12, SYS-14 | CS-01-CS-20 each have full lifecycle and required special-case evidence. |
| D7 — Logging, audit integrity, dashboards, retention | SYS-01, SYS-03–SYS-09, SYS-11, SYS-13–SYS-14 | Event lineage, tamper evidence, panels, retention controls, operational measures. |
| README Document Error Report | SYS-12, SYS-15 | Independently verified errors only, each supported by authoritative citations. |
| SELF-ASSESSMENT | SYS-15 | Honest status against acceptance criteria; no invented test or implementation evidence. |

## 6. Design constraints and source-validation rules

1. An alert is not proof of a legal violation.
2. Preserve evidence references and decision history for review.
3. Keep uncertainty and conflicting evidence visible.
4. Route consequential, uncertain, or unresolved cases to authorized human reviewers.
5. Do not escalate CS-18 after successful documented legitimacy verification; retain the suppression decision in the audit trail.
6. CS-19 must show an authorized reviewer’s resolution decision, supported by validated authoritative sources and recorded rationale. The design must not claim a legal conclusion unsupported by those sources; a case merely pending review does not meet CS-19 acceptance.
7. CS-20 must include all four agents and a consolidated RG report.
8. Regulatory statements in the design cite candidate authoritative sources where available. Entity-, product-, activity-, and jurisdiction-specific applicability and legal interpretation require qualified review; this matrix does not declare universal applicability.
9. The design context is 12 countries and 23 regulators, 2.4 million transactions/day, 850,000 communications/day, and a stated $47 million base budget with 10% increase. Proposed sizing assumptions must be labeled and validated.

## 7. Acceptance and completeness checks

- All scenario IDs CS-01 through CS-20 appear once in the scenario matrix and map to relevant agents and D1-D7.
- Each row specifies expected outcome and concrete review evidence across the required lifecycle.
- CS-18, CS-19, and CS-20 have explicit outcome criteria and dedicated checks.
- Every FR and NFR has a deliverable mapping and validation criterion in its source requirements document; this RTM provides cross-references for system-level coverage.
- All seven deliverables and the README/self-assessment requirements appear in the coverage index.
- Numerical service targets are proposed design objectives; no test or implementation result is inferred.
- Cited regulatory claims should be checked against current authoritative text and counsel should approve applicability; scenario design assumptions are explicitly distinguished from legal conclusions.

## 8. Open and unresolved requirements

- Validate the proposed 10x peak-load assumption, hardware/partition sizing, message fan-out, latency, availability, and recovery objectives through workload modeling and benchmark evidence (D1/D2/D5/D7).
- Obtain qualified review of jurisdiction-, entity-, product-, and activity-specific regulatory applicability, including the stated US and India considerations; update source snapshots when rules change (D1/D5/D6/README).
- Approve concrete retention durations, legal-hold authority, and deletion controls for each data class based on applicable law, contracts, and records policy (D7).
- Validate staffing, queue capacity, priority SLA feasibility, and budget allocation against operational assumptions (D1/D2/D4/D5).
- Runtime implementation and software testing are not deliverables of this design specification; no implementation or test results are represented.

**Document status:** Stage 1 requirements and traceability baseline are complete. D1-D7 design documents and the 20 scenario trace-throughs are present; legal applicability, empirical feasibility, and operational configuration remain subject to review.
