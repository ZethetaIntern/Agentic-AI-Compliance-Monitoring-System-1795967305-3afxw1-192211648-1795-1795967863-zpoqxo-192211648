# CS-03: Unsuitable Investment Recommendation

**Scenario:** CS-03  | **Primary agents:** CS + TM  | **Priority:** P2 High  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: an advisor recommends leveraged ETFs to 12 retirement-account clients aged 68–82, describes them as ‘safe income generators,’ and the supplied investment policy statements disallow speculative instruments.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

CS flags the quoted phrase and links each communication to a client/ product; TM checks account holdings and policy metadata. Age alone is not used as a suitability conclusion.

Evidence set:

- **EV-CS-03-01:** 12 authorized recommendation communication locators (synthetic fixture reference; source hash populated in the message).
- **EV-CS-03-02:** product risk disclosure/version and approved classification reference (synthetic fixture reference; source hash populated in the message).
- **EV-CS-03-03:** 12 client policy statement references and account mapping (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: CS + TM; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-03-CS ALERT: CS → coordinator, recommendation language and 12 message refs.
2. MSG-CS-03-TM RESPONSE: TM → coordinator, account/product/policy comparison, 12 matched records.
3. MSG-CS-03-RG UPDATE: coordinator → RG with audience-restricted package.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-03-CS",
    "messageType": "ALERT",
    "schemaVersion": "1.0.0",
    "sender": "CS",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-03",
    "correlationId": "CORR-CS-03",
    "causationId": null,
    "priority": "P2_HIGH",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-03-CS-01"
  },
  "authentication": {
    "principalId": "principal-CS",
    "authMethod": "MTLS",
    "credentialRef": "credref-cs-regional",
    "keyId": "key-cs-2026q4",
    "signature": "5e1657699f8da9aedfb3e0d209aacfeffa5f786bbe0ea1abfd279771e974773e",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Unsuitable Investment Recommendation",
    "summary": "CS flags the quoted phrase and links each communication to a client/ product; TM checks account holdings and policy metadata. Age alone is not used as a suitability conclusion.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-03-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-03/fixture-01",
        "sha256": "3d21a11d49efd79ee42de70ee69dd1ed96a1971010e5c3e11c1c72a12175b4db",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-03-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-03-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-03/fixture-02",
        "sha256": "f75ebabea11d89255af12ae858f1785b571ed347bc26b80d4995fc5b56e1b225",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-03-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-03-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-03/fixture-03",
        "sha256": "77fb23a5f944f8fda34810492c1a80efe86b8744185f8cd0e8b94398d781eb9b",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-03-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      }
    ],
    "riskScore": {
      "value": 73,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "S": 0.75,
        "A": 0.85,
        "E": 0.8,
        "D": 0.5,
        "G": 0.6
      },
      "uncertaintyCodes": [
        "MODEL_LIMITATION"
      ]
    },
    "confidence": {
      "value": 85,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 0.9,
        "I": 1,
        "F": 0.9,
        "X": 0.5,
        "K": 0.9
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-03-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-03",
        "riskFactors": {
          "S": 75,
          "A": 85,
          "E": 80,
          "D": 50,
          "G": 60
        },
        "evidenceLabels": [
          "12 authorized recommendation communication locators",
          "product risk disclosure/version and approved classification reference",
          "12 client policy statement references and account mapping"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record."
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-03-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-03",
    "spanId": "SPAN-CS-03-01",
    "region": "REGION-1",
    "jurisdictions": [
      "US"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "CS-1.0.0",
    "sourceEventIds": [
      "SRC-CS-03-01",
      "SRC-CS-03-02",
      "SRC-CS-03-03"
    ],
    "tags": {
      "scenario": "CS-03",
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

Evidence factors are `P/I/F/X/K = P=0.90, I=1.00, F=0.90, X=0.50, K=0.90`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 85`.

Risk factors are `S=75, A=85, E=80, D=50, G=60`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 73`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

CS language and TM policy mapping corroborate, but account mapping and current product classification must be verified. No conflict in source records is assumed.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P2/T3 due multi-client reach and score 73. Senior suitability manager reviews client-by-client records and approves any customer remediation. Legal applies the rules only after adviser, product and account scope are confirmed.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

High-priority possible unsuitable recommendation; table of 12 client references, exact statement, policy mismatch, evidence gaps, confidence 85, and reviewer actions. No blanket conclusion about all 12 accounts until individual review.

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

Specific scenario event details: CS.content_indicator; scoped client links resolved; TM.policy_check; evidence access logged; P2 assigned; T3 review opened; RG client-minimized report generated.

## 9. Expected final outcome

High alert to suitability review; preserve separate disposition per account.

## 10. Regulatory and scope note

Assignment references FINRA Rule 2111 and Regulation Best Interest. Applicability and current rule status must be confirmed by legal/compliance; sources are not treated as interchangeable.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-03, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
