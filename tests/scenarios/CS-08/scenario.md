# CS-08: Misleading Marketing — Performance and Risk Claims

**Scenario:** CS-08  | **Primary agents:** CS  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: marketing materials sent to 3,400 prospects promise ‘guaranteed 12% annual returns’ and ‘zero risk of capital loss’ for a structured product with stated 40% capital-loss potential under stress scenarios.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

CS matches exact claims and campaign reach to approved product risk documents. It compares versions/dates; reviewer checks whether the cited stress-loss scenario is current and applicable.

Evidence set:

- **EV-CS-08-01:** campaign distribution/copy IDs and recipient count source (synthetic fixture reference; source hash populated in the message).
- **EV-CS-08-02:** product terms/risk disclosure and stress-scenario document version (synthetic fixture reference; source hash populated in the message).
- **EV-CS-08-03:** marketing approval workflow and distribution timestamps (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: CS; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-08-CS ALERT: CS → coordinator, exact claims, product ID, 3,400-recipient campaign.
2. MSG-CS-08-TM RESPONSE: TM confirms product reference and approved risk-data version; no account suitability inference.
3. MSG-CS-08-RG UPDATE: coordinator → RG, marketing review package.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-08-CS",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "CS",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-08",
    "correlationId": "CORR-CS-08",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-08-CS-01"
  },
  "authentication": {
    "principalId": "principal-CS",
    "authMethod": "MTLS",
    "credentialRef": "credref-cs-regional",
    "keyId": "key-cs-2026q4",
    "signature": "21e6dfd17fe47eec96f2cb831192f0e202ffa3a253801c1b5c64fdf93cc7ac25",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Misleading Marketing — Performance and Risk Claims",
    "summary": "CS matches exact claims and campaign reach to approved product risk documents. It compares versions/dates; reviewer checks whether the cited stress-loss scenario is current and applicable.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-08-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-08/fixture-01",
        "sha256": "9ef0cb6a74b531d76ee623dced6898dc48d33908f3711ffbfacbee7bf16ce9d9",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-08-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-08-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-08/fixture-02",
        "sha256": "d80dee41c26dc60b3913dff1be764d695e2143db490409438a25ce4b2ad3864f",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-08-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-08-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-08/fixture-03",
        "sha256": "d4103e4d0678a9abbfba2a6d99ab0796e9d00617c8c0e544a76ea1487dfc6b54",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-08-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 88,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.95,
        "A": 0.95,
        "E": 0.9,
        "D": 0.6,
        "G": 0.85
      },
      "uncertaintyCodes": [
        "MODEL_LIMITATION"
      ]
    },
    "confidence": {
      "value": 97,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 1,
        "X": 1,
        "K": 0.95
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-08-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-08",
        "riskFactors": {
          "S": 95,
          "A": 95,
          "E": 90,
          "D": 60,
          "G": 85
        },
        "evidenceLabels": [
          "campaign distribution/copy IDs and recipient count source",
          "product terms/risk disclosure and stress-scenario document version",
          "marketing approval workflow and distribution timestamps"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-08-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-08",
    "spanId": "SPAN-CS-08-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "CS-1.0.0",
    "sourceEventIds": [
      "SRC-CS-08-01",
      "SRC-CS-08-02",
      "SRC-CS-08-03"
    ],
    "tags": {
      "scenario": "CS-08",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=1.00, X=1.00, K=0.95`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 97`.

Risk factors are `S=95, A=95, E=90, D=60, G=85`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 88`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

CS claims conflict with supplied risk disclosure; validate whether documents refer to the same product/version. Until reconciled, preserve both and route as high impact.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4 due broad distribution and material risk representation. T3 marketing compliance pauses further distribution only through authorized campaign controls; T4 approves corrective communication after legal review.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority potentially misleading claim; exact quote, source versions, audience reach, confidence 97, and open issue whether disclosure matches offering.

RG generates from an immutable case snapshot and references the evidence index. A designated human approves any external distribution or operational action.

## 8. Audit entries

Illustrative ordered events:

| Order | Event | Required linked fields |
|---:|---|---|
| 1 | Source event accepted / fixture provenance recorded | sourceEventId, source hash, event time, ingest time, region |
| 2 | CS.finding persisted | agent version, message ID, rule version, evidence IDs |
| 3 | Agent message accepted and routed | sender/recipient, schema version, priority, idempotency key, trace ID |
| 4 | MDEC confidence/risk and conflict disposition recorded | score inputs, algorithm version, evidence set, conflict code or N/A rationale |
| 5 | Escalation/disposition recorded | tier, trigger, owner, SLA deadline, or suppression reason |
| 6 | RG report draft created | case snapshot version, report hash, audience and approval state |

Specific scenario event details: campaign_copy.ingested; CS.claim_match; product_version.linked; P1/T4 route; campaign control action by human recorded; RG draft hash.

## 9. Expected final outcome

Critical alert and human review; no automated determination that every recipient relied on the statement.

## 10. Regulatory and scope note

SEC adviser marketing guide explains scope/requirements for covered registered advisers; FCA COBS 4.2.1 requires covered communications to be fair, clear and not misleading. Applicability depends on firm/product/communication. Sources: [SEC guide](https://www.sec.gov/resources-small-businesses/small-business-compliance-guides/investment-adviser-marketing), [FCA COBS 4.2](https://handbook.fca.org.uk/handbook/cobs4/2).

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-08, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
