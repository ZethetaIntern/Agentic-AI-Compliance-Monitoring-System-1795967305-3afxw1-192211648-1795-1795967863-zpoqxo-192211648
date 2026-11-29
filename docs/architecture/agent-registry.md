# Agent Registry

**Deliverable:** D1 — Agent registry  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Design specification

| ID | Agent | Owned capability | Inputs | Outputs | Tool scope and permissions | Resource / service target |
|---|---|---|---|---|---|---|
| TM | Transaction Monitor | Transaction, trade, order, payment, concentration, and behavioral-pattern detection. | Regional transaction/order/payment events; approved account and instrument reference data; case context. | Findings with rule/model version, evidence references, risk factors, confidence factors, and suggested priority. | Read authorized transaction streams and narrowly scoped reference data; publish findings to coordinator. No trade execution, payment hold/release, customer contact, SAR filing, or arbitrary account access. | Horizontal consumer pool; aggregate 278 transaction events/s at 10× baseline; event-to-finding p95 <=60s target. |
| CS | Communication Scanner | Authorized business-communication surveillance for conduct, information barriers, recordkeeping, and communication-risk patterns. | Approved archived business communications and metadata; policy lexicons; case references. | Findings with source locator, minimal excerpt/hash, context, policy/rule version, uncertainty, and confidence factors. | Read only approved archives and case-scoped context; publish findings. No access to personal channels unless the source is explicitly authorized; no message sending/deletion. | Aggregate 99 communications/s at 10× baseline; event-to-finding p95 <=5m target. |
| RU | Regulatory Update Tracker | Source monitoring, version/provenance tracking, change extraction, jurisdiction/control impact mapping. | Allowlisted official publications, regulator feeds, internal policy/control inventory, scenario jurisdiction metadata. | Change record with official source URL, publication/effective date if stated, quoted locator, extracted candidate change, confidence, and human-validation state. | Read allowlisted public sources and approved internal control catalog; create candidate change records. Cannot alter policy/control status, make legal determinations, or submit filings. | Poll/event ingest within source limits; newly available official update candidate indexed within 15m target after accessible feed delivery. |
| RG | Report Generator | Assemble audience-specific, evidence-linked case reports and decision packages. | Coordinator-approved case snapshot, findings, message history, evidence metadata, human decisions. | Versioned report, executive summary, analyst detail, limitations, evidence index, and status. | Read only case-scoped approved fields; write report to controlled case store. No case closure, external distribution, filing, or alteration of source findings. | P1/P2 report draft within 60s of complete case snapshot; all other report drafts within 5m target. |

## Shared agent contract

All agents are workload identities with mutual TLS client credentials, a registered agent ID, deployment/version identity, and short-lived authorization. Each consumes only assigned message types and regional partitions, uses schema-versioned messages, and emits a trace/case ID and evidence references. Agents are stateless between messages except for explicitly versioned caches; authoritative case state lives in the coordinator. Tool calls use allowlisted service endpoints, per-agent scopes, deadlines, and audit events. Agents cannot grant themselves permissions, change their own model/rule release, or override human decisions.

## Resource requirements and deployment assumptions

Run separately scalable worker pools per region and workload type. Partition by stable regional/account/case keys subject to privacy controls. Provision compute from measured payload sizes and model/rule execution profiles; the planning throughput and latency targets in [scaling and capacity](scaling-and-capacity.md) are aggregate targets, not per-pod promises. Use autoscaling on lag, oldest-message age, CPU/memory, and concurrency with bounded maximums and reserved capacity for P1/P2. Maintain separate queues for RU feed work and RG report assembly to prevent transaction bursts starving those services.

## Related specifications

- Agent behavior and limits: [TM](../agents/transaction-monitor.md), [CS](../agents/communication-scanner.md), [RU](../agents/regulatory-tracker.md), [RG](../agents/report-generator.md).
- Capability ownership and six boundary contracts: [capability matrix](../agents/capability-matrix.md).
- Message envelope and routing: [communication protocol](../protocols/communication-protocol.md), [schema](../protocols/message-schema.json), [routing logic](../protocols/routing-logic.md).

## Jurisdiction sources to validate

The design uses sources as candidate inputs, not as an exhaustive legal map: [SEC electronic recordkeeping guidance](https://www.sec.gov/investment/amendments-electronic-recordkeeping-requirements-broker-dealers), [FCA Handbook SYSC 6](https://handbook.fca.org.uk/handbook/sysc6), [FINRA Rule 3110](https://www.finra.org/rules-guidance/rulebooks/finra-rules/3110), [OFAC sanctions FAQs](https://ofac.treasury.gov/faqs), [SEBI legal regulations](https://www.sebi.gov.in/legal/regulations.html), [RBI Commercial Banks – Know Your Customer Directions, 2025](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141), and [India Code PMLA](https://www.indiacode.nic.in/handle/123456789/2036). RBI repealed the 2016 KYC Master Direction on November 28, 2025; the applicable 2025 direction depends on regulated entity type. Counsel must validate applicability by entity, activity, product, and jurisdiction.
