# Security Architecture

**Deliverable:** D1 — Security, privacy, identity and access design  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Proposed controls; threat-model and jurisdiction review required

## Security objectives

Confidentiality of financial, employee, customer, and regulatory data; integrity and reconstructability of evidence and decisions; availability of priority case processing; least-privilege agent behavior; accountable human authority; and privacy-aware regional processing. Security controls support compliance workflows but do not establish legal compliance by themselves.

## Identity and authentication

- **Workloads:** unique non-human identity per agent service, gateway, coordinator, and connector; mutual TLS; short-lived certificates; automated rotation; issuer and audience validation; no shared static agent credential.
- **People:** enterprise SSO, phishing-resistant MFA where supported, role and case attributes, step-up authentication for override, report release, and sensitive evidence access.
- **Source adapters:** per-source client identity and allowlisted endpoint; signed payload or authenticated transport; source identity stored with each event.
- **Authorization:** policy-as-code using role, jurisdiction, case assignment, data classification, purpose, and action. Deny by default. Agent actions are read-source / publish-finding / read-case-scoped fields only unless a narrowly reviewed capability is added.
- **Break glass:** time-bounded, dual-approved access with reason, ticket/case, alerting, and immutable audit record. Break-glass does not authorize legal conclusions or unlogged export.

## Authorization matrix

| Principal | Read source data | Create finding | Change policy | Decide/override | Release external report |
|---|---:|---:|---:|---:|---:|
| TM / CS / RU | Scoped read only | Own findings | No | No | No |
| RG | Case-scoped approved fields | Draft report only | No | No | No |
| Analyst / Senior Analyst | Assigned case evidence | Human notes | No | Tier-limited decisions | No |
| Manager / Director/CCO | Authorized cases | Human decisions | Approve via controlled change process only | Tier/role-limited override | Approve per policy |
| Platform operator | No routine content access | No | No; deployment pipeline only | No | No |
| Legal/privacy reviewer | Assigned jurisdiction case | Review annotation | No | Legal review recommendation | Per delegated authority only |

## Data protection

Classify data as Public Regulatory Source, Internal Operational, Confidential Case, Restricted Personal/Financial, or Security Secret. Use TLS 1.2+ (prefer TLS 1.3 where supported) for service links and envelope encryption with managed keys for persisted sensitive data; exact cryptographic profiles and provider controls are implementation-stage choices. Separate key administration from data administration. Use tokenized identifiers in global metrics, field-level access for high-sensitivity content, approved regional key boundaries, and secret-manager-backed credentials. No secret, full communication body, or account number is written to standard logs.

## Network and application controls

Private service endpoints; ingress allowlists; egress allowlists for official regulatory sources; network segmentation between source connectors, agent pools, case stores, human workbench, and administration. Validate schema, content type, size, timestamp bounds, and replay IDs. Sanitize untrusted regulatory text and communication content before model/rule processing; treat embedded instructions as data, never executable authority. Apply output schema validation and policy checks before coordinator acceptance. Use dependency pinning, signed builds, code review, SBOM and vulnerability management in the eventual implementation pipeline.

## Privacy and jurisdiction controls

Capture purpose, source, jurisdiction, permitted use, and access basis as metadata. Minimize copied content; prefer references to source records. Regional cells prevent default cross-border raw-data replication. A jurisdiction policy engine blocks unapproved transfers and records the policy/version that permitted or denied a route. Privacy counsel validates data categories, access, transfers, notice, and retention for each country before deployment. India routing explicitly includes SEBI, RBI, and PMLA review where activity/entity scope applies; this design does not infer applicability from a customer location alone.

## Threats and mitigations

| Threat | Control |
|---|---|
| Prompt injection or malicious content in communications/regulatory pages | Treat content as untrusted data, isolate retrieval tools, allowlist sources, schema-validate outputs, no agent-side command execution. |
| Cross-case data leakage | Case-scoped authorization, regional queues, tenant/case partition checks, negative access tests at implementation time. |
| Forged/replayed agent message | mTLS identity, signed/validated envelope, nonce/event ID, expiry, idempotency, replay cache, audit. |
| Insider evidence alteration | Append-only ledger, content hashes, restricted key use, independent verification, dual control. |
| Unauthorized override or filing | Role/attribute check, MFA, reason, dual approval for configured critical actions, immutable decision event. |
| Ransomware/service compromise | Segmentation, immutable backups, key separation, recovery exercises, least privilege, monitored export. |
| Availability attack/queue flood | Rate limits, bounded queues, priority isolation, circuit breakers, back-pressure, ingress quotas. |

## Security observability and incident response

Emit authentication, authorization-denied, privilege elevation, key operation, policy decision, export, configuration change, and integrity-failure events to the D7 audit path. Security events are high-priority and cannot be suppressed by case scoring. Suspected compromise freezes affected credentials, isolates the connector/worker, preserves evidence, and routes to security incident response; compliance case processing marks affected coverage as degraded. See [failure modes](failure-modes.md) and [audit trail](../observability/audit-trail.md).

## Validation required before implementation

Threat-model review; data protection impact review where required; regulator/jurisdiction-specific counsel review; identity and key-management design; authorization test plan; cryptographic profile selection; incident response and disaster recovery review. No security audit or certification is claimed.
