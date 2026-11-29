# System Topology

**Deliverable:** D1 — Multi-Agent System Architecture  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Design specification; not implemented or load-tested

## Purpose and architecture choice

Meridian Global Bank is modeled as a 12-country institution handling 2.4 million transaction records and 850,000 communication records per day across 23 regulator contexts. The design uses regional data-processing cells with a durable event backbone and a logically centralized, highly available workflow coordinator. Four stateless specialist agent pools provide detection and analysis; the coordinator owns case state, deadlines, retries, and fan-out. The coordinator is replicated and has no single-instance dependency. A case journal and append-only audit store persist state transitions.

This hybrid was selected for traceability and ordered case handling: event ingestion remains decoupled, while the coordinator makes multi-agent paths, timeouts, and escalation explicit. Independent regional cells limit cross-border movement. Only approved, minimized case metadata is shared across cells. Exact data residency and regulator access constraints require jurisdiction-specific legal/security validation.

## Topology diagram

```mermaid
%% Title: Meridian multi-agent compliance monitoring topology
%% Version: 1.0 | Date: 2026-11-29
flowchart LR
  subgraph SRC[Regional source systems]
    TR[Trading and payment systems]
    CM[Approved email and voice archives]
    RGFEED[Regulatory source adapters]
    KYC[KYC, client and reference data]
  end
  subgraph CELL[Regional compliance cell — one per approved processing region]
    GW[Authenticated ingestion gateways]
    BUS[(Durable regional event bus)]
    ORCH[Replicated case coordinator]
    TM[TM pool]
    CS[CS pool]
    RU[RU pool]
    RG[RG pool]
    CASE[(Case state and evidence-reference store)]
    AUD[(Append-only audit ledger)]
    DLQ[(Priority-aware dead-letter queues)]
  end
  subgraph HUMAN[Authorized review and operations]
    HUI[Compliance case workbench]
    DASH[Operations dashboards]
    IAM[Enterprise identity and policy service]
  end
  subgraph OUTPUT[Controlled outputs]
    REP[Signed reports and case dispositions]
    NOTIFY[Approved regulator/legal workflow]
  end
  TR --> GW
  CM --> GW
  RGFEED --> GW
  KYC --> GW
  GW --> BUS
  BUS --> ORCH
  ORCH <--> TM
  ORCH <--> CS
  ORCH <--> RU
  ORCH <--> RG
  ORCH --> CASE
  ORCH --> AUD
  BUS --> DLQ
  ORCH --> DLQ
  IAM -. authorization .-> GW
  IAM -. authorization .-> ORCH
  IAM -. authorization .-> HUI
  CASE --> HUI
  AUD --> DASH
  CASE --> RG
  RG --> REP
  REP --> HUI
  HUI --> NOTIFY
  HUI --> AUD
```

**Legend:** solid arrows are data/message flows; dotted arrows are authorization dependencies; cylinders are durable stores; redelivery and quarantine are mediated by the coordinator/DLQ. Diagram scope is one regional cell; deploy only regions approved by legal, privacy, and security review.

## Components and trust boundaries

1. **Source boundary:** system-of-record owners publish signed or mutually authenticated events. Ingestion validates schema, source identity, event time, and replay key.
2. **Regional processing boundary:** bus, coordinator, agent pools, case store, and regional evidence references operate under regional policy. Raw content is not copied to a global control plane by default.
3. **Human boundary:** case workbench requires named user identity, role and case authorization, step-up authentication for overrides, and reason capture.
4. **External boundary:** regulatory feeds are source-allowlisted, versioned, and treated as untrusted input until provenance and publication status are checked. Regulator/legal notifications require human authorization.
5. **Operations boundary:** dashboards expose minimized aggregates; support access is time-bound, approved, and audited.

## Core design decisions

| Decision | Specification | Trade-off / validation |
|---|---|---|
| Processing model | Regional event-driven ingestion plus orchestrated case workflows. | Explicit workflow is easier to replay/audit; coordinator availability and regional replication must be designed. |
| Case state | Versioned state transitions persisted before acknowledging workflow progress. | Requires idempotency and migration rules. |
| Evidence | Store evidence in source systems or approved regional immutable evidence vault; messages carry references and hashes, not unnecessary full content. | Source access and retention need jurisdiction approval. |
| Recovery | At-least-once delivery, idempotent consumers, bounded retries, priority DLQs, controlled replay. | Duplicate events are expected and deduplicated by idempotency key. |
| Human authority | Agents recommend and explain; authorized humans decide reportable/legal actions, hold release, and overrides. | No autonomous filing or legal conclusion. |

## Availability and degradation

Loss of a source adapter pauses only its feed and marks its coverage stale. Loss of an agent does not discard events: the coordinator queues work, retries within the message SLA, and routes exhaustion to a DLQ with a case-level degraded-state marker. Loss of a regional cell fails over only to a legally approved recovery location. If no approved region is available, intake is durably queued or explicitly rejected with alerting; cross-border failover is not implicit. See [failure modes](failure-modes.md), [security architecture](security-architecture.md), and [data flow](data-flow.md).

## Unresolved design decisions

Select broker, workflow engine, storage products, deployment provider, and exact region topology during implementation planning after throughput tests, procurement review, threat modeling, and data-residency analysis. This document does not claim production deployment.
