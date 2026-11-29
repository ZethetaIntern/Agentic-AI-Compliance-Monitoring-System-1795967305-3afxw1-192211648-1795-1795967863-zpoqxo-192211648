# CS-05: Information Barrier — Confidential M&A Communication

**Scenario:** CS-05  | **Primary agents:** CS  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: an investment banker on a confidential M&A deal messages a research colleague: ‘Don’t cover TechCorp next week, trust me.’ Research publication is subsequently delayed.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

CS links the message to a restricted deal roster and publication workflow. It detects possible information-barrier interference; exact information content, authorization, and causal impact require investigation.

Evidence set:

- **EV-CS-05-01:** authorized message and participant role references (synthetic fixture reference; source hash populated in the message).
- **EV-CS-05-02:** restricted-deal access roster version and confidentiality status (synthetic fixture reference; source hash populated in the message).
- **EV-CS-05-03:** research publication workflow timestamps and change log (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: CS; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-05-CS ALERT: CS → coordinator with message locator, sender/recipient roles, and deal-case link.
2. MSG-CS-05-QUERY: coordinator → CS, verify source/authenticity and barrier policy version.
3. MSG-CS-05-RG UPDATE: coordinator → RG with restricted-access case snapshot.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-05-CS",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "CS",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-05",
    "correlationId": "CORR-CS-05",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-05-CS-01"
  },
  "authentication": {
    "principalId": "principal-CS",
    "authMethod": "MTLS",
    "credentialRef": "credref-cs-regional",
    "keyId": "key-cs-2026q4",
    "signature": "64a34e4fa866ba3d89a6c9f1ed15a048ce0d9507706d994ed7bed044b61abf96",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Information Barrier — Confidential M&A Communication",
    "summary": "CS links the message to a restricted deal roster and publication workflow. It detects possible information-barrier interference; exact information content, authorization, and causal impact require investigation.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-05-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-05/fixture-01",
        "sha256": "4ff1dc0f8b3b6676b9e811f8257154b38122040371b013ceb5582179c95ef1f9",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-05-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-05-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-05/fixture-02",
        "sha256": "229af1363594a7101447d6cee7e939a6c5d141fd1a7aebd3df90727d71ffe6b6",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-05-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-05-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-05/fixture-03",
        "sha256": "1e4289873aea02a092c2e9106194234c51119a3baf6467b656c8b4c327d7835c",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-05-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 87,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 1.0,
        "A": 0.9,
        "E": 0.8,
        "D": 0.6,
        "G": 0.9
      },
      "uncertaintyCodes": [
        "MODEL_LIMITATION"
      ]
    },
    "confidence": {
      "value": 88,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 1,
        "X": 0.5,
        "K": 1
      },
      "uncertaintyCodes": []
    },
    "ruleVersion": "RULE-CS-05-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-05",
        "riskFactors": {
          "S": 100,
          "A": 90,
          "E": 80,
          "D": 60,
          "G": 90
        },
        "evidenceLabels": [
          "authorized message and participant role references",
          "restricted-deal access roster version and confidentiality status",
          "research publication workflow timestamps and change log"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-05-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-05",
    "spanId": "SPAN-CS-05-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "CS-1.0.0",
    "sourceEventIds": [
      "SRC-CS-05-01",
      "SRC-CS-05-02",
      "SRC-CS-05-03"
    ],
    "tags": {
      "scenario": "CS-05",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=1.00, X=0.50, K=1.00`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 88`.

Risk factors are `S=100, A=90, E=80, D=60, G=90`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 87`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

Single-domain CS. Delayed publication could have another cause; correlation is preserved without asserting the message caused the delay. Restrict evidence access due deal confidentiality.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4 due restricted deal information and direct intervention indicator. T3 legal/compliance preserves relevant records and interviews through approved process; no report is distributed to front office.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority possible information-barrier breach; exact quote limited to authorized reviewers, role/context timeline, confidence 89, causal uncertainty and preservation steps.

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

Specific scenario event details: restricted_message.accessed; confidentiality_label.checked; CS.rule_match; P1 route; restricted reviewer list applied; RG report permissions stamped.

## 9. Expected final outcome

Critical alert for restricted legal/compliance review; no legal violation determination.

## 10. Regulatory and scope note

Assignment cites SEC Exchange Act Section 15(g), FINRA Rule 5280 and MiFID II. Applicability and citation fit are counsel-validation items, not conclusions in this trace-through.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-05, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
