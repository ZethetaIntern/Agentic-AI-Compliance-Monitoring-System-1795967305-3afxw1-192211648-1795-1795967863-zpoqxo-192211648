# CS-18: False Positive — Legitimate $450M Institutional Block Trade

**Scenario:** CS-18  | **Primary agents:** TM  | **Priority:** P3 Medium  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: institutional client executes a $450 million block in one equity, 8% of average daily volume. It was pre-arranged with the block desk, fully documented, and part of a disclosed portfolio-rebalancing program.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

TM’s size/market-impact detector creates a candidate anomaly. Verification joins pre-arrangement timestamp, block-desk ticket, execution/security/size, client rebalance plan and disclosure reference; all match and have verified hashes.

Evidence set:

- **EV-CS-18-01:** pre-arrangement record predating execution (synthetic fixture reference; source hash populated in the message).
- **EV-CS-18-02:** block-desk ticket with matching security, size, client and execution (synthetic fixture reference; source hash populated in the message).
- **EV-CS-18-03:** disclosed rebalancing program authorization and current disclosure (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-18-TM UPDATE: TM → coordinator, anomaly candidate and verification evidence refs (not an alert to compliance).
2. MSG-CS-18-VERIFY: coordinator confirms all seven MDEC suppression conditions; evidence coverage K=1.00.
3. MSG-CS-18-RG RESPONSE: RG creates a disposition record marked SUPPRESSED_VERIFIED, not an alert.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-18-TM",
    "messageType": "UPDATE",
    "schemaVersion": "1.0.0",
    "sender": "TM",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-18",
    "correlationId": "CORR-CS-18",
    "causationId": null,
    "priority": "P3_MEDIUM",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-18-TM-01"
  },
  "authentication": {
    "principalId": "principal-TM",
    "authMethod": "MTLS",
    "credentialRef": "credref-tm-regional",
    "keyId": "key-tm-2026q4",
    "signature": "0df6d4cb5f78587fa5bc742be8f38602f1da26b3d17a759ec2a3bf585b76c0ba",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "False Positive — Legitimate $450M Institutional Block Trade",
    "summary": "TM’s size/market-impact detector creates a candidate anomaly. Verification joins pre-arrangement timestamp, block-desk ticket, execution/security/size, client rebalance plan and disclosure reference; all match and have verified hashes.",
    "status": "COMPLETED",
    "evidence": [
      {
        "evidenceId": "EV-CS-18-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-18/fixture-01",
        "sha256": "784b87f4009beb55591e5a48fd24cc8e0b69af6dd99c41b6f47dec04c7c9855d",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-18-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-18-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-18/fixture-02",
        "sha256": "1327072a477081c129b47f3b88504924268ae52b7a124ea53a23deabcdef729f",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-18-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-18-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-18/fixture-03",
        "sha256": "4cf034822574ecd2f5eff2efcd904b8d337226987d626aa9c8a02a44651a08f5",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-18-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 51,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.5,
        "A": 0.55,
        "E": 0.9,
        "D": 0.2,
        "G": 0.1
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 100,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 1,
        "I": 1,
        "F": 1,
        "X": 1,
        "K": 1
      },
      "uncertaintyCodes": []
    },
    "ruleVersion": "RULE-CS-18-1.0",
    "requestedAction": "NONE",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-18",
        "riskFactors": {
          "S": 50,
          "A": 55,
          "E": 90,
          "D": 20,
          "G": 10
        },
        "evidenceLabels": [
          "pre-arrangement record predating execution",
          "block-desk ticket with matching security, size, client and execution",
          "disclosed rebalancing program authorization and current disclosure"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record.",
        "finalDisposition": "SUPPRESSED_VERIFIED"
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-18-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-18",
    "spanId": "SPAN-CS-18-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "TM-1.0.0",
    "sourceEventIds": [
      "SRC-CS-18-01",
      "SRC-CS-18-02",
      "SRC-CS-18-03"
    ],
    "tags": {
      "scenario": "CS-18",
      "fixture": "true"
    },
    "deadlineAt": "2026-11-29T09:16:00Z",
    "supersedesCaseVersion": null
  },
  "response": {
    "required": false,
    "status": "NOT_REQUIRED",
    "acknowledgedMessageId": null,
    "respondBy": null,
    "reasonCode": null
  }
}
```

## 4. Confidence and risk calculation

Evidence factors are `P/I/F/X/K = P=1.00, I=1.00, F=1.00, X=1.00, K=1.00`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 100`.

Risk factors are `S=50, A=55, E=90, D=20, G=10`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 51`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

No contradictory evidence. All required evidence fields are present; integrity passes; no suspicious communications/trading evidence is linked. If any field failed, this would route to T1/T2 review rather than suppress.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** No alert and no risk escalation. Routine immutable audit entry remains. This follows the explicit CS-18 rule and avoids a false-positive business interruption.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Disposition record: anomaly candidate verified as legitimate disclosed rebalance; $450M/8% ADV; pre-arrangement and ticket matched; risk candidate 51 retained for reproducibility; confidence 100; final disposition SUPPRESSED_VERIFIED.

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

Specific scenario event details: block_candidate.detected; prearrangement.verified; execution.match; disclosure.checked; hash_checks.pass; MDEC.suppression_guard.pass; case.disposition.SUPPRESSED_VERIFIED; no escalation event.

## 9. Expected final outcome

NO ALERT. No human escalation; documented evidence-backed suppression. Any contradictory evidence or incomplete checks would void suppression.

## 10. Regulatory and scope note

Assignment-defined scenario. No legal safe harbor is inferred; suppression follows verified legitimate activity under the system's documented false-positive-control policy.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-18, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
