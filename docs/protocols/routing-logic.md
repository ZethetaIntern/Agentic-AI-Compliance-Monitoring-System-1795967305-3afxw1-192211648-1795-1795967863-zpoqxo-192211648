# Message Routing Logic

**Deliverable:** D2  
**Version:** 1.0  
**Date:** 2026-11-29

## Deterministic routing

1. Authenticate source identity and validate the complete D2 JSON schema.
2. Check message expiry, signature/transport identity, case jurisdiction, data classification, sender/recipient contract, and idempotency key.
3. Persist accepted message and audit event before ACK. Reject invalid or unauthorized messages with reason code; do not route them to an agent.
4. Route by explicit `messageType`, domain and case policy. The coordinator chooses only contract-approved recipients:

| Signal family | First recipient | Conditional fan-out |
|---|---|---|
| Transaction/order/payment/trade finance | TM | RU for sourced regulatory context; CS for case-linked communication; RG after snapshot complete. |
| Authorized business communication | CS | TM for matching activity; RU for jurisdiction/control context; RG after snapshot complete. |
| Official regulatory source update | RU | TM/CS only after candidate control mapping; RG for impact report. |
| Human escalation | HUMAN_WORKBENCH | Tier role selected by D4; RG prepares package. |
| Report request | RG | Coordinator supplies immutable case snapshot. |
| Heartbeat | COORDINATOR/health service | No case fan-out. |

5. If recipient is unavailable, enqueue by priority and preserve ordering within case; independent cases remain parallel.
6. Record each routing decision, policy version, recipient, deadline, and result in the audit ledger.

## Priority assignment

Priority is assigned by deterministic risk score and explicit urgent triggers in D3/D4. Lowest numeric priority is most urgent. A receiver may raise priority with reason/evidence; lowering priority requires coordinator policy and is separately audited. Human decisions can change case priority with reason and role authorization. No agent may downgrade P1 because its own confidence is low; low confidence on a high-impact signal triggers human review.

Proposed routing/acknowledgement SLAs:

| Priority | Dispatch p95 | ACK p95 | Reviewer response target | Missed target |
|---|---:|---:|---:|---|
| P1 | 30s | 60s | Tier 3/4 acknowledge <=5m; decision/containment direction <=15m | Immediate page, route backup reviewer, auto-escalate one tier; retain P1. |
| P2 | 2m | 5m | First reviewer response <=30m | Reassign and elevate to manager after deadline. |
| P3 | 5m | 15m | Review <=4h | Queue manager alert and re-triage. |
| P4 | 15m | 1h | Triage <=1 business day | Supervisor dashboard alert after business-day deadline. |
| P5 | 60m | 4h | Process <=1 business day; no human response required unless promoted | Mark overdue operational work item; do not create unnecessary compliance alert. |

All are proposed design targets; SLA clocks and calendars are defined in protocol D2/D4. SLA misses do not change underlying risk/confidence scores.

## Retry, timeout, dead-letter

Transport retry policy is the same in D2 and this routing design: default-priority messages receive up to 5 attempts at 1s, 2s, 4s, 8s, and 16s plus randomized jitter; P1/P2 receive up to 3 attempts at 1s, 2s, and 4s plus randomized jitter, then route to urgent DLQ and page operations. No retry occurs after expiry. Agent processing timeout defaults: TM 30s, CS 120s, RU 300s, RG 60s for P1/P2; P3-P5 may extend up to 4× with a status heartbeat. These are proposal defaults to validate. A timeout is an `UNAVAILABLE`/partial result, not a no-finding result.

Dead-letter fields: original message ID/hash, case/correlation IDs, reason, attempt count, timestamps, priority, receiver, schema version, source reference, and next action. DLQ operator classifies as transient, invalid, authorization, version mismatch, or permanent data issue. Replay requires corrected dependency, runbook/ticket, authorized operator, new replay event ID, and audit. Preserve original idempotency key to avoid duplicate effect.

## Version and schema error handling

Accept current and prior MINOR version within active MAJOR. Unknown major version is quarantined and emits a security/operations event. Missing optional fields get schema defaults only where explicitly defined. Missing required fields are rejected. Never guess a field, priority, jurisdiction, or agent identity. Producers roll forward only after consumer compatibility advertisement.

## Back-pressure and ordering

Expose queue depth, oldest age, ingress rate, consumer lag, retries, DLQ rate, and per-priority service-time percentiles. Apply quotas by source and agent. At 70% queue capacity alert; at 85% pause P4/P5 polling and apply source back-pressure; at 95% reject new non-critical work with explicit source response while reserving capacity for P1/P2. Thresholds are initial proposed values and must be calibrated to actual broker capacity. Preserve per-case order; late/out-of-order evidence triggers recomputation, not overwriting. No acknowledged message is silently discarded.
