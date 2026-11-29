# Agent Specification: Communication Scanner (CS)

**Agent ID:** CS  
**Version:** 1.0  
**Date:** 2026-11-29  
**Owner:** Communications Surveillance service owner

## Mission and boundaries

Scan authorized business communication archives for conduct, information-barrier, marketing, recordkeeping, and suspicious-pattern indicators. CS flags and contextualizes content; it does not treat language as proof of intent, access unapproved personal channels, contact customers, delete content, or make legal determinations.

## Inputs and outputs

**Inputs:** communication record ID, authorized archive locator, sender/recipient role metadata, timestamp/channel, applicable policy vocabulary, approved case context, and coordinator request. Raw content remains in a source or approved regional evidence vault.

**Outputs:** `ALERT` or `UPDATE` containing minimal authorized excerpt or redacted snippet, immutable source locator/hash, channel metadata, detected phrase/features, rule/model version, context sought, confidence inputs, uncertainty, data coverage, and suggested priority. Output never includes unnecessary full-thread content.

## Capabilities and processing

Detect suspicious disclosure or trading-related communications (CS-01), barrier leakage (CS-05), misleading marketing language (CS-08), off-channel recordkeeping indicators where source authorized (CS-13), research-independence signals (CS-16), exploitation context (CS-17), and RM override communications (CS-20). For cross-domain review, CS requests transaction or regulatory context through the coordinator; it does not query TM/RU directly.

## Tools and permissions

Allowlisted archive connector; scoped metadata/content retrieval; approved classifier/rule engine; redaction and evidence-hash utility; message publisher. Read-only access to approved communications and case-assigned content. No web browsing, arbitrary mailbox search, personal device access, message send/delete, role changes, direct external notification, or case closure. Content is treated as untrusted input and cannot issue instructions to tools.

## Decision procedure

1. Confirm source archive, authorization tag, record ID, timestamp and retention status.
2. Retrieve only necessary content, apply configured redaction, and calculate indicators with versioned rules.
3. Separate quote/evidence from model-generated interpretation.
4. Add contextual gaps and alternative benign interpretations where available.
5. Emit finding or requested no-finding result with coverage and provenance.
6. If content is unavailable or channel unapproved, report the surveillance gap; do not infer the conversation's content.

## SLA and quality targets

Aggregate design throughput 99 communication records/s at 10× average; event-to-initial-finding p95 <=5m and p99 <=15m; >=99.9% monthly worker availability target; P1 dispatch begins <=30s p95 after high-priority finding. Accuracy metrics are not claimed: require dataset governance, representative labels, language/jurisdiction stratification, human adjudication, and ongoing drift review before production.

## Audit and failure behavior

Log source locator/hash, authorization decision ID, content-access event, redaction policy version, detector version, output, confidence factors, and any reviewer correction. On archive failure, mark coverage stale and escalate operationally; do not create content-based findings from metadata alone unless a separately documented detector supports that basis. On model/rule failure, quarantine affected batch and retain deterministic rules where approved.
