# Logging Specification

**Deliverable:** D7 — logging taxonomy and structured events  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Design specification

## Scope and principles

Logs support operational monitoring, investigation, and evidence lineage. They do not establish a legal violation. Every event is attributable to a service or human identity, time-stamped in UTC, correlated to a case/message where permitted, and protected against unauthorized alteration. Store only data necessary for the stated operational or evidentiary purpose; sensitive payloads remain in a separately authorized evidence store and logs carry references and hashes.

## Eight-category taxonomy

| Category | Events | Minimum useful fields |
|---|---|---|
| Agent Lifecycle | Agent start/stop, health, deployment/model/rule version, lease, tool call outcome | agentId, version, state, region, traceId, timestamp |
| Detection Events | Input accepted, rule/model evaluated, candidate finding, suppression, disposition | caseId, findingId, evidenceRefs, ruleVersion, confidence, risk, disposition |
| Communication Events | Publish, route, acknowledge, retry, reject, expire, dead-letter, replay | messageId, type, schemaVersion, sender, recipient, priority, attempt, outcome |
| Escalation Events | Tier selection, assignment, SLA clock, reassignment, overdue | caseId, tier, priority, triggerCodes, assignedRole, dueAt |
| Human Decision Events | Review, approve/reject, override, rationale, feedback | actorId, role, decision, reasonCode, evidenceSnapshot, authorizationRef |
| Report Generation | Request, snapshot version, generated artifact, delivery status | reportId, caseId, version, evidence index hash, audience, status |
| System Performance | Throughput, queue age/depth, latency, errors, saturation, capacity | service, region, metric, value, unit, window, target, traceId |
| Security Events | Authentication/authorization, policy denial, key use, integrity verification, access | principal, resource, action, result, policyVersion, source, correlationId |

## Structured event envelope

The following is an illustrative design shape, not an implemented runtime schema:

```json
{
  "eventId": "uuid",
  "occurredAt": "RFC3339 UTC timestamp",
  "category": "Detection Events",
  "eventType": "finding.created",
  "schemaVersion": "1.0.0",
  "environment": "design-example",
  "region": "region-code",
  "service": "TM",
  "serviceVersion": "release-id",
  "principal": {"id": "workload-or-user-id", "type": "workload"},
  "traceId": "uuid",
  "messageId": "uuid",
  "caseId": "case-reference-or-null",
  "priority": "P1",
  "outcome": "accepted",
  "reasonCodes": [],
  "evidenceRefs": [],
  "payloadDigest": "sha256:hex-or-null",
  "dataClassification": "restricted",
  "jurisdictionTags": [],
  "integrity": {"partition": "partition-id", "sequence": 0, "previousHash": "sha256:hex", "eventHash": "sha256:hex"}
}
```

Production schema must define enums, required/optional fields, size bounds, timestamp rules, redaction and version compatibility. Do not place full customer data, full communication bodies, credentials, or secrets in general logs. Use opaque evidence references; restrict excerpt access to authorized case review.

## Collection and access

Emit append-only events through authenticated, encrypted transport into regional partitions. Enforce service-specific write identities, least-privilege reader roles, case/jurisdiction filters, and audited exports. Normalize clocks to UTC and retain source timestamps and ingestion timestamps separately when relevant. Dashboards use aggregated or pseudonymized data. Log pipeline failure raises an independent security/availability signal; buffer locally only within a bounded encrypted spool and record gaps on recovery.

## Integrity and retention

Hash chaining, signed checkpoints, independent immutable checkpoint storage, verification cadence, key rotation, and incident response are specified in [audit trail](audit-trail.md). Record-class retention and legal holds are specified in [retention policy](retention-policy.md). Retention values are not globally uniform and require entity/jurisdiction counsel approval before deployment.
