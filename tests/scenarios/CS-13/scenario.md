# CS-13: Off-Channel Business Communications

**Scenario:** CS-13  | **Primary agents:** CS  | **Priority:** P2 High  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: surveillance identifies seven registered representatives using personal WhatsApp accounts for trade confirmations, recommendations and client-account discussion; those messages are not captured by firm archives.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

CS uses approved source signals and employee attestations/device inventory to identify potential unrecorded business-channel use. It does not access private accounts absent authorization.

Evidence set:

- **EV-CS-13-01:** source surveillance alerts and registered representative IDs (synthetic fixture reference; source hash populated in the message).
- **EV-CS-13-02:** available trade/account event correlation references (synthetic fixture reference; source hash populated in the message).
- **EV-CS-13-03:** firm-approved channel inventory and archive-coverage record (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: CS; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-13-CS ALERT: CS → coordinator, seven user IDs and channel coverage gap.
2. MSG-CS-13-TM RESPONSE: TM returns relevant trade-confirmation timing refs where case-authorized.
3. MSG-CS-13-RG UPDATE: coordinator → RG, channel review package.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-13-CS",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "CS",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-13",
    "correlationId": "CORR-CS-13",
    "causationId": null,
    "priority": "P2_HIGH",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-13-CS-01"
  },
  "authentication": {
    "principalId": "principal-CS",
    "authMethod": "MTLS",
    "credentialRef": "credref-cs-regional",
    "keyId": "key-cs-2026q4",
    "signature": "a8d3af032d2d31ecb8e5b5e8fbb25cfb13f1767629089ad0dc0096ad860a1197",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Off-Channel Business Communications",
    "summary": "CS uses approved source signals and employee attestations/device inventory to identify potential unrecorded business-channel use. It does not access private accounts absent authorization.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-13-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-13/fixture-01",
        "sha256": "58299ddf2dbaea87c903a0ba8e69c1173406e81bb4dd2d97b5df78104bf5aa44",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-13-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-13-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-13/fixture-02",
        "sha256": "f8f7f4eefd9696c1e61f14a7125560543f8ffbdfeeff06dc6208b463b43e3f2a",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-13-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-13-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-13/fixture-03",
        "sha256": "b5ebdb5267f5a1819be5813622c7d63eb60d340ce036659b593c609a51147ed3",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-13-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 70,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.7,
        "A": 0.8,
        "E": 0.6,
        "D": 0.7,
        "G": 0.6
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 82,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.75,
        "I": 1,
        "F": 1,
        "X": 0.5,
        "K": 0.8
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-13-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-13",
        "riskFactors": {
          "S": 70,
          "A": 80,
          "E": 60,
          "D": 70,
          "G": 60
        },
        "evidenceLabels": [
          "source surveillance alerts and registered representative IDs",
          "available trade/account event correlation references",
          "firm-approved channel inventory and archive-coverage record"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-13-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-13",
    "spanId": "SPAN-CS-13-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "CS-1.0.0",
    "sourceEventIds": [
      "SRC-CS-13-01",
      "SRC-CS-13-02",
      "SRC-CS-13-03"
    ],
    "tags": {
      "scenario": "CS-13",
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

Evidence factors are `P/I/F/X/K = P=0.75, I=1.00, F=1.00, X=0.50, K=0.80`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 82`.

Risk factors are `S=70, A=80, E=60, D=70, G=60`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 70`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

TM corroborates some timing but cannot confirm message content. Channel inventory and message capture gaps are evidence; missing personal messages are not reconstructed or assumed.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P2/T3 communications compliance. Manager initiates approved record-preservation, supervisory review and employee process; legal decides any regulatory report.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

High-priority recordkeeping/surveillance gap; seven users, authorized observations, uncaptured evidence limitation, confidence 82 and control owner.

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

Specific scenario event details: archive_coverage.gap_detected; user_scope.authorized; channel.policy.version; cross-agent message; P2/T3 route; report access limited.

## 9. Expected final outcome

High alert for communication-recordkeeping investigation; do not claim all personal-app use is per se unlawful.

## 10. Regulatory and scope note

Assignment cites SEC Rule 17a-4 and FINRA Rule 3110. SEC Rule 17a-4 applies to covered broker-dealer records; FINRA Rule 3110 requires member supervisory systems and communication review procedures. Confirm firm status and current rules.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-13, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
