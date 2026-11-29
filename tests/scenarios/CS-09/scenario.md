# CS-09: Sanctions — Intermediary Banks and Beneficial Ownership

**Scenario:** CS-09  | **Primary agents:** TM + RU  | **Priority:** P1 Critical  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: corporate-client wire passes through three intermediary banks to a final beneficiary described as a subsidiary of an entity added to the OFAC SDN List 48 hours earlier. Ownership percentage and program/jurisdiction facts are not supplied.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM detects the recent-list match and payment-route relationship. RU verifies list entry/version and date. A subsidiary label alone does not prove the beneficiary is blocked; ownership and applicable program must be resolved.

Evidence set:

- **EV-CS-09-01:** wire and intermediary-bank route references (synthetic fixture reference; source hash populated in the message).
- **EV-CS-09-02:** official OFAC list snapshot/hash and listing timestamp (synthetic fixture reference; source hash populated in the message).
- **EV-CS-09-03:** beneficiary ownership graph evidence marked INCOMPLETE (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM + RU; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-09-TM ALERT: TM → coordinator, possible indirect match and route.
2. MSG-CS-09-RU RESPONSE: RU → coordinator, official list source/version and candidate entity match.
3. MSG-CS-09-QUERY: coordinator requests verified ownership and jurisdiction; response remains incomplete.
4. MSG-CS-09-RG UPDATE: coordinator → RG, urgent sanctions review packet.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-09-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-09",
    "correlationId": "CORR-CS-09",
    "causationId": null,
    "priority": "P1_CRITICAL",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-09-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "848c0bf028286ab770ec64f204b75151445525cc376629d8ac709664baa1541a",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Sanctions — Intermediary Banks and Beneficial Ownership",
    "summary": "TM detects the recent-list match and payment-route relationship. RU verifies list entry/version and date. A subsidiary label alone does not prove the beneficiary is blocked; ownership and applicable program must be resolved.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-09-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-09/fixture-01",
        "sha256": "9a9643f27bbbe44facd77c9db1c8acc9d9dae78a8a3213a2de6ffcdad8eee867",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-09-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-09-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-09/fixture-02",
        "sha256": "efac790dcdb2de843655fc549a9b0813f28ee987aeeac65ac0bcf4d6c6294547",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-09-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-09-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-09/fixture-03",
        "sha256": "90bc3a5c33bb42a5fa00d11f03c9f5573d96db50043e5171ddd1e3b80875865e",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-09-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 90,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 1.0,
        "A": 0.95,
        "E": 0.9,
        "D": 0.65,
        "G": 0.85
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 83,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.75,
        "I": 1,
        "F": 1,
        "X": 0.5,
        "K": 0.9
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-09-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-09",
        "riskFactors": {
          "S": 100,
          "A": 95,
          "E": 90,
          "D": 65,
          "G": 85
        },
        "evidenceLabels": [
          "wire and intermediary-bank route references",
          "official OFAC list snapshot/hash and listing timestamp",
          "beneficiary ownership graph evidence marked INCOMPLETE"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-09-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-09",
    "spanId": "SPAN-CS-09-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-09-01",
      "SRC-CS-09-02",
      "SRC-CS-09-03"
    ],
    "tags": {
      "scenario": "CS-09",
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

Evidence factors are `P/I/F/X/K = P=0.75, I=1.00, F=1.00, X=0.50, K=0.90`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 83`.

Risk factors are `S=100, A=95, E=90, D=65, G=85`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 90`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

No direct disagreement, but material ownership facts are missing. Do not treat a subsidiary relationship or name similarity as a confirmed blocked-party match.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P1/T4. Human sanctions officer may use a reversible internal payment queue hold under bank policy while confirming match/ownership and applicable jurisdiction; this is not represented as a legal mandate. Any release/block decision is authorized and audited.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Critical-priority potential sanctions exposure; list evidence, route, incomplete ownership graph, jurisdiction uncertainty, confidence 83, and human disposition deadline.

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

Specific scenario event details: payment_route.received; RU.list_snapshot_verified; ownership_lookup.incomplete; P1/T4 page; human hold decision/action ID recorded; no automated block.

## 9. Expected final outcome

Urgent human sanctions review; disposition depends on verified facts and program-specific rules.

## 10. Regulatory and scope note

OFAC’s 50 Percent Rule generally concerns direct/indirect aggregate ownership of 50% or more by blocked persons; control alone does not automatically block an entity under the rule. See [OFAC FAQ 401](https://ofac.treasury.gov/faqs/401) and [FAQ 398](https://ofac.treasury.gov/faqs/398). Assignment omission is recorded in README Document Error Report.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-09, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
