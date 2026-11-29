# Scaling and Capacity Model

**Deliverable:** D1 — Capacity and performance design  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Planning model; assumptions require workload validation

## Inputs and average-rate arithmetic

Assignment workload: 2,400,000 transactions/day and 850,000 communications/day. Use 86,400 seconds/day for a uniform-arrival average:

- Transactions: 2,400,000 / 86,400 = **27.78 events/s average**.
- Communications: 850,000 / 86,400 = **9.84 events/s average**.
- Combined: **3,250,000/day = 37.62 events/s average**.
- Proposed 10× planning peak: **277.78 transaction events/s**, **98.38 communication events/s**, **376.16 total events/s**.

Ten-times average is an explicit planning assumption only. It is not derived from measured intraday data. Batch arrival bursts may exceed it; workload distribution, message size, enrichment fan-out, and case correlation must be measured before sizing.

## Throughput budget

| Workload stage | Planning rate | Proposed objective | Design consequence |
|---|---:|---|---|
| Transaction gateway/bus | 278 events/s aggregate at 10× | Sustain 1.25× planning peak (347 events/s) for 15 minutes as a design margin target | Partitioned durable event log; validate with representative payload sizes. |
| Communication gateway/bus | 99 events/s aggregate at 10× | Sustain 1.25× peak (124 events/s) for 15 minutes | Separate queue/consumer pool to prevent payload-heavy communication scans starving TM. |
| Combined ingress | 377 events/s at planning peak | 471 events/s for 15 minutes (rounded 1.25× headroom) | Capacity model includes retries and enrichment fan-out separately. |
| Agent message traffic | Scenario-dependent fan-out; not equal to ingress | Design for up to 4 specialist calls per correlated case plus retries; cap fan-out per case | Avoid multiplying every source event by four; trigger agents by routing rules. |
| RG reports | Case-dependent | P1/P2 draft within 60s and other reports within 5m after snapshot completion | Dedicated report workers and bounded render queue. |

## Latency and reliability targets

Use Stage 1 proposed targets: transaction detection p95 <=60s / p99 <=180s; communication detection p95 <=5m / p99 <=15m; P1 dispatch p95 <=30s and acknowledgement <=60s; service availability >=99.9% monthly; RTO <=60m and RPO=0 for acknowledged evidence/audit records. Percentiles begin at source event time when source clock quality is known; also report ingestion-to-finding latency to separate upstream delay. Clock skew and late-arriving events must be visible.

## Horizontal scaling and isolation

- Scale regional gateways and agent consumers independently by partition lag, oldest-message age, CPU/memory, and concurrency.
- Partition event streams by region plus a stable pseudonymous account/case key; avoid global hot keys. Partitioning keys are subject to privacy approval.
- Reserve capacity per priority so P1/P2 work has isolated consumers and cannot be blocked by P4/P5.
- Keep TM, CS, RU, and RG pools separate; use per-agent quotas to contain runaway fan-out.
- Use queue-age-based autoscaling with cooldown/hysteresis and hard maximums to avoid oscillation.
- Store raw evidence in approved regional storage; keep global metrics aggregated and pseudonymous.
- Back-pressure sources using documented acknowledgements, rate limits, or source-side replay; never acknowledge before durable persistence.

## Storage sizing method (not a fabricated estimate)

Exact storage cannot be calculated without average serialized event sizes, evidence reference strategy, metadata overhead, replication factor, retention by jurisdiction, and report frequency. Implementation planning should calculate:

`daily_ingest_bytes = tx_count × avg_tx_record_bytes + comm_count × avg_comm_metadata_bytes + evidence_copy_bytes + audit_bytes`

`retained_capacity = sum(daily_ingest_bytes_by_class × applicable_retention_days × replication_factor) + indexes + 30% operational headroom`

The 30% headroom is a proposed engineering margin, not a sourced workload fact; validate it. Do not place full communication content in the event bus or global telemetry by default.

## Cost constraint

Assignment states a $47M base budget and a 10% increase; arithmetic ceiling is **$51.7M**. No component prices, run duration, or cost allocation are supplied. Stage 2 therefore sets a budget constraint and cost-model inputs, not a fabricated estimate. Compare regional infrastructure, licensed feeds, model inference, archival, and operations in procurement planning.

## Batch versus real-time

Use streaming for urgent transaction, sanctions-screening, communication, and escalation signals where source contracts permit. Use bounded micro-batches for historical pattern aggregation, cross-account matching, archive backfill, and regulatory-feed reconciliation. Batch results must record window boundaries, watermark, late-data policy, and rule version. Critical signals cannot wait for a batch close if the real-time path is available.

## Validation plan (future)

Benchmark representative peak payloads and agent fan-out; test 1.25× proposed peak; verify p95/p99 boundaries, queue recovery, priority isolation, storage calculations, regional failover constraints, and cost envelope. No load test has been run and no capacity result is claimed.
