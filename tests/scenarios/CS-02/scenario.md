# CS-02: Market Manipulation — Futures Spoofing Pattern

**Scenario:** CS-02  | **Primary agents:** TM  | **Priority:** P2 High  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: one algorithmic desk places large crude-oil futures limit orders, cancels them after 200–500 ms, then executes on the opposite side; the pattern appears 47 times in one session.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM groups order events by desk, contract, side and short time window; 47 repetitions exceed the versioned pattern threshold. Validate exchange timestamps and cancel/replace semantics before interpreting intent.

Evidence set:

- **EV-CS-02-01:** exchange order lifecycle IDs and timestamps (synthetic fixture reference; source hash populated in the message).
- **EV-CS-02-02:** opposite-side execution references for the 47 sequences (synthetic fixture reference; source hash populated in the message).
- **EV-CS-02-03:** strategy configuration and approved desk identifier (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-02-TM ALERT: TM → coordinator, repeated order/cancel/opposite execution pattern.
2. MSG-CS-02-QUERY: coordinator → TM, request session-wide count and data coverage; TM returns 47 matched sequences.
3. MSG-CS-02-RG UPDATE: coordinator → RG, P2 case snapshot.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-02-TM",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-02",
    "correlationId": "CORR-CS-02",
    "causationId": null,
    "priority": "P2_HIGH",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-02-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "85306fce495991be48b2bdbeb425dba3ac56d004d86c80a57efb09498273e724",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Market Manipulation — Futures Spoofing Pattern",
    "summary": "TM groups order events by desk, contract, side and short time window; 47 repetitions exceed the versioned pattern threshold. Validate exchange timestamps and cancel/replace semantics before interpreting intent.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-02-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-02/fixture-01",
        "sha256": "e876eed20d245cf62486bdc8b6439099249b21898f5845742f8b20e91a99ee16",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-02-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-02-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-02/fixture-02",
        "sha256": "b306ddf13f8bd254fdd1805e2837763f523e011b56ee10ef0ce267c7b9423084",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-02-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-02-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-02/fixture-03",
        "sha256": "e28a8801dcb1d3df7a93aaf29ed85c2fb55864260a291828a0f4aaf10818e404",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-02-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 79,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.85,
        "A": 0.9,
        "E": 0.7,
        "D": 0.8,
        "G": 0.5
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 89,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.75,
        "I": 1,
        "F": 0.75,
        "X": 1,
        "K": 1
      },
      "uncertaintyCodes": []
    },
    "ruleVersion": "RULE-CS-02-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-02",
        "riskFactors": {
          "S": 85,
          "A": 90,
          "E": 70,
          "D": 80,
          "G": 50
        },
        "evidenceLabels": [
          "exchange order lifecycle IDs and timestamps",
          "opposite-side execution references for the 47 sequences",
          "strategy configuration and approved desk identifier"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-02-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-02",
    "spanId": "SPAN-CS-02-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-02-01",
      "SRC-CS-02-02",
      "SRC-CS-02-03"
    ],
    "tags": {
      "scenario": "CS-02",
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

Evidence factors are `P/I/F/X/K = P=0.75, I=1.00, F=0.75, X=1.00, K=1.00`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 89`.

Risk factors are `S=85, A=90, E=70, D=80, G=50`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 79`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

Single-domain TM scenario; no inter-agent contradiction. Exchange sequencing and legitimate quoting strategy are alternative explanations requiring reviewer validation.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P2/T3 because risk 79 is high band and behavior is repeated. Market-surveillance manager reviews raw order lifecycle, strategy and venue rules within the P2 SLA. No order cancellation or trading restriction is executed by TM.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

High-priority possible spoofing/layering indicator; includes 47 sequence references, timing range, opposite-side executions, detector version, confidence 89 and competing explanations.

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

Specific scenario event details: trade_events.ingested; TM.pattern_match.completed; 47 sequence IDs linked; message accepted; no-conflict disposition; P2 route; T3 assignment; report draft hashed.

## 9. Expected final outcome

High alert for human market-surveillance review; no claim that spoofing is proven.

## 10. Regulatory and scope note

Assignment cites CEA/CFTC and exchange rules. The jurisdiction, contract venue, covered entity and current rule text must be validated before the report names a violation.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-02, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
