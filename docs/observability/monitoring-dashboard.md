# Monitoring Dashboard

**Deliverable:** D7 — three dashboard panels  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Design specification

All views are role-restricted, jurisdiction-filtered, and backed by the eight-category taxonomy in [logging spec](logging-spec.md). Show target and observed values, time window, region, source freshness, and alert state. Dashboard values are operational indicators, not compliance conclusions.

## Panel 1 — System Health

Purpose: detect degraded processing before case service levels are missed.

- Ingest and completed throughput by stream and region, compared with the 10× planning envelope.
- Queue depth, oldest-message age, consumer lag, active workers and saturation.
- p50/p95/p99 event-to-finding and message delivery latency by priority.
- Error, retry, dead-letter, schema-rejection, dependency availability, and audit-checkpoint lag.
- Alerts: P1/P2 queue age nearing its stated deadline; sustained throughput below intake; integrity verification failure; dead-letter growth; unavailable source or region.

## Panel 2 — Compliance Effectiveness

Purpose: review quality and outcomes over labeled, human-reviewed case cohorts.

- Findings by typology, jurisdiction, priority, agent/rule version, and disposition.
- Human-confirmed true/false-positive rates and confidence calibration only where labeled denominator and review window are displayed.
- Suppression counts with evidence-backed reason codes; monitor for unexplained or version-correlated changes.
- Conflict frequency, unresolved source-version conflicts, escalation outcomes, and report completeness.
- Show sample size, missing labels, and confidence interval/method; avoid claiming effectiveness from unlabeled alerts.

## Panel 3 — Operational Intelligence

Purpose: help authorized operations and compliance leaders allocate review capacity.

- Open cases by tier/priority, SLA age/breach, reviewer workload, reassignment, and aging.
- Work volume and case cycle time by jurisdiction and typology.
- Source freshness and regulatory-change candidates awaiting authorized validation.
- Report-generation backlog, evidence completeness, and audit-hold inventory.
- Forecast demand and reviewer capacity using clearly labeled assumptions; do not infer legal deadlines from these forecasts.

## Access and alert governance

Use aggregate metrics by default. Case-level drill-down requires case authorization and creates an audited Security Events record. Thresholds are configurable, versioned, tested against operational data, and reviewed by service owners; exact production alert thresholds remain deployment decisions. Dashboard export is controlled and logged.
