# CS-16: Research Independence — Rating Change Before Offering

**Scenario:** CS-16  | **Primary agents:** CS + TM  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: analyst changes a company rating from sell to buy three days before an investment-banking secondary offering; emails show two meetings with the IB team that week.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

CS correlates communications and calendar records with rating workflow; TM verifies relevant security/offer timeline. Timing suggests a conflict indicator, not proof the rating was improperly influenced.

Evidence set:

- **EV-CS-16-01:** rating-change audit log and approval chain (synthetic fixture reference; source hash populated in the message).
- **EV-CS-16-02:** authorized email/calendar records and meeting metadata (synthetic fixture reference; source hash populated in the message).
- **EV-CS-16-03:** offering launch chronology and relevant issuer identifier (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: CS + TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-16-CS ALERT: CS → coordinator, message/meeting references and rating change.
2. MSG-CS-16-TM RESPONSE: TM → coordinator, security/offering timeline and trading context where available.
3. MSG-CS-16-RG UPDATE: coordinator → RG, restricted research-independence packet.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-16-CS",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "CS",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-16",
    "correlationId": "CORR-CS-16",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-16-CS-01"
  },
  "authentication": {
    "principalId": "principal-CS",
    "authMethod": "MTLS",
    "credentialRef": "credref-cs-regional",
    "keyId": "key-cs-2026q4",
    "signature": "8b49d29f974443aeddcf5b30eff188aa2c92b84eb6de6cbc77b5a5df8df2af7c",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Research Independence — Rating Change Before Offering",
    "summary": "CS correlates communications and calendar records with rating workflow; TM verifies relevant security/offer timeline. Timing suggests a conflict indicator, not proof the rating was improperly influenced.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-16-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-16/fixture-01",
        "sha256": "845cbf440d247fdb4a473e04f2b7e218ab2564325cf2178e216b01b199ec5e97",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-16-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-16-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-16/fixture-02",
        "sha256": "2333aa79ccd2f7c02ee67538d8aa75968506c11dcd0beaf07d0330aef5387ecc",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-16-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-16-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-16/fixture-03",
        "sha256": "c0526555d6089ad4a7fde3ef326638773497af4a9eaec545f957c0fe73f47270",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-16-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 91,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 1.0,
        "A": 0.95,
        "E": 0.8,
        "D": 0.8,
        "G": 0.95
      },
      "uncertaintyCodes": [
        "MODEL_LIMITATION"
      ]
    },
    "confidence": {
      "value": 84,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 0.9,
        "X": 0.5,
        "K": 0.8
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-16-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-16",
        "riskFactors": {
          "S": 100,
          "A": 95,
          "E": 80,
          "D": 80,
          "G": 95
        },
        "evidenceLabels": [
          "rating-change audit log and approval chain",
          "authorized email/calendar records and meeting metadata",
          "offering launch chronology and relevant issuer identifier"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-16-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-16",
    "spanId": "SPAN-CS-16-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "CS-1.0.0",
    "sourceEventIds": [
      "SRC-CS-16-01",
      "SRC-CS-16-02",
      "SRC-CS-16-03"
    ],
    "tags": {
      "scenario": "CS-16",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=0.90, X=0.50, K=0.80`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 84`.

Risk factors are `S=100, A=95, E=80, D=80, G=95`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 91`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

Communications establish contact/timing but not content or influence. Preserve independent research rationale and analyst records; reviewer tests for alternative explanation.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4 due rating/offer proximity and information-barrier risk. T3 research compliance/legal reviews restricted records; no automatic rating reversal or employee finding.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority possible research-independence conflict with chronology, evidence access controls, confidence 84, and missing causal evidence.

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

Specific scenario event details: rating_change.logged; comms.accessed; issuer_event.linked; P1/T4; restricted reviewers; RG report hash.

## 9. Expected final outcome

Critical alert for independent review; no conclusion of improper influence.

## 10. Regulatory and scope note

Assignment cites SEC Regulation AC and FINRA Rule 2241. Counsel validates applicability and exact rule provisions to the firm and research product.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-16, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
