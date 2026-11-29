# CS-10: Front-Running — Personal Trade Before Client Orders

**Scenario:** CS-10  | **Primary agents:** TM  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: trader personal-account trades occur 10–30 minutes before large client orders in the same securities; over three months 89% of personal trades are profitable with stated average return 2.3%.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM aligns employee and client order timestamps, security IDs, order-size context, and account ownership references; validates clocks, authorization, and the meaning of reported profitability.

Evidence set:

- **EV-CS-10-01:** employee personal-trade records with source timestamp (synthetic fixture reference; source hash populated in the message).
- **EV-CS-10-02:** client order management records and receipt times (synthetic fixture reference; source hash populated in the message).
- **EV-CS-10-03:** three-month performance calculation inputs and employee-account link (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-10-TM ALERT: TM → coordinator, 10–30 minute lead pattern and trade refs.
2. MSG-CS-10-QUERY: coordinator → TM requests clock-normalized chronology and 89%/2.3% calculation; TM returns method.
3. MSG-CS-10-RG UPDATE: coordinator → RG, restricted conduct packet.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-10-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-10",
    "correlationId": "CORR-CS-10",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-10-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "4029125f8bea33f73e744f2db99eeb23446586acedacfcf8beca30363abd5ef1",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Front-Running — Personal Trade Before Client Orders",
    "summary": "TM aligns employee and client order timestamps, security IDs, order-size context, and account ownership references; validates clocks, authorization, and the meaning of reported profitability.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-10-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-10/fixture-01",
        "sha256": "76ab8baf70590b7dfd767dca1a9e2c3e00d418e7b17b11bb7968c0d60ff11ded",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-10-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-10-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-10/fixture-02",
        "sha256": "a5b71edeb0b0129f8ccc74d02567975f7a86c9e65a922d22731b1d6e575fbbd5",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-10-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-10-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-10/fixture-03",
        "sha256": "485122b16fb2622b47a0e473baf8aa232f79208d737d6d3cd7ef47dcda786025",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-10-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 93,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 1.0,
        "A": 0.95,
        "E": 0.85,
        "D": 0.9,
        "G": 0.85
      },
      "uncertaintyCodes": [
        "MODEL_LIMITATION"
      ]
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
    "ruleVersion": "RULE-CS-10-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-10",
        "riskFactors": {
          "S": 100,
          "A": 95,
          "E": 85,
          "D": 90,
          "G": 85
        },
        "evidenceLabels": [
          "employee personal-trade records with source timestamp",
          "client order management records and receipt times",
          "three-month performance calculation inputs and employee-account link"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-10-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-10",
    "spanId": "SPAN-CS-10-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-10-01",
      "SRC-CS-10-02",
      "SRC-CS-10-03"
    ],
    "tags": {
      "scenario": "CS-10",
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

Risk factors are `S=100, A=95, E=85, D=90, G=85`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 93`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

Single-domain TM; no contradictory agent result. Alternative account attribution, investment mandate, and market movement explanations must be checked.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4 due sustained personal-before-client pattern. T3 conduct team preserves employee account and order data; HR/legal processes follow authorized controls. No automated employee sanction or trade restriction.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority possible client-order anticipation; time-sequenced evidence, performance calculation method, confidence 95, and unresolved authorization/causality.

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

Specific scenario event details: employee_trade.access; client_order.join; clock_quality.check; score/rule versions; T4 notification; case access restricted; RG draft version hashed.

## 9. Expected final outcome

Critical alert routed for conduct investigation; no finding of intent.

## 10. Regulatory and scope note

Assignment cites Investment Company Act Section 17(j), FINRA 5270. Applicability depends on product, person, firm, and trade facts; counsel confirms specific provisions.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-10, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
