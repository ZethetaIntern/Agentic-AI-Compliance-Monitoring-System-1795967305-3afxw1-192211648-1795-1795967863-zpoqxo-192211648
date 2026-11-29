# Audit Trail and Tamper Evidence

**Deliverable:** D7 — auditability  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Design specification

## Required audit sequence

For each case, retain an ordered, attributable record of source-event receipt, evidence reference and digest, agent/version and rule/model version, message send/receipt/retry, confidence components, conflict classification and resolution, escalation trigger and SLA, human decision and authority, report snapshot/version, and final disposition. A no-alert/suppression result (including CS-18) is an explicit decision record with positive supporting evidence and checks performed. A missing event is not silently interpreted as a negative result.

## Integrity construction

For each independently ordered partition, canonicalize the structured event with a documented canonical JSON procedure, then calculate:

`H_i = SHA-256(domain || partition_id || sequence_i || H_(i-1) || canonical_event_bytes)`

The first event uses a fixed, versioned genesis value. The domain string and algorithm identifier prevent ambiguous reuse. Reject duplicate or out-of-order sequence numbers; preserve original event bytes or a lossless canonical representation. Periodically sign a checkpoint containing partition, sequence range, terminal hash, timestamp, schema/canonicalization versions, and signing-key ID. Store signed checkpoints in separately administered immutable storage. Protect signing keys in a managed HSM/KMS boundary; rotation records link old and new key IDs without rewriting prior events.

Hash chaining detects modification, deletion within a chain, insertion, and reordering when compared with a trusted checkpoint. It does not by itself prove the truth of an event or prevent an authorized operator from rewriting an unanchored tail. Independent checkpointing, access separation, clock controls, and evidence-source provenance are required.

## Verification and exceptions

1. Verify signature and key status for each checkpoint.
2. Recompute every event hash and sequence link from the selected checkpoint range.
3. Compare range boundaries and terminal hash with independent checkpoint storage.
4. Emit a Security Events record for mismatch, missing range, key issue, or unavailable verifier.
5. Preserve the affected range, isolate write credentials, and route an integrity incident to authorized security and compliance reviewers.

Verification cadence is a proposed operational parameter: continuous validation on ingest plus a scheduled full-range verification at least daily, with monitored lag and a recovery drill before production approval. This is a design target, not evidence of a completed drill.

## Human and agent attribution

Agent events identify immutable workload identity, agent ID, deployed version, and permission context. Human decisions identify authenticated person, role, authorization policy version, timestamp, rationale/reason code, evidence snapshot, and whether the decision overrides an agent recommendation. Overrides append a new event and never edit the earlier recommendation. External reports reference a frozen evidence index and report digest.

## Privacy, legal holds, and limitations

Keep sensitive content in a separately controlled evidence repository; the audit log records a stable reference and digest. Apply retention by jurisdiction and record class under [retention policy](retention-policy.md). A legal hold suspends eligible deletion and is itself auditable. Hashes establish integrity linkage, not regulatory compliance, evidentiary admissibility, or factual correctness; those require governance and legal review.
