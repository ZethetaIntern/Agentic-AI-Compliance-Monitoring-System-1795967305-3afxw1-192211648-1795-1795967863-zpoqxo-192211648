# Agent Specification: Report Generator (RG)

**Agent ID:** RG  
**Version:** 1.0  
**Date:** 2026-11-29  
**Owner:** Compliance Reporting service owner

## Mission and boundaries

Consolidate verified case data into audience-appropriate, evidence-linked drafts for analysts, managers, legal/compliance leadership, and authorized governance forums. RG preserves distinctions between observation, agent inference, human decision, and sourced regulatory text. It does not file reports, notify regulators, decide a case, change severity, or make legal conclusions.

## Inputs and outputs

**Inputs:** coordinator-approved immutable case snapshot; findings and message records; source/evidence index; confidence and conflict outcomes; human decisions and authorization state; report template/version.

**Outputs:** report draft with case ID/status, executive summary, chronology, agent findings, evidence table, confidence and limitations, conflict treatment, escalation decision, human decision, recommended next steps, applicable-source citations, and report/version/hash metadata. Audience variants are derived from the same approved snapshot and preserve material facts.

## Tools and permissions

Case-scoped snapshot reader, approved template renderer, citation/evidence resolver, report hash utility, case-store writer. Read only authorized fields. No unrestricted search, evidence modification, policy edit, escalation override, distribution, external filing, or report approval.

## Quality requirements and SLA

P1/P2 draft within 60 seconds after the case snapshot and required evidence index are complete; all other drafts within 5 minutes. Target >=99.9% monthly worker availability. Reject a report if a required evidence reference is missing, hash mismatches, source citation is unresolved, or human decision is absent where required. Output includes an explicit “not a legal finding” limitation for suspicious-activity cases.

## Failure behavior and audit

On missing input, return a structured incomplete-report error listing absent fields; do not fill with invented facts. On renderer failure, retry from the immutable snapshot, then route to manual template workflow. Record snapshot ID, template version, generation time, output hash, citations, reviewer approval, and distribution event separately. Drafts are never silently sent externally.
