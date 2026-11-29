# CS-07: Regulatory Change — Margin Requirement Impact

**Scenario:** CS-07  | **Primary agents:** RU  | **Priority:** P3 Medium  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture states an SEC final rule raises initial margin for uncleared swaps by 25%, effective in 120 days, and changes variation-margin methodology. This is treated as a test fixture until RU verifies an actual official publication; no such rule is asserted here.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

RU fetches the cited official publication from its allowlist. In this trace the fixture payload lacks a verifiable SEC document identifier, so RU records it as unverified and does not change control configuration.

Evidence set:

- **EV-CS-07-01:** assignment fixture reference (explicitly not regulatory evidence) (synthetic fixture reference; source hash populated in the message).
- **EV-CS-07-02:** RU allowlist lookup result and source-access timestamp (synthetic fixture reference; source hash populated in the message).
- **EV-CS-07-03:** internal margin process/control inventory version (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: RU; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-07-RU UPDATE: RU → coordinator, candidate update, source validation state UNVERIFIED.
2. MSG-CS-07-QUERY: coordinator → RU requests official URL/document ID; RU returns unavailable in fixture.
3. MSG-CS-07-RG UPDATE: coordinator → RG for a medium-priority impact-review note.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-07-RU",
    "messageType": "UPDATE",
    "schemaVersion": "1.0.0",
    "sender": "RU",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-07",
    "correlationId": "CORR-CS-07",
    "causationId": null,
    "priority": "P3_MEDIUM",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-07-RU-01"
  },
  "authentication": {
    "principalId": "principal-RU",
    "authMethod": "MTLS",
    "credentialRef": "credref-ru-regional",
    "keyId": "key-ru-2026q4",
    "signature": "70524e727e0c574e103f0987f7e69b3fe6249d8ba5a976ccc4c5a52b384e71d0",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Regulatory Change — Margin Requirement Impact",
    "summary": "RU fetches the cited official publication from its allowlist. In this trace the fixture payload lacks a verifiable SEC document identifier, so RU records it as unverified and does not change control configuration.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-07-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-07/fixture-01",
        "sha256": "2446cbd9a8fa57e9fd5b9c52bac5c80176da13dd5d2e9a9c66a74e4085581f6f",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-07-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-07-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-07/fixture-02",
        "sha256": "fc2eb0657d99aca840f6b5c65664e198294dafe1bd5cf917f5f92287f3469043",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-07-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-07-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-07/fixture-03",
        "sha256": "24b0ebb0cd76fcb049cc98d0f5fcf6cb3ac8b87ea4ce06414079fe41523b194e",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-07-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 55,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.7,
        "A": 0.6,
        "E": 0.4,
        "D": 0.3,
        "G": 0.6
      },
      "uncertaintyCodes": [
        "UNVERIFIED_REGULATORY_SOURCE"
      ]
    },
    "confidence": {
      "value": 95,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 1,
        "I": 1,
        "F": 0.75,
        "X": 1,
        "K": 1
      },
      "uncertaintyCodes": []
    },
    "ruleVersion": "RULE-CS-07-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-07",
        "riskFactors": {
          "S": 70,
          "A": 60,
          "E": 40,
          "D": 30,
          "G": 60
        },
        "evidenceLabels": [
          "assignment fixture reference (explicitly not regulatory evidence)",
          "RU allowlist lookup result and source-access timestamp",
          "internal margin process/control inventory version"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-07-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-07",
    "spanId": "SPAN-CS-07-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "RU-1.0.0",
    "sourceEventIds": [
      "SRC-CS-07-01",
      "SRC-CS-07-02",
      "SRC-CS-07-03"
    ],
    "tags": {
      "scenario": "CS-07",
      "fixture": "true"
    },
    "deadlineAt": "2026-11-29T09:16:00Z",
    "supersedesCaseVersion": null
  },
  "response": {
    "required": true,
    "status": "PENDING",
    "acknowledgedMessageId": null,
    "respondBy": "2026-11-29T09:02:00Z",
    "reasonCode": null
  }
}
```

## 4. Confidence and risk calculation

Evidence factors are `P/I/F/X/K = P=1.00, I=1.00, F=0.75, X=1.00, K=1.00`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 95`.

Risk factors are `S=70, A=60, E=40, D=30, G=60`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 55`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

No agent disagreement; conflict is source authenticity/version uncertainty. RU cannot treat an assignment narrative as official rule text.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P3/T2 due potential impact and unverified official source. Regulatory Affairs verifies source and scope within four-hour target. No policy activation until approved.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Medium-priority candidate change with claimed 25%/120-day parameters clearly labeled assignment-provided and unverified; affected processes listed as candidates only.

RG generates from an immutable case snapshot and references the evidence index. A designated human approves any external distribution or operational action.

## 8. Audit entries

Illustrative ordered events:

| Order | Event | Required linked fields |
|---:|---|---|
| 1 | Source event accepted / fixture provenance recorded | sourceEventId, source hash, event time, ingest time, region |
| 2 | RU.finding persisted | agent version, message ID, rule version, evidence IDs |
| 3 | Agent message accepted and routed | sender/recipient, schema version, priority, idempotency key, trace ID |
| 4 | MDEC confidence/risk and conflict disposition recorded | score inputs, algorithm version, evidence set, conflict code or N/A rationale |
| 5 | Escalation/disposition recorded | tier, trigger, owner, SLA deadline, or suppression reason |
| 6 | RG report draft created | case snapshot version, report hash, audience and approval state |

Specific scenario event details: RU.source_fetch_attempt; source_status.UNVERIFIED; candidate_change.created; control_catalog.read; P3/T2 review; report limitation appended.

## 9. Expected final outcome

Impact-assessment work item; no actual SEC rule change is claimed and no configuration is changed.

## 10. Regulatory and scope note

Authoritative source is the SEC rule/publication itself; until RU records the official source and current text, this scenario's asserted parameters remain unverified.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-07, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
