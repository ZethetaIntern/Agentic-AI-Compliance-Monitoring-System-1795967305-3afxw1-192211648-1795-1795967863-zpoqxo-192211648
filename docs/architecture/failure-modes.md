# Failure Modes and Recovery

**Deliverable:** D1 — Failure analysis  
**Version:** 1.0  
**Date:** 2026-11-29

## Recovery principles

Persist before acknowledging; assume at-least-once delivery; make consumers idempotent; preserve original event and evidence references; isolate failures by region and workload; fail closed for authorization and source integrity; expose stale coverage; do not silently drop work. Proposed core targets from Stage 1 are RTO <=60 minutes and RPO=0 for acknowledged evidence/audit records; these are design goals and have not been tested.

| Component / failure | Detection | Mitigation and recovery | Fallback / human action | Audit and data-integrity requirement |
|---|---|---|---|---|
| Source connector offline or feed gap | Heartbeat timeout, sequence gap, source lag | Retry with exponential backoff and jitter; resume from source offset; reconcile window | Mark source coverage stale; assign human queue if P1 feed is unavailable | Record outage, gap interval, replay range, reconciliation counts |
| Invalid/forged source event | Signature/identity or schema validation failure | Quarantine; block producer credential if suspected compromise | Manual source-owner review; never treat invalid input as evidence | Preserve original bytes/hash, rejection reason, source identity |
| Event broker partition unavailable | Broker health, publish error, lag | Replicated durable broker; producer local spool only if encrypted and bounded; replay on recovery | If durable acknowledgement impossible, reject/defer explicitly and alert operations | No ack before durable write; record spool/replay IDs |
| Duplicate/out-of-order events | Idempotency key collision, event-time watermark | Deduplicate by immutable source key; reorder within bounded window; late-event correction | Reopen/recompute affected case if late evidence changes decision | Link duplicate and superseded event; preserve prior decision |
| TM worker pool unavailable | Heartbeat and consumer lag | Reschedule partition; autoscale healthy workers; bounded retry | Prioritize P1/P2 and show transaction-monitoring coverage gap | Store message attempts and last successful checkpoint |
| CS worker pool unavailable | Heartbeat, archive lag | Reassign queued authorized archive records; maintain ordering per source | Mark communication coverage delayed; do not claim scan complete | Preserve source offsets, attempted rule version and queue age |
| RU feed/source unavailable | Poll failure, stale-source threshold | Continue last verified snapshot, retry; compare feed checksum after return | Flag regulatory coverage freshness; route new known changes for manual source check | Store last-good version, unavailable interval, source URL/status |
| RG unavailable | Job timeout, failed render | Retry from immutable case snapshot; use approved template fallback | Analyst can access structured case record; no unreviewed auto-send | Report version/hash only after completed render |
| Coordinator instance failure | Health check, lease loss | Replicated leader election/lease; resume from persisted workflow state; deduplicate in-flight action | Regional cell remains queued if quorum lost | Record coordinator epoch and workflow replay boundary |
| Case store unavailable | Read/write errors, replication lag | Retry; route to approved replica; preserve event bus backlog | No state-changing decision without durable case write | Ensure write-ahead journal and RPO target; mark affected cases delayed |
| Audit ledger write/verification failure | Append error or hash-chain mismatch | Halt decision finalization; queue sealed audit batch; alert security/compliance | Fail closed for override, report release, or case closure | Preserve unverified segment, isolate keys, initiate incident review |
| Human workbench / IAM outage | Login or authorization failure | Failover to approved identity/workbench region; retry | Page on-call reviewers; deadlines continue and auto-escalate | Log outages and missed SLA/escalation events when service returns |
| External source changed/removed | HTTP status, hash/version mismatch | Store prior source capture; poll official mirror/alternative approved URL | RU marks source unavailable and requests manual verification | Keep source URL, fetch time, content hash, and source version |
| DLQ threshold exceeded | DLQ depth/oldest message alarm | Stop blind retry; classify root cause; controlled replay after correction | Duty manager reviews impacted priorities/cases | Preserve original message, attempts, replay actor, and resolution |
| Regional disaster | Region-level health and replication checks | Fail over only to a pre-approved recovery region with authorized data classes | If no lawful destination is approved, queue locally and notify owners | Record recovery point, transfer authorization, and data reconciliation |
| Key/certificate expiry or compromise | Expiry inventory, failed mTLS, key alert | Rotate/revoke credentials; isolate affected principal | Break-glass process only with dual approval | Record key ID, actor, rotation/revocation, and affected messages |
| Capacity exhaustion / queue flood | Lag, queue age, CPU/memory, rejection rate | Apply back-pressure, scale to cap, reserve priority partitions | Defer P4/P5 per policy; protect P1/P2; notify operations | Record dropped/rejected only when explicit; no silent loss |

## Recovery sequence

1. Detect and declare component/region degradation with start time and owner.
2. Stop unsafe actions (unapproved cross-border copy, report release, case closure, override) while preserving durable intake.
3. Restore identity, key, storage, and broker dependencies before consumers.
4. Replay from persisted offsets using idempotency keys; route repeated failures to DLQ.
5. Reconcile source counts, event IDs, case transitions, and audit-chain hashes.
6. Recompute impacted cases when source evidence or rule version changed; preserve old decisions and link the new decision.
7. Record recovery sign-off by operations and compliance; clear degraded coverage only after reconciliation.

## Operational acceptance checks for later implementation

Measure failover and recovery against stated RTO/RPO; inject broker/agent/storage failures; verify zero loss of acknowledged evidence/audit events; prove no duplicate reports or external actions; test region restrictions; verify all failure paths produce observability events. These are future implementation checks, not performed tests.
