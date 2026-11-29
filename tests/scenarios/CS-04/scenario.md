# CS-04: AML — Repeated Cash Deposits Across Branches

**Scenario:** CS-04  | **Primary agents:** TM  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: a commercial-banking client makes 23 cash deposits over 10 business days, each $8,500–$9,900, across seven branches; aggregate stated value is $214,000.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM joins deposits by verified customer/account relationship and rolling window. It checks that the source transaction ledger reconciles to the stated count and total; cash amount alone is not a finding of intent.

Evidence set:

- **EV-CS-04-01:** 23 deposit transaction references and ledger reconciliation (synthetic fixture reference; source hash populated in the message).
- **EV-CS-04-02:** branch/time metadata and customer/account identity match (synthetic fixture reference; source hash populated in the message).
- **EV-CS-04-03:** source-derived aggregation query version and window boundaries (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-04-TM ALERT: TM → coordinator, 23 deposits, 7 branches, 10-day window, $214,000 aggregate.
2. MSG-CS-04-QUERY: coordinator requests reconciliation; TM returns matched count/total and data coverage.
3. MSG-CS-04-RG UPDATE: coordinator → RG, AML review packet.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-04-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-04",
    "correlationId": "CORR-CS-04",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-04-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "168f341d3447659a0b83ceb9f4b4287cc17f6111fe3ef01ca765f00e7ddceeb9",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "AML — Repeated Cash Deposits Across Branches",
    "summary": "TM joins deposits by verified customer/account relationship and rolling window. It checks that the source transaction ledger reconciles to the stated count and total; cash amount alone is not a finding of intent.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-04-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-04/fixture-01",
        "sha256": "d4b21ac8b7ff6d5132e7d7b28f7123e5f9bb02d2da06bdeac6e9fba05762983b",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-04-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-04-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-04/fixture-02",
        "sha256": "8619fee475763408726a9f88fe84c897c2f73112939c63ccef212ea62788a01d",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-04-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-04-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-04/fixture-03",
        "sha256": "99838fba7645c7fe3cb66dfa41f551ee3d223d67f871876b35f3fdce089d2de4",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-04-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 91,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.95,
        "A": 0.9,
        "E": 0.9,
        "D": 0.9,
        "G": 0.85
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 90,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 1,
        "I": 1,
        "F": 1,
        "X": 0.5,
        "K": 1
      },
      "uncertaintyCodes": []
    },
    "ruleVersion": "RULE-CS-04-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-04",
        "riskFactors": {
          "S": 95,
          "A": 90,
          "E": 90,
          "D": 90,
          "G": 85
        },
        "evidenceLabels": [
          "23 deposit transaction references and ledger reconciliation",
          "branch/time metadata and customer/account identity match",
          "source-derived aggregation query version and window boundaries"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-04-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-04",
    "spanId": "SPAN-CS-04-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-04-01",
      "SRC-CS-04-02",
      "SRC-CS-04-03"
    ],
    "tags": {
      "scenario": "CS-04",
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

Evidence factors are `P/I/F/X/K = P=1.00, I=1.00, F=1.00, X=0.50, K=1.00`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 90`.

Risk factors are `S=95, A=90, E=90, D=90, G=85`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 91`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

No agent conflict. Validate customer identity resolution, cash aggregation, and any legitimate business explanation; missing branch data cannot be interpreted as evidence of evasion.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4 because repeated cross-branch activity and R=91. MLRO/AML investigation immediately reviews source facts and decides whether reporting obligations apply. TM does not file a SAR/STR or contact the customer.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority unusual cash activity; includes all transactions, aggregation method, identifiers, uncertainty, confidence 90, and MLRO decision point. The alert is not a finding of structuring or money laundering.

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

Specific scenario event details: deposit_event.accepted; identity_link.versioned; aggregation.completed; P1 assigned; MLRO package delivered; report draft and event hashes recorded.

## 9. Expected final outcome

Critical alert routed to AML/MLRO for investigation and reporting decision.

## 10. Regulatory and scope note

Assignment cites BSA, 31 CFR 1020.320 and FinCEN. Filing applicability/timing depends on covered entity and facts. India PMLA/RBI controls apply only if the relevant reporting entity/activity is within their scope.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-04, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
