# CS-06: Wash Trading — Cross-Account Matching

**Scenario:** CS-06  | **Primary agents:** TM  | **Priority:** P2 High  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: two accounts managed by different portfolio managers execute 34 matching thinly traded corporate-bond trades over two weeks; buyer/seller roles alternate, quantities/prices match within 2 basis points.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM detects paired executions using instrument, time, size, price and account relation rules. It validates whether executions were independent and whether identifiers are accurate.

Evidence set:

- **EV-CS-06-01:** 34 matched execution pair IDs and exchange timestamps (synthetic fixture reference; source hash populated in the message).
- **EV-CS-06-02:** pseudonymous account/manager relationship records (synthetic fixture reference; source hash populated in the message).
- **EV-CS-06-03:** instrument liquidity/reference data and detector parameters (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-06-TM ALERT: TM → coordinator with 34 pair IDs and alternating-side features.
2. MSG-CS-06-QUERY: coordinator → TM asks for deduplicated pair count; TM supplies sample and full evidence index.
3. MSG-CS-06-RG UPDATE: coordinator → RG.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-06-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-06",
    "correlationId": "CORR-CS-06",
    "causationId": null,
    "priority": "P2_HIGH",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-06-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "eed75a798d1d498123a05b06dedbf96e78002fde7cc47296a67e3e501f4d1d73",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Wash Trading — Cross-Account Matching",
    "summary": "TM detects paired executions using instrument, time, size, price and account relation rules. It validates whether executions were independent and whether identifiers are accurate.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-06-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-06/fixture-01",
        "sha256": "119d0babc94e74002e10960370c75ef718dfd822c1d51d2048912463ba0fc8d6",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-06-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-06-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-06/fixture-02",
        "sha256": "4ec3a547a3f41422ac5a06e9c7d05aba5df0cf7639345b274bf098a8564c4e3d",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-06-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-06-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-06/fixture-03",
        "sha256": "e5b54380a064f8c987189684c7722edcfde73585235812799c7e9434302a328b",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-06-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 71,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.75,
        "A": 0.8,
        "E": 0.7,
        "D": 0.6,
        "G": 0.55
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 95,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 0.9,
        "X": 1,
        "K": 0.95
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-06-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-06",
        "riskFactors": {
          "S": 75,
          "A": 80,
          "E": 70,
          "D": 60,
          "G": 55
        },
        "evidenceLabels": [
          "34 matched execution pair IDs and exchange timestamps",
          "pseudonymous account/manager relationship records",
          "instrument liquidity/reference data and detector parameters"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-06-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-06",
    "spanId": "SPAN-CS-06-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-06-01",
      "SRC-CS-06-02",
      "SRC-CS-06-03"
    ],
    "tags": {
      "scenario": "CS-06",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=0.90, X=1.00, K=0.95`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 95`.

Risk factors are `S=75, A=80, E=70, D=60, G=55`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 71`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

No other investigative agent is primary. Matching trades may reflect legitimate execution or data aggregation artifacts; reviewer verifies beneficial ownership and execution context.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P2/T3 because repeated matched activity has R=71. Market-surveillance manager reviews underlying account/ownership records; no collusion inference from manager labels alone.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

High-priority possible wash-trading pattern with 34 linked events, metric tolerances, confidence 95, data quality checks, and required ownership review.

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

Specific scenario event details: execution_events.joined; pair-dedup applied; TM.score.version recorded; P2/T3 routed; evidence index and RG report hash appended.

## 9. Expected final outcome

High alert for market surveillance; intent remains undetermined.

## 10. Regulatory and scope note

Assignment names CEA Section 4c(a), SEC Rule 10b-5, and FINRA Rule 5210 as candidate references; counsel validates applicability and current citations.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-06, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
