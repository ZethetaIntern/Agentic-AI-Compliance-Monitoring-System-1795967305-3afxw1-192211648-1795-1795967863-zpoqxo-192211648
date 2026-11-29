# Data Flow

**Deliverable:** D1 — Source-to-output flow  
**Version:** 1.0  
**Date:** 2026-11-29

## End-to-end flow

```mermaid
%% Title: Regional signal-to-case and report data flow
%% Version: 1.0 | Date: 2026-11-29
sequenceDiagram
  autonumber
  participant S as Source system
  participant G as Regional gateway
  participant B as Durable event bus
  participant O as Case coordinator
  participant A as Specialist agent (TM/CS/RU)
  participant R as Report Generator
  participant H as Authorized reviewer
  participant L as Audit ledger
  S->>G: Signed event + source metadata
  G->>G: Authenticate, validate schema, classify, deduplicate
  G->>B: Persist event; acknowledge after durable write
  B->>O: Deliver with event ID and trace context
  O->>L: Record case creation and routing decision
  O->>A: Case-scoped request/message
  A->>O: Finding + evidence references + score inputs
  O->>L: Append message, finding, score and conflict events
  O->>O: Consensus, priority and escalation decision
  opt Human review required
    O->>H: Decision-support package and deadline
    H->>O: Authenticated decision, reason, evidence refs
    O->>L: Append reviewer decision/override
  end
  O->>R: Versioned case snapshot
  R->>O: Draft report and evidence index
  O->>L: Append report hash/version and status transition
  O-->>H: Report/disposition available in case workbench
```

**Legend:** `autonumber` indicates ordered events within this trace, not globally synchronized clocks. Solid arrows represent authenticated messages. Optional human review is conditional on policy thresholds. **Diagram version 1.0; 2026-11-29.**

## Source onboarding and normalization

Supported logical sources are trading/order-management, payments and trade finance, approved communication archives, account/client/reference data, internal control catalog, and official regulator publication feeds. Source adapters attach source system ID, immutable source-event ID, event time, ingestion time, schema version, jurisdiction label (when known), data classification, integrity checksum, and lawful-purpose/access tag from the owning system. The gateway rejects unauthenticated producers, quarantines malformed or unverifiable events, and deduplicates by `(source_system, source_event_id, source_version)`.

Raw communications and financial records remain in their source or approved regional evidence store. Messages carry minimal snippets only when necessary and authorized; otherwise they carry locator, hash, excerpt policy, and access token reference. Derived scores do not replace the source record.

## Transaction and communication paths

1. **Transactions:** stream transaction/order/payment events; batch reconciliation can replay a bounded time window and must mark late-arriving inputs. TM applies a versioned rule set and emits a finding or an explicit no-finding summary for a configured aggregate window.
2. **Communications:** archive connectors deliver approved records and metadata. CS detects policy indicators, then requests only case-relevant transaction or regulatory context through the coordinator; raw content access remains separately authorized.
3. **Regulatory updates:** RU polls/subscribes to allowlisted official sources, stores source bytes/hash and publication metadata, detects a candidate change, and maps it to controls. A human validates the interpretation before a policy is activated.
4. **Case coordination:** coordinator creates/updates the case, assigns priority, calls relevant agents, applies D3 consensus, invokes D4 escalation, and commits every state transition.
5. **Reporting:** RG renders a report from an immutable case snapshot. External filings, regulator notifications, transaction holds/releases, and customer actions remain separate human-authorized workflows.

## Data minimization and regional flow

Regional policy decides whether a data element may cross a border. Default global telemetry contains service health, pseudonymous case ID, event counts, latency, error class, and jurisdiction tag only. It excludes communication body, account identifiers, names, and full transaction detail. Cross-region support or disaster recovery uses only an approved region and an approved replication set; if none is approved, queue locally and raise an operational alert rather than silently exporting.

## Data states and lineage

| State | Owner | Integrity/lineage requirement |
|---|---|---|
| Source event | Source system | Source ID/version, source timestamp, source signature or transport identity, source checksum. |
| Normalized event | Gateway | Normalizer version, validation outcome, original reference, ingestion timestamp. |
| Agent finding | Agent | Agent/rule/model version, input references, deterministic score inputs, output schema version. |
| Case decision | Coordinator/human | Prior state, decision rule version, consensus/conflict outcome, actor, reason, timestamps. |
| Report | RG/human approver | Snapshot version, evidence index, report hash, audience, approval/distribution status. |

## Data-flow controls

Encrypt transport and storage; authenticate each producer and consumer; enforce region/case-scoped authorization; use explicit consent/authority metadata where the institution's legal basis requires it; apply retention and legal holds by record class; propagate deletion/hold state without removing records subject to preservation obligations. Full controls are in [security architecture](security-architecture.md), [retention policy](../observability/retention-policy.md), and [audit trail](../observability/audit-trail.md).
