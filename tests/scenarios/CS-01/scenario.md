# CS-01: Insider Trading — Pre-Announcement Accumulation

**Scenario:** CS-01  | **Primary agents:** TM + CS  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: a portfolio manager accumulates Company X shares over three weeks; internal email/calendar evidence places the PM at a private dinner with Company X’s CFO four weeks earlier; the company announces an acquisition two days after the last purchase and price rises 35%.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM finds an unusual position build and timing window; CS confirms the dinner record and checks whether the source is authentic. Temporal correlation is a red flag, not proof that material nonpublic information was received or used.

Evidence set:

- **EV-CS-01-01:** normalized trade/order event window and position-change ledger (synthetic fixture reference; source hash populated in the message).
- **EV-CS-01-02:** authorized email/calendar record locator and source hash (synthetic fixture reference; source hash populated in the message).
- **EV-CS-01-03:** corporate announcement timestamp and price series reference (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM + CS; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-01-TM ALERT: TM → coordinator, position accumulation features and trade evidence.
2. MSG-CS-01-CS RESPONSE: CS → coordinator, authenticated dinner/calendar evidence; no message proves information content.
3. MSG-CS-01-CTX QUERY/RESPONSE: coordinator requests issuer-event timeline from approved reference source; records result.
4. MSG-CS-01-RG UPDATE: coordinator → RG, immutable case snapshot for report draft.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-01-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-01",
    "correlationId": "CORR-CS-01",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-01-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "d9b986045f796c470e430bcc2c211f4091b1b041ebbf3f6d0d25f1ef4a575c36",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Insider Trading — Pre-Announcement Accumulation",
    "summary": "TM finds an unusual position build and timing window; CS confirms the dinner record and checks whether the source is authentic. Temporal correlation is a red flag, not proof that material nonpublic information was received or used.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-01-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-01/fixture-01",
        "sha256": "ae46a5f02b96555290e62d566beb899a7550cd6f45c669af5ed2af2fd41335a4",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-01-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-01-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-01/fixture-02",
        "sha256": "c33b92a858bda51d5067849096f1c8407a64838d145bd7d0fced6c0995285b13",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-01-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-01-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-01/fixture-03",
        "sha256": "773fa5bc28478cb9c457016a8b2cbc7b961fe4ffa89a036ba43d0570730eaf7b",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-01-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 90,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.95,
        "A": 0.9,
        "E": 0.9,
        "D": 0.8,
        "G": 0.9
      },
      "uncertaintyCodes": [
        "MODEL_LIMITATION"
      ]
    },
    "confidence": {
      "value": 86,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 0.9,
        "X": 0.5,
        "K": 1
      },
      "uncertaintyCodes": []
    },
    "ruleVersion": "RULE-CS-01-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-01",
        "riskFactors": {
          "S": 95,
          "A": 90,
          "E": 90,
          "D": 80,
          "G": 90
        },
        "evidenceLabels": [
          "normalized trade/order event window and position-change ledger",
          "authorized email/calendar record locator and source hash",
          "corporate announcement timestamp and price series reference"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-01-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-01",
    "spanId": "SPAN-CS-01-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-01-01",
      "SRC-CS-01-02",
      "SRC-CS-01-03"
    ],
    "tags": {
      "scenario": "CS-01",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=0.90, X=0.50, K=1.00`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 86`.

Risk factors are `S=95, A=90, E=90, D=80, G=90`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 90`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

TM and CS support temporal correlation, but neither establishes what was discussed at dinner. A possible benign public-information explanation remains unverified; record no factual conflict between agents and preserve the alternative hypothesis.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1 due R>=85. T4 owns oversight; T3 assigns securities counsel and investigations. Decision package includes trading timeline, linked communication references, information gaps, account authorization and source provenance. Any SAR or regulatory notification deadline/action is an applicability decision for authorized counsel/MLRO; no blanket 24-hour filing rule is assumed.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority suspected insider-trading indicator; summarize trade/communication chronology, confidence 86, evidence, alternative explanations, missing proof of information receipt, reviewers and next investigative steps. No legal conclusion; no automated filing.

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

Specific scenario event details: source_event.accepted; TM.feature_window.completed; CS.authorized_record.accessed; agent_message.persisted; consensus.no_direct_contradiction; priority.P1_assigned; escalation.T4_opened; RG.draft_created; all linked by case ID and evidence hashes.

## 9. Expected final outcome

Critical alert routed for urgent human investigation; report and audit chain retained. Assignment’s stated ‘SAR and regulatory notification within 24 hours’ is not treated as a verified universal deadline.

## 10. Regulatory and scope note

Assignment lists SEC Rule 10b-5 and FINRA Rule 2010 as candidate references. Validate entity/activity scope and any reporting duty with counsel; see the Document Error Report regarding an unsupported generic 24-hour SAR deadline.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-01, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
