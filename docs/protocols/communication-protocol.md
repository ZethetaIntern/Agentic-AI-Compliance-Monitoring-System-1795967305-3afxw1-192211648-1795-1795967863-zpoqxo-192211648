# Inter-Agent Communication Protocol

**Deliverable:** D2  
**Protocol:** Meridian Agent Message Protocol (MAMP)  
**Version:** 1.0  
**Date:** 2026-11-29

## 1. Scope and participants

All TM, CS, RU, and RG communication passes through the regional case coordinator and durable event bus. Direct agent-to-agent calls are prohibited. Protocol messages are structured JSON, schema-versioned, authenticated, correlated, idempotent, priority-routed, and audit-recorded. The protocol transports references to evidence; it does not grant the receiver access by itself.

## 2. Message types and lifecycle

| Type | Purpose | Expected response |
|---|---|---|
| `ALERT` | Agent finding or operational risk signal. | Coordinator ACK, then optional QUERY. |
| `QUERY` | Case-scoped request for analysis or evidence reference. | `RESPONSE` by deadline. |
| `RESPONSE` | Answer to QUERY, including no-finding/partial/unavailable status. | Coordinator ACK. |
| `UPDATE` | Correction, new evidence, status, or regulatory candidate update linked to prior message. | Coordinator ACK and case recomputation when relevant. |
| `HEARTBEAT` | Agent/gateway liveness, queue lag, and readiness. | ACK or health-state update. |
| `ESCALATION` | Route a decision-support package to an authorized human tier. | Human ACK/decision or timed re-escalation. |

Lifecycle: construct → validate schema → authenticate sender → authorize scope → deduplicate → persist durably → acknowledge → route → process → record outcome. A successful transport ACK means durable acceptance, not finding approval or successful completion. `UPDATE` never erases the earlier record.

## 3. Envelope requirements

`envelope` identifies message ID, type, schema version, producer and recipient, case/correlation/causation IDs, priority, creation/expiry times, and idempotency key. `authentication` contains identity and signature/key references only, never bearer secrets. `payload` carries typed data and evidence references. `metadata` includes trace, jurisdiction, classification, rule/model version, retry count, and source provenance. `response` explicitly states whether an acknowledgement is required, the response status, and any deadline. Full syntactic constraints are in [message-schema.json](message-schema.json).

### Versioned details extensions and score units

`payload.details` is a versioned extension envelope with `extensionType`, `extensionVersion`, and `attributes`. The `SCENARIO_TRACE` extension is fully specified in the schema: it requires scenario ID, integer MDEC risk factors `S/A/E/D/G` in the 0–100 range, evidence labels, and a fixture notice; optional attributes include final disposition and authorized-resolution assumptions. Other extension types are reserved until their versioned attribute contracts are registered and validated; producers must not emit an unregistered extension pair.

Score component values in `riskScore.components` are normalized to [0,1]. Convert each to the MDEC raw risk factor by multiplying by 100 before applying the risk formula. The scenario extension preserves the original integer risk factors in `details.attributes.riskFactors`. Confidence components `P/I/F/X/K` are already normalized to [0,1] and enter the confidence formula directly. The final `value` in either score object is an integer from 0 to 100.

## 4. Priority levels and proposed measurable SLAs

Machine delivery SLAs are elapsed wall-clock time from durable source acceptance. Human response SLAs are defined in D4; priority target values below are proposals for the architecture, not observed service results.

| Priority | Meaning | Dispatch target | Durable receiver ACK | Coordinator case decision / next-step target |
|---|---|---:|---:|---:|
| P1 Critical | Potential immediate material harm, sanctions/property issue, severe ongoing risk, or emergency trigger. | <=30s p95; <=60s p99 | <=60s p95 | Assign owner/tier <=1m; escalate to T3/T4 per D4. |
| P2 High | Material potential violation or time-sensitive review. | <=2m p95 | <=5m p95 | Assign owner <=5m; initial reviewer response <=30m. |
| P3 Medium | Control/policy concern requiring routine timely review. | <=5m p95 | <=15m p95 | Queue to T1/T2 <=30m; review target <=4h. |
| P4 Low | Low urgency, informational case, or non-urgent control observation. | <=15m p95 | <=1h p95 | Triage within 1 business day. |
| P5 Informational | Heartbeat, non-case update, or low-risk context with no review demand. | <=60m p95 | <=4h p95 | Process/store within 1 business day; no human review unless policy promotes it. |

Machine delivery targets are percentiles over a rolling 30-day window, reported by region and priority. Human targets use the case jurisdiction's configured calendar/time zone; P1/P2 clocks run 24x7, P3-P5 use the configured business calendar. A P1/P2 deadline breach triggers auto-re-escalation; it never changes an evidence score. Queue age and breach events are observable. D4 may tighten but must not loosen these baseline targets without documenting change control.

## 5. Security and audit

Use mutual TLS with workload identities, message-signing or authenticated broker delivery, short-lived credentials, strict schema validation, bounded payloads, replay protection, and case/jurisdiction scope checks. Broker ACLs enforce producer/consumer types. Evidence locators are access-controlled tokens/references. Every accept/reject/route/retry/dead-letter/ACK and human decision is emitted to D7 audit. Reject messages with expired credentials, mismatched sender identity, unauthorized case, unsupported major schema, or invalid integrity metadata.

## 6. Versioning and compatibility

`schemaVersion` is semantic (`MAJOR.MINOR.PATCH`): additive optional field changes increment MINOR; constraint/documentation corrections increment PATCH; incompatible changes increment MAJOR. Producers and consumers advertise supported versions. Rolling upgrades must support current and immediately prior MINOR within the same MAJOR for at least 90 days (proposed compatibility window). Major-version messages are routed to compatibility adapter or quarantined; never silently coerced. Schema changes require review, examples, migration notes, and a D7 configuration audit event.

## 7. Reliability and back-pressure

At-least-once delivery, deterministic idempotency keys, bounded exponential retry with jitter, and deduplication at coordinator and consumer. Default retries: 5 delivery attempts at 1s, 2s, 4s, 8s, and 16s plus jitter. For P1 and P2, use a maximum of 3 attempts at 1s, 2s, and 4s plus jitter, then route to the urgent DLQ and page operations; the shorter retry window prevents retries from delaying human escalation. No retry after message expiry. On queue lag, pause P4/P5 source pulls first, preserve P1/P2 partitions, apply source flow control, and raise overload alerts. Never ACK before durable write and never silently drop acknowledged evidence.

Dead-letter messages retain original bytes/hash, reason, attempts, first/last failure, priority, case/correlation IDs, and expiry. Replay requires fix reference, authorized operator, replay ID, and audit entry. DLQ replay preserves the original idempotency key unless a human-approved corrected event is explicitly created as a new causally linked message.

See [routing logic](routing-logic.md) for deterministic routing, retry and DLQ procedure.
