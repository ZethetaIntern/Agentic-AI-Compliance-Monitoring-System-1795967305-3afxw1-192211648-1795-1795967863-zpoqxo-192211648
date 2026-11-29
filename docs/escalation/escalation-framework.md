# Human-in-the-Loop Escalation Framework

**Deliverable:** D4  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Proposed operational thresholds; bank policy/legal review required

## 1. Principles and authority

Agents identify and explain potential risk. They do not make legal findings, file SAR/STRs, release/hold payments, contact clients, or approve their own overrides. An authorized human owns every consequential action. Keep uncertainty visible; preserve the original agent output; document a human override with reason, evidence, role, timestamp, and two-person approval where specified.

Risk score R, confidence C, and P1–P5 priority follow [MDEC](../conflict-resolution/consensus-algorithm.md) and [protocol D2](../protocols/communication-protocol.md). Thresholds are proposed workflow triggers, not regulatory thresholds.

## 2. Four tiers

| Tier | Role | Authority | Assignment/response target |
|---|---|---|---|
| T1 | Analyst | Validate source facts, request missing evidence, add disposition; cannot close P1/P2 or override an integrity control. | P3 <=30m assignment; P4 <=1 business day. |
| T2 | Senior Analyst | Adjudicate evidence conflict, approve P3/P4 disposition, recommend priority changes; cannot authorize legal interpretation or external filing. | P2/P3 <=15m assignment; P2 initial response <=30m. |
| T3 | Manager / Regulatory Affairs / Legal counsel as needed | Resolve material conflicts, authorize policy-permitted operational action, approve sensitive-case disposition; consult Legal for cross-jurisdiction conclusions. | P1 <=5m acknowledgement, <=15m initial direction; P2 <=30m. |
| T4 | Director / CCO | Enterprise-level risk acceptance, high-impact override, executive/board routing, approval of external reporting per bank delegation. | P1 <=5m acknowledgement and <=15m direction; P2 <=30m for escalation cases. |

Response means acknowledge and take ownership; it does not imply final legal determination. Proposed elapsed clocks: P1/P2 run 24x7; P3-P5 follow the case jurisdiction’s configured business calendar. Regional duty rosters and backup reviewers must be configured before operational use.

## 3. Trigger and threshold matrix

| Trigger | Minimum tier | Required action |
|---|---|---|
| R 25–49, C>=60, no material conflict, P4 | T1 | Validate evidence and disposition within target; keep case open until required fields complete. |
| R 50–69 or C<60 with R>=25 | T2 | Second-person review of score inputs, data coverage, and counter-evidence. |
| R 70–84, P2, conflicting evidence, repeated control override, or material missing data | T3 | Manager review; build decision-support package; assign Legal/Privacy/Regulatory Affairs if scope requires. |
| R>=85, P1, verified urgent operational trigger, material customer/market impact, or unresolved cross-jurisdiction conflict | T4, with T3 execution | Immediate executive/CCO oversight and appropriate specialist review. Agent cannot conclude legal violation. |
| C<40 and S>=70 | At least T3 | Treat as high-impact uncertainty; do not suppress or downgrade; collect evidence and log coverage gaps. |
| Source integrity mismatch or unauthorized access | Security incident path plus T3/T4 by impact | Preserve evidence, isolate source/credential, notify security; case risk cannot override incident response. |
| Regulatory source conflict/effective-date ambiguity | T3 Legal/Reg Affairs | Validate official text/version and applicability; record reasoned resolution. |
| External action proposed (filing, regulator notice, funds hold/release, customer restriction) | Human authorized role per bank delegation; T3/T4 | Require source-validated decision, action-specific policy, dual control when configured, and action confirmation. |
| CS-18 verified legitimate activity | No risk escalation | Record `SUPPRESSED_VERIFIED`, no alert; independent audit disposition remains. Failed verification routes T1/T2. |
| CS-19 cross-jurisdiction conflict | T3 Legal/Reg Affairs; T4 if enterprise material | Obtain authorized, source-supported resolution decision; pending review is not completion. |
| CS-20 coordinated trade-finance concern | T3; T4 for critical score/enterprise exposure | Coordinate AML, sanctions, trade finance, RM conduct, and report review. Filing/hold decisions remain human-authorized. |

## 4. Decision-support package

Every escalation includes: case ID/status; priority and deadlines; scenario/trigger; risk and confidence scores with version/formula; evidence index with source, timestamp, hash, access classification; agent messages and dissent; missing/stale evidence; conflict taxonomy and tie-break attempt; applicable verified source citations plus unvalidated candidate claims; affected customers/business/control; alternatives and reversible containment options; proposed action and action owner; prior decisions/overrides; reviewer response controls. Redact/minimize by role and jurisdiction.

## 5. Override authorization

An override must specify target field/action, original value, replacement, reason code, free-text rationale, evidence references, actor role, MFA context, timestamp, case version, and expiry/review date. T1 cannot override scoring/priority or integrity gates. T2 may correct case metadata and disposition for P3-P5 with reason. T3 may adjust priority/disposition and approve operational action within delegated policy. T4/CCO approval plus a second authorized approver is required for bypass of a hard policy control or high-impact external action. No one can edit or delete prior evidence/audit events. Security policy cannot be overridden in the case UI.

## 6. SLA breach and re-escalation

At 50% of response deadline, remind owner; at deadline, notify backup; after deadline, elevate one tier and page duty roster for P1/P2. P1 missed acknowledgement triggers immediate T4 backup route; retain original owner and deadline history. P3-P5 missed deadlines create supervisor work item. Escalation events themselves are P1 observability events when configured. An escalation timeout does not auto-close the case or fabricate reviewer approval.

## 7. Feedback and learning loop

Capture reviewer labels (`confirmed indicator`, `benign explained`, `insufficient evidence`, `policy/config issue`, `source error`, `unresolved`) and correction rationale. Feed into a governed evaluation dataset only after privacy review and label quality checks. Model/rule change requires offline evaluation, bias/segment analysis, versioned approval, rollback plan, and staged release; no live agent self-training. Track reviewer disagreement, override rates, CS-18 suppression review, missed detections, and drift. Human feedback is not automatically truth.

## 8. Decision trees

See [risk and priority](decision-trees/risk-escalation.md), [conflict and uncertainty](decision-trees/conflict-and-uncertainty.md), and [urgent action and SLA breach](decision-trees/urgent-and-sla-breach.md). Each tree follows these thresholds and leaves legal interpretation with authorized reviewers.
