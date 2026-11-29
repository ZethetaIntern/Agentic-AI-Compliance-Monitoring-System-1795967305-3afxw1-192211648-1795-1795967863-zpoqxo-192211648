# CS-12: Portfolio Concentration — Sector Limit Breach

**Scenario:** CS-12  | **Primary agents:** TM  | **Priority:** P3 Medium  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: fund sector concentration reaches 28% against a configured 25% limit after market appreciation and new purchases, and persists for five trading days without corrective action.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM recomputes sector exposure from positions and approved sector mapping, separates price-driven from trade-driven change, and checks the limit/version and five-day persistence.

Evidence set:

- **EV-CS-12-01:** position and valuation snapshots for five trading days (synthetic fixture reference; source hash populated in the message).
- **EV-CS-12-02:** approved sector taxonomy and 25% limit source/configuration (synthetic fixture reference; source hash populated in the message).
- **EV-CS-12-03:** trade events distinguishing purchases from mark-to-market changes (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-12-TM ALERT: TM → coordinator, 28% exposure vs 25% configured threshold for 5 sessions.
2. MSG-CS-12-QUERY: coordinator → TM asks for price/trade decomposition; returned in response.
3. MSG-CS-12-RG UPDATE: coordinator → RG for P3 report.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-12-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-12",
    "correlationId": "CORR-CS-12",
    "causationId": null,
    "priority": "P3_MEDIUM",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-12-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "4e57dd466fe10f6566b03e3ef030a54f195a48ab718a729d91ac6c17bf5b9ec4",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Portfolio Concentration — Sector Limit Breach",
    "summary": "TM recomputes sector exposure from positions and approved sector mapping, separates price-driven from trade-driven change, and checks the limit/version and five-day persistence.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-12-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-12/fixture-01",
        "sha256": "7e6269d7df2d9f9666ef22d9444c7b098ade80e8fc54641726f8ca5b10454cfd",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-12-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-12-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-12/fixture-02",
        "sha256": "6218691b667696d5304461c191d8e4f45f1a9e22f9ab47c71290f524dfa70b39",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-12-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-12-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-12/fixture-03",
        "sha256": "75f46c75238500cc30565f5c4bff4b581eda3f1d03d15dbca680d5fdb90dd81b",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-12-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 58,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.6,
        "A": 0.6,
        "E": 0.5,
        "D": 0.7,
        "G": 0.4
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
    "ruleVersion": "RULE-CS-12-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-12",
        "riskFactors": {
          "S": 60,
          "A": 60,
          "E": 50,
          "D": 70,
          "G": 40
        },
        "evidenceLabels": [
          "position and valuation snapshots for five trading days",
          "approved sector taxonomy and 25% limit source/configuration",
          "trade events distinguishing purchases from mark-to-market changes"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-12-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-12",
    "spanId": "SPAN-CS-12-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-12-01",
      "SRC-CS-12-02",
      "SRC-CS-12-03"
    ],
    "tags": {
      "scenario": "CS-12",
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

Risk factors are `S=60, A=60, E=50, D=70, G=40`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 58`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

No cross-agent conflict. Whether a formal prospectus/mandate breach exists depends on exact fund policy, denominator and permitted temporary drift; reviewer validates.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P3/T2. Senior analyst reviews calculation and fund governing documents within four hours; portfolio manager corrective action is separately authorized.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Medium-priority persistent concentration indicator; shows exposure series, price/purchase contributions, limit version, confidence 90 and review actions.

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

Specific scenario event details: position_snapshot.loaded; sector_mapping.version; exposure.recomputed; P3/T2 assigned; disposition and report hash recorded.

## 9. Expected final outcome

Medium alert for portfolio compliance review; no inferred legal breach.

## 10. Regulatory and scope note

Assignment lists Investment Company Act Section 13, Form N-PORT and UCITS limits as candidate references. Product/jurisdiction scope requires counsel validation.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-12, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
