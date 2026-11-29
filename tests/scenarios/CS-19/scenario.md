# CS-19: Multi-Jurisdiction Conflict — EU Derivative Reporting and Singapore Transfer Controls

**Scenario:** CS-19  | **Primary agents:** RU  | **Priority:** P2 High  
**Trace version:** 1.0  | **Date:** 2026-11-29  
**Status:** Architecture trace-through using assignment-provided scenario facts; not a live case, implementation, or test result.

## 1. Objective and initial conditions

Assignment fixture: an EU client has OTC derivative positions booked in Singapore. The scenario asserts EU reporting by the next business day and Singapore restrictions on cross-border sharing. For this trace, counsel supplies two review assumptions: the relevant contract is within EMIR Article 9 scope; the reportable fields include personal data; and a legally enforceable transfer safeguard covering the destination and recipient has been executed and validated for the exercise.

All identifiers, evidence references, hashes, and signatures in this trace are synthetic fixtures designed to demonstrate the specified interface. Digest and signature strings are illustrative; they were not computed against attached source artifacts or cryptographically verified. The fixture facts are not real customer, trading, employee, enforcement, or regulatory-feed records.

## 2. Detection and evidence

RU captures the consolidated EMIR text and Singapore's current PDPA text, with PDPC guidance as interpretive support. EMIR Article 9 specifies reporting no later than the working day following contract conclusion/modification/termination, subject to its scope and exemptions. Singapore PDPA Section 26 conditions transfers on prescribed comparable-protection requirements; it is not a blanket prohibition. Counsel verifies the supplied scope and safeguard assumption.

Evidence set:

- **EV-CS-19-01:** EUR-Lex consolidated Regulation (EU) No 648/2012 Article 9 source capture/hash (synthetic fixture reference; source hash populated in the message).
- **EV-CS-19-02:** Singapore PDPC Advisory Guidelines, Section 19 source capture/hash (synthetic fixture reference; source hash populated in the message).
- **EV-CS-19-03:** counsel-validated transaction scope, field map and executed transfer safeguard reference (exercise assumption) (synthetic fixture reference; source hash populated in the message).

Detector output distinguishes observed data from inference. Missing data, clock quality, source provenance, and alternative explanations are included in the case snapshot.

## 3. Participating agents and communication

Participants: RU; RG produces the final draft report for every case. Messages pass through the coordinator; no direct agent-to-agent call occurs.

Message sequence:

1. MSG-CS-19-RU UPDATE: RU → coordinator, both jurisdiction sources, exact article/section locators and source hashes.
2. MSG-CS-19-QUERY: coordinator → Legal/Privacy reviewer, request scope and transfer-mechanism decision.
3. MSG-CS-19-ESCALATION: reviewer → case, authorized resolution: minimum required fields may use the validated safeguard path; unrelated customer fields remain regional.
4. MSG-CS-19-RG UPDATE: coordinator → RG with decision and limitations.

The following is the complete MAMP 1.0.0 example message for the initial agent finding/disposition. It populates the required Envelope, Authentication, Payload, Metadata, and Response categories and conforms to `docs/protocols/message-schema.json`.

```json
{
  "envelope": {
    "messageId": "MSG-CS-19-RU",
    "messageType": "UPDATE",
    "schemaVersion": "1.0.0",
    "sender": "RU",
    "recipient": "COORDINATOR",
    "caseId": "CASE-CS-19",
    "correlationId": "CORR-CS-19",
    "causationId": null,
    "priority": "P2_HIGH",
    "createdAt": "2026-11-29T09:01:00Z",
    "expiresAt": "2026-11-30T09:01:00Z",
    "idempotencyKey": "IDEMP-CS-19-RU-01"
  },
  "authentication": {
    "principalId": "principal-RU",
    "authMethod": "MTLS",
    "credentialRef": "credref-ru-regional",
    "keyId": "key-ru-2026q4",
    "signature": "03a273123d335a29b92517dd260165aaeddb1b2a5baefb9e219097ef2d0758ef",
    "issuedAt": "2026-11-29T09:01:00Z"
  },
  "payload": {
    "subject": "Multi-Jurisdiction Conflict — EU Derivative Reporting and Singapore Transfer Controls",
    "summary": "RU captures the consolidated EMIR text and Singapore's current PDPA text, with PDPC guidance as interpretive support. EMIR Article 9 specifies reporting no later than the working day following contract conclusion/modification/termination, subject to its scope and exemptions. Singapore PDPA Section 26 conditions transfers on prescribed comparable-protection requirements; it is not a blanket prohibition. Counsel verifies the supplied scope and safeguard assumption.",
    "status": "FINDING",
    "evidence": [
      {
        "evidenceId": "EV-CS-19-01",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-19/fixture-01",
        "sha256": "f2610a38a292db59bafc9f980c491670e5a4747c70c3cb477aef67a7a3a5d0a7",
        "observedAt": "2026-11-21T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-19-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-19-02",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-19/fixture-02",
        "sha256": "642549488b068ea27581b80383de3bd1b8ee9c915cc29f547a2ed44d56ef3b5e",
        "observedAt": "2026-11-22T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-19-CASE",
        "excerpt": null,
        "sourceVersion": "scenario-fixture-v1"
      },
      {
        "evidenceId": "EV-CS-19-03",
        "sourceSystem": "ASSIGNMENT_SIMULATOR",
        "sourceLocator": "evidence://cs-19/fixture-03",
        "sha256": "af94d146e6d08a92432f97eee61d5c8541e36637cbe0a94d492e8b4d206fc562",
        "observedAt": "2026-11-23T09:00:00Z",
        "classification": "CONFIDENTIAL_CASE",
        "accessPolicyRef": "POL-CS-19-CASE",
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
        "E": 0.7,
        "D": 0.65,
        "G": 0.8
      },
      "uncertaintyCodes": []
    },
    "confidence": {
      "value": 99,
      "algorithmVersion": "MDEC-1.0",
      "components": {
        "P": 1,
        "I": 1,
        "F": 1,
        "X": 1,
        "K": 0.9
      },
      "uncertaintyCodes": [
        "LOW_COVERAGE"
      ]
    },
    "ruleVersion": "RULE-CS-19-1.0",
    "requestedAction": "REVIEW",
    "details": {
      "extensionType": "SCENARIO_TRACE",
      "extensionVersion": "1.0.0",
      "attributes": {
        "scenarioId": "CS-19",
        "riskFactors": {
          "S": 80,
          "A": 75,
          "E": 70,
          "D": 65,
          "G": 80
        },
        "evidenceLabels": [
          "EUR-Lex consolidated Regulation (EU) No 648/2012 Article 9 source capture/hash",
          "Singapore PDPC Advisory Guidelines, Section 19 source capture/hash",
          "counsel-validated transaction scope, field map and executed transfer safeguard reference (exercise assumption)"
        ],
        "fixtureNotice": "Synthetic assignment scenario data; not a production record.",
        "authorizedResolutionAssumptions": [
          "EMIR scope verified by counsel for exercise",
          "PDPA personal-data status and transfer safeguard verified by counsel for exercise"
        ]
      }
    },
    "supersedesMessageId": null,
    "decisionReference": "DEC-CS-19-01"
  },
  "metadata": {
    "traceId": "TRACE-CS-19",
    "spanId": "SPAN-CS-19-01",
    "region": "REGION-1",
    "jurisdictions": [
      "EU",
      "SG"
    ],
    "dataClassification": "CONFIDENTIAL_CASE",
    "attempt": 0,
    "producerVersion": "RU-1.0.0",
    "sourceEventIds": [
      "SRC-CS-19-01",
      "SRC-CS-19-02",
      "SRC-CS-19-03"
    ],
    "tags": {
      "scenario": "CS-19",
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

Evidence factors are `P/I/F/X/K = P=1.00, I=1.00, F=1.00, X=1.00, K=0.90`. Under MDEC-1.0:

`C = round_half_up(100 × (0.25P + 0.25I + 0.20F + 0.20X + 0.10K)) = 99`.

Risk factors are `S=80, A=75, E=70, D=65, G=80`. `R = round_half_up(0.30S + 0.25A + 0.20E + 0.15D + 0.10G) = 75`. Risk is a workflow triage score, not the probability or proof of a legal violation. Factor values are illustrative values for this synthetic scenario trace.

## 5. Conflict resolution

C08 cross-jurisdiction conflict. The apparent blanket prohibition is rejected as an unsupported simplification; transfer restriction requires a qualifying mechanism. Reviewer validates actual entity, contract, personal-data status, report recipient, and safeguard. If an assumption fails, transmission is blocked pending a different authorized resolution.

Disposition is recorded under the taxonomy in `docs/conflict-resolution/conflict-taxonomy.md`; any unavailable evidence is not treated as evidence of absence.

## 6. Escalation decision

**Decision:** P2/T3 Legal/Regulatory Affairs. Reviewer records a source-supported resolution and confirms exact fields/recipient/safeguard; T4 consulted only if broader materiality/policy triggers apply. No transfer occurs before approval.

Priority and response targets follow D2/D4. If a human deadline is missed, backup routing and re-escalation occur; the case is not auto-closed.

## 7. Report-generation output

Resolved regulatory conflict: within the scenario’s validated assumptions, report only required EMIR fields through the authorized trade-repository route using the validated Singapore transfer safeguard; keep unrelated personal/client data in-region. Cite source versions and legal reviewer. This is not a general legal opinion.

RG generates from an immutable case snapshot and references the evidence index. A designated human approves any external distribution or operational action.

## 8. Audit entries

Illustrative ordered events:

| Order | Event | Required linked fields |
|---:|---|---|
| 1 | Source event accepted / fixture provenance recorded | sourceEventId, source hash, event time, ingest time, region |
| 2 | RU.finding persisted | agent version, message ID, rule version, evidence IDs |
| 3 | Agent message accepted and routed | sender/recipient, schema version, priority, idempotency key, trace ID |
| 4 | MDEC confidence/risk and conflict disposition recorded | score inputs, algorithm version, evidence set, conflict code or N/A rationale |
| 5 | Escalation/disposition recorded | tier, trigger, owner, SLA deadline, or suppression reason |
| 6 | RG report draft created | case snapshot version, report hash, audience and approval state |

Specific scenario event details: RU.source_capture.EMIR; RU.source_capture.PDPA; conflict.C08.opened; counsel.scope.confirmed; transfer.safeguard.validated; field_minimization.approved; case.conflict.resolved; report.hash.logged.

## 9. Expected final outcome

Authorized source-supported resolution recorded. If transfer safeguard or EMIR scope is not verified, case remains blocked and CS-19 is not complete.

## 10. Regulatory and scope note

[EMIR consolidated text, Article 9, version dated 17 January 2025](https://eur-lex.europa.eu/eli/reg/2012/648/2025-01-17/eng); [Singapore PDPA Section 26, current statute](https://sso.agc.gov.sg/Act/PDPA2012?ProvIds=pr26-); [PDPC Advisory Guidelines on Key Concepts](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/AG-on-Key-Concepts/Advisory-Guidelines-on-Key-Concepts-in-the-PDPA-17-May-2022.pdf). EMIR exemptions/roles and PDPA application are fact-specific; counsel's stated exercise assumptions are necessary to this resolution.

Regulatory references named in the assignment are treated as candidate review inputs. Applicability, amendments, entity scope, filing deadlines, and legal conclusions require current authoritative-source validation and authorized human review. A system alert is not proof of a violation.

## Traceability

Mapped to `docs/requirements/requirements-traceability-matrix.md` REQ-19, `docs/requirements/functional-requirements.md`, D1–D7 as relevant. Cross-stage protocol, scoring, escalation, and observability definitions govern this trace.
