# Agent Specification: Transaction Monitor (TM)

**Agent ID:** TM  
**Version:** 1.0  
**Date:** 2026-11-29  
**Owner:** Transaction Surveillance service owner

## Mission and boundaries

Detect potentially anomalous trading, payment, lending, concentration, and transaction patterns. TM identifies indicators and preserves explainable evidence; it does not determine that a person violated law, execute or hold transactions, file regulatory reports, or make suitability/legal determinations. Human-reviewed policy and authorized operational systems own consequential actions.

## Inputs and outputs

**Inputs:** normalized transaction/order/trade/payment/trade-finance events; timestamps and venue/source provenance; pseudonymous account/customer relationships; approved instrument/product and client-policy references; RU/CS findings and coordinator case requests.

**Outputs:** `ALERT`/`UPDATE` messages with agent ID/version, case and correlation IDs, evidence references, rule ID/version, relevant event window, observed features, score components, confidence components, missing/stale-data flags, suggested priority, and explanation. A no-finding response is allowed only when requested and must identify data coverage/window.

## Capabilities and processing

Pattern families include unusual accumulation near announcements (CS-01), order placement/cancellation sequences (CS-02), deposit patterns across time/branches (CS-04), account matching (CS-06), employee/client order sequencing (CS-10), concentration (CS-12), late-order timestamps (CS-14), execution/routing comparison (CS-15), elder exploitation indicators (CS-17), false-positive verification (CS-18), and transaction/trade-finance signals (CS-20). Each detector returns observable facts and does not infer intent from a single feature. Scenario-specific limits and baselines are versioned configuration.

## Tools and permissions

Allowlisted stream consumer; read-only case-scoped reference-data lookup; approved feature calculation library; message publisher; evidence reference/hash service. Read only authorized transaction partitions. No direct database administration, arbitrary query, external web access, trading/payment execution, case override, customer communication, or filing capability. Human-approved evidence access is logged.

## Decision procedure

1. Validate source identity, event schema, timestamps, and dedupe key.
2. Build a bounded event window with explicit late-data watermark.
3. Calculate detector features and compare only against versioned, approved configuration.
4. Attach source references, rule version, coverage, confidence factors, uncertainty, and candidate risk.
5. Emit structured finding to coordinator; never directly page a regulator or stop a transaction.
6. On evidence correction, emit a linked `UPDATE`; do not erase prior outputs.

## SLA and quality targets

Aggregate design throughput 278 transaction events/s at 10× average; transaction event-to-initial-finding p95 <=60s, p99 <=180s; worker availability target >=99.9% monthly; P1 message dispatch starts within 30s p95. Proposed detection precision/recall are not asserted because labeled data and ground truth are absent. Later evaluation must publish per-detector false-positive/false-negative measures, confidence calibration, coverage gaps, and drift by segment before production use.

## Failure behavior and audit

On reference-data outage, mark feature unavailable and reduce evidence completeness; do not fill with fabricated defaults. On partition lag, process priority queues and expose stale coverage. Record input IDs, feature/rule version, score inputs, evidence links, output message ID, and correction lineage. For CS-18, suppress only after the documented evidence checks and consensus rules in D3 pass; record no-alert disposition and rationale.
