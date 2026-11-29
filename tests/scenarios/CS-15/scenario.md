# CS-15: Best Execution — Order Routing Concentration

**Scenario:** CS-15  | **Primary agents:** TM  | **Priority:** P2 High  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: 90 days of equity routing data show 78% of marketable orders to one payment-for-order-flow venue while three other venues reportedly offered better prices by $0.005–$0.015/share.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM stratifies comparable order flow and independently recomputes venue price comparisons, fill probability, latency, order size and execution quality. A raw price difference alone may not establish best-execution failure.

Evidence set:

- **EV-CS-15-01:** 90-day order, route and execution records (synthetic fixture reference; source hash populated in the message).
- **EV-CS-15-02:** venue quote/NBBO snapshots aligned to decision times (synthetic fixture reference; source hash populated in the message).
- **EV-CS-15-03:** routing policy, payment and venue availability metadata (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-15-TM ALERT: TM → coordinator with 78% concentration and comparison-window refs.
2. MSG-CS-15-QUERY: coordinator requests normalized venue comparison, fill/latency controls; TM supplies method.
3. MSG-CS-15-RG UPDATE: coordinator → RG.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-15-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-15",
    "correlationId": "CORR-CS-15",
    "causationId": null,
    "priority": "P2_HIGH",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-15-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "d7285d97bb97f977a593478eff860d7661246d15a7ed9861f1bf80479e495fc6",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Best Execution — Order Routing Concentration",
    "summary": "TM stratifies comparable order flow and independently recomputes venue price comparisons, fill probability, latency, order size and execution quality. A raw price difference alone may not establish best-execution failure.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-15-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-15/fixture-01",
        "sha256": "2137e2de6757d80db51a4bf52610c27c9706cba3a9dcd948fbc67f90bf69a776",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-15-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-15-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-15/fixture-02",
        "sha256": "9573fa45d5f3890e2dd3c8ec002d7afd5ef680898ca1eba1f952ddabdea54f4b",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-15-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-15-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-15/fixture-03",
        "sha256": "b56ed3478237bc36dc9a95aeae301ff25988c3a2a10df182c9250142ece2dcc4",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-15-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 77,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.8,
        "A": 0.75,
        "E": 0.75,
        "D": 0.8,
        "G": 0.7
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
        "K": 0.9
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-15-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-15",
        "riskFactors": {
          "S": 80,
          "A": 75,
          "E": 75,
          "D": 80,
          "G": 70
        },
        "evidenceLabels": [
          "90-day order, route and execution records",
          "venue quote/NBBO snapshots aligned to decision times",
          "routing policy, payment and venue availability metadata"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-15-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-15",
    "spanId": "SPAN-CS-15-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-15-01",
      "SRC-CS-15-02",
      "SRC-CS-15-03"
    ],
    "tags": {
      "scenario": "CS-15",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=0.90, X=1.00, K=0.90`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 95`.

Risk factors are `S=80, A=75, E=75, D=80, G=70`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 77`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

Assignment comparison is a candidate finding. Validate executable quotes, order characteristics, fees, fill likelihood and venue outages; do not equate hindsight price with attainable execution.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P2/T3 due systematic 90-day pattern and potential broad customer impact. Trading compliance reviews methodology and routing incentives; customer remediation requires separate decision.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

High-priority execution-quality concern with population, methodology, controls, confidence 95 and missing counterfactual caveats.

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

Specific scenario event details: route_event.sampled; benchmark.snapshot.linked; comparator.version; calculation reproducible; P2/T3; report generated and reviewed.

## 9. Expected final outcome

High alert for best-execution review; no violation conclusion from routing share alone.

## 10. Regulatory and scope note

Assignment lists SEC Rule 606, FINRA Rule 5310 and MiFID II. They address distinct obligations; legal confirms firm, market and client scope.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-15, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
