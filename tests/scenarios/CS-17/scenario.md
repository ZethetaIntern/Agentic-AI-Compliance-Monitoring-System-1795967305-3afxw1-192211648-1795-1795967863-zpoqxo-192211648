# CS-17: Elder Financial Exploitation Indicators

**Scenario:** CS-17  | **Primary agents:** TM + CS  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: an 84-year-old client's account has 47 trades in a month versus a historical average of two/month over five years; a new power of attorney was filed six weeks ago; account value declined 22%; communications show the POA holder directed all trades.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM identifies change from this client’s baseline and account decline; CS links authorized communications to the POA instruction. Age is not treated as incapacity and the POA is not presumed abusive.

Evidence set:

- **EV-CS-17-01:** five-year client-specific trade baseline and current 47-trade month (synthetic fixture reference; source hash populated in the message).
- **EV-CS-17-02:** account-value series and valuation method (synthetic fixture reference; source hash populated in the message).
- **EV-CS-17-03:** POA filing record, authorized status, and relevant communication locators (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM + CS; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-17-TM ALERT: TM → coordinator, baseline deviation and 22% decline.
2. MSG-CS-17-CS RESPONSE: CS → coordinator, authorized communication and POA context.
3. MSG-CS-17-RG UPDATE: coordinator → RG, restricted client-protection package.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-17-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-17",
    "correlationId": "CORR-CS-17",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-17-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "bbfe3f8c5dbefadd9b648a47c68cd86d97878c45d2932f75553cd7a8161007d9",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Elder Financial Exploitation Indicators",
    "summary": "TM identifies change from this client’s baseline and account decline; CS links authorized communications to the POA instruction. Age is not treated as incapacity and the POA is not presumed abusive.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-17-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-17/fixture-01",
        "sha256": "0b698109b1d05be7391afaf2beef58922d4177fa407f949ee26de2f571a7bf01",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-17-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-17-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-17/fixture-02",
        "sha256": "bf76825ce319853c47cc855b953b7a951e129e5335974ff318d79746c0d65dfa",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-17-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-17-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-17/fixture-03",
        "sha256": "d5f6618f83e350fbd385213b81e71a7f4f55ea597a67ba971ab801b4e97dc355",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-17-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 89,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 1.0,
        "A": 0.9,
        "E": 0.75,
        "D": 0.9,
        "G": 0.8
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
    "ruleVersion": "RULE-CS-17-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-17",
        "riskFactors": {
          "S": 100,
          "A": 90,
          "E": 75,
          "D": 90,
          "G": 80
        },
        "evidenceLabels": [
          "five-year client-specific trade baseline and current 47-trade month",
          "account-value series and valuation method",
          "POA filing record, authorized status, and relevant communication locators"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-17-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-17",
    "spanId": "SPAN-CS-17-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-17-01",
      "SRC-CS-17-02",
      "SRC-CS-17-03"
    ],
    "tags": {
      "scenario": "CS-17",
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

Risk factors are `S=100, A=90, E=75, D=90, G=80`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 89`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

Potentially legitimate portfolio transition remains possible. Verify authority scope, client wishes and transaction purpose through approved safeguarding process; avoid age-based assumptions.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4 due sharp activity change and vulnerable-client concern. T3 specialist conducts timely welfare/authority review. Contact, hold or POA restrictions only through authorized policy and legal review.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority unusual activity concern; individualized baseline, evidence, confidence 87, alternate explanations, and protective review steps.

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

Specific scenario event details: trade_deviation.calculated; POA.authority.lookup; comms.access.logged; P1/T4; human safeguarding decision; report access restricted.

## 9. Expected final outcome

Critical human review; no automated allegation or account restriction.

## 10. Regulatory and scope note

Assignment cites FINRA Rules 2165/4512 and SEC Senior Safe Act. These have specific scope and eligibility conditions; counsel validates before operational use.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-17, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
