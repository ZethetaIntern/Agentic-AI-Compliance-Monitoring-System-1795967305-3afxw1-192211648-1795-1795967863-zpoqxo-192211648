# CS-14: Late Trading — Mutual Fund Order Timestamp Mismatch

**Scenario:** CS-14  | **Primary agents:** TM  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: 14 purchase orders show 4:00:00 PM ET in a displayed field but system entry timestamps between 4:12 and 4:23 PM ET; all receive same-day pricing.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM compares immutable client receipt, intermediary receipt, OMS-entry, pricing cutoff, time-zone and NAV assignment records. A display timestamp alone does not determine which legally operative receipt time applies.

Evidence set:

- **EV-CS-14-01:** 14 order records with raw and normalized timestamps (synthetic fixture reference; source hash populated in the message).
- **EV-CS-14-02:** pricing cutoff configuration and NAV assignment records (synthetic fixture reference; source hash populated in the message).
- **EV-CS-14-03:** clock synchronization, event-source and intermediary timestamp provenance (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-14-TM ALERT: TM → coordinator, 14 orders with timestamp mismatch and same-day price assignment.
2. MSG-CS-14-QUERY: coordinator requests source-clock comparison; TM returns field provenance and uncertainty.
3. MSG-CS-14-RG UPDATE: coordinator → RG, urgent fund-operations package.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-14-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-14",
    "correlationId": "CORR-CS-14",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-14-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "2601cae57907449d26db3c7e260b74a4e7062e44a28c906b107baaf21ca8ab5c",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Late Trading — Mutual Fund Order Timestamp Mismatch",
    "summary": "TM compares immutable client receipt, intermediary receipt, OMS-entry, pricing cutoff, time-zone and NAV assignment records. A display timestamp alone does not determine which legally operative receipt time applies.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-14-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-14/fixture-01",
        "sha256": "3ae18c1bcc989fa5028fe174e6b3789d88bacd69b76cde7c7a61926c14f26637",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-14-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-14-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-14/fixture-02",
        "sha256": "f915191781278ae421b319de193394f47ffd41dd5740f15caaeb0a3a0e829cad",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-14-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-14-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-14/fixture-03",
        "sha256": "40e45d6cb7aa09d79d107c3c6f17b24e2ffb1cc50f7dbd34594d185f926b86bb",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-14-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 94,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 1.0,
        "A": 0.95,
        "E": 0.9,
        "D": 0.85,
        "G": 0.9
      },
      "uncertaintyCodes": [
        "MODEL_LIMITATION"
      ]
    },
    "confidence": {
      "value": 87,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 1,
        "X": 0.5,
        "K": 0.9
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-14-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-14",
        "riskFactors": {
          "S": 100,
          "A": 95,
          "E": 90,
          "D": 85,
          "G": 90
        },
        "evidenceLabels": [
          "14 order records with raw and normalized timestamps",
          "pricing cutoff configuration and NAV assignment records",
          "clock synchronization, event-source and intermediary timestamp provenance"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-14-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-14",
    "spanId": "SPAN-CS-14-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-14-01",
      "SRC-CS-14-02",
      "SRC-CS-14-03"
    ],
    "tags": {
      "scenario": "CS-14",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=1.00, X=0.50, K=0.90`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 87`.

Risk factors are `S=100, A=95, E=90, D=85, G=90`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 94`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

The apparent 4:00 timestamp and later system entry conflict. Preserve both; reconcile against trusted receipt channels and the fund's approved pricing policy before concluding late trading.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4 due possible pricing integrity issue. Fund operations and counsel review immediately; any pricing correction/customer action requires authorized decision.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority timestamp/pricing inconsistency; 14 records, field semantics, clock confidence 87, and unresolved operative receipt time.

RG generates from an immutable case snapshot and references the evidence index. A designated human approves any external distribution or operational action.

## 8. Audit entries

Illustrative ordered events:

| Order | Event | Required linked fields |
|---:|---|---|
| 1 | Source event accepted / fixture provenance recorded | sourceEventId, source hash, event time, ingest time, region |
| 2 | TM.finding persisted | agent version, message ID, rule version, evidence IDs |
| 3 | Agent message accepted and routed | sender/recipient, schema version, priority, idempotency key, trace ID |
| 4 | MDEC confidence/risk and conflict disposition recorded | score inputs, algorithm version, evidence set, conflict code or N/A rationale |
| 5 | Escalation/disposition recorded | tier, trigger, owner, SLA deadline, or suppression reason |
| 6 | RG report draft created | case snapshot version, report hash, audience and approval state |

Specific scenario event details: orders.ingested; time_zone.normalized; cutoff.version; discrepancy.detected; P1/T4; human determination; report snapshot hash.

## 9. Expected final outcome

Critical alert for investigation; no assertion that late trading is established.

## 10. Regulatory and scope note

Assignment cites Investment Company Act Section 22(c) and Rule 22c-1; applicability and operative pricing details require fund counsel validation.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-14, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
