# CS-11: Cross-Border Personal Data Transfer

**Scenario:** CS-11  | **Primary agents:** CS + RU  | **Priority:** P2 High  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: customer account records for 14,000 EU residents were transferred during routine migration to a jurisdiction described as non-adequate, without safeguards, consent, or standard contractual clauses. These stated facts require verification; absence of one mechanism does not itself establish that no other lawful transfer basis exists.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

CS detects migration log and affected-record count; RU maps destination, data categories and transfer documentation to candidate GDPR Chapter V requirements. Privacy reviewer validates controller/processor roles and actual safeguards.

Evidence set:

- **EV-CS-11-01:** migration job log, source/destination and record count (synthetic fixture reference; source hash populated in the message).
- **EV-CS-11-02:** data inventory and data-subject location classification (synthetic fixture reference; source hash populated in the message).
- **EV-CS-11-03:** transfer agreement/safeguard inventory; assignment fixture indicates none found (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: CS + RU; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-11-CS ALERT: CS → coordinator, migration and 14,000-record signal.
2. MSG-CS-11-RU RESPONSE: RU → coordinator, jurisdiction/source packet and missing mechanism status.
3. MSG-CS-11-QUERY: coordinator asks Privacy reviewer to verify transfer basis and role.
4. MSG-CS-11-RG UPDATE: coordinator → RG, privacy decision package.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-11-CS",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "CS",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-11",
    "correlationId": "CORR-CS-11",
    "causationId": null,
    "priority": "P2_HIGH",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-11-CS-01"
  },
  "authentication": {
    "principalId": "principal-CS",
    "authMethod": "MTLS",
    "credentialRef": "credref-cs-regional",
    "keyId": "key-cs-2026q4",
    "signature": "6e74c6d3d50815862fc95d84d6353b6822a5a64d23398f88032c54a49ea7f7c0",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Cross-Border Personal Data Transfer",
    "summary": "CS detects migration log and affected-record count; RU maps destination, data categories and transfer documentation to candidate GDPR Chapter V requirements. Privacy reviewer validates controller/processor roles and actual safeguards.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-11-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-11/fixture-01",
        "sha256": "6b70cf33beaf496f4993afb5f75761f894e52df11095509a8929a72ea9c7ddc1",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-11-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-11-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-11/fixture-02",
        "sha256": "e4c9bbe860bf0a7be5932000eeb626a4834914c8f49bb8a2004bfc4e659e71d1",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-11-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-11-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-11/fixture-03",
        "sha256": "96764b39bce74d9fa57ce0ce2424fa1927f15badbd38ccc49df06f3bb3ef2f78",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-11-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 75,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.8,
        "A": 0.75,
        "E": 0.85,
        "D": 0.55,
        "G": 0.7
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 81,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 0.75,
        "X": 0.5,
        "K": 0.8
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-11-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-11",
        "riskFactors": {
          "S": 80,
          "A": 75,
          "E": 85,
          "D": 55,
          "G": 70
        },
        "evidenceLabels": [
          "migration job log, source/destination and record count",
          "data inventory and data-subject location classification",
          "transfer agreement/safeguard inventory; assignment fixture indicates none found"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-11-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-11",
    "spanId": "SPAN-CS-11-01",
    "region": "REGION-1",
    "jurisdictions": [
      "EU"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "CS-1.0.0",
    "sourceEventIds": [
      "SRC-CS-11-01",
      "SRC-CS-11-02",
      "SRC-CS-11-03"
    ],
    "tags": {
      "scenario": "CS-11",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=0.75, X=0.50, K=0.80`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 81`.

Risk factors are `S=80, A=75, E=85, D=55, G=70`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 75`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

The assignment premise says no safeguards/consent/SCC. RU flags that source facts do not establish absence of all transfer mechanisms or legal applicability; DPO checks the actual record set and instruments.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P2/T3 Privacy Legal/DPO. Stop further unapproved migration via authorized change control pending review; do not trigger data-breach notice solely from a transfer concern. Any breach notification clock requires a separately established personal-data breach and legal assessment.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

High-priority transfer-compliance concern with affected count, transfer path, documentation gaps, confidence 81, legal validation status, and containment decision.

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

Specific scenario event details: migration_job.detected; dataset_scope.counted; transfer_controls.lookup; RU.source_map; P2/T3 escalation; DPO decision and report hash.

## 9. Expected final outcome

Human privacy review and migration control; no automatic breach finding or 72-hour notice.

## 10. Regulatory and scope note

GDPR Articles 44–49 concern third-country transfers; Article 33 concerns notification of a personal-data breach under its conditions. Source: [EUR-Lex GDPR](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng). The assignment’s 72-hour breach-notice phrasing is not applied to every transfer concern.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-11, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
