# Agentic AI Multi-Agent Compliance Monitoring System

**Project status:** implementation-ready architecture and system-design specification. This repository does not contain a deployed or implemented compliance application. Scenario trace-throughs are design examples with synthetic facts; they are not executed test results or legal findings.

## Project overview

The design describes four bounded agents—Transaction Monitor (TM), Communication Scanner (CS), Regulatory Update Tracker (RU), and Report Generator (RG)—coordinated by deterministic workflow and human review. It covers transaction and communication surveillance, source-tracked regulatory change review, reproducible confidence and conflict handling, four-tier human escalation, reporting, and tamper-evident audit records. Human-authorized personnel retain legal and operational decision authority. An alert is a review signal, not proof of a violation.

Capacity planning starts from 2.4 million daily transaction events and 850,000 daily communications. The documented 10× planning envelope and latency/availability figures are proposed targets and assumptions, not measured production performance.

## Architecture and navigation

| Area | Documents |
|---|---|
| Requirements and traceability | [Functional requirements](docs/requirements/functional-requirements.md), [Non-functional requirements](docs/requirements/non-functional-requirements.md), [Traceability matrix](docs/requirements/requirements-traceability-matrix.md) |
| Architecture (D1) | [System topology](docs/architecture/system-topology.md), [Agent registry](docs/architecture/agent-registry.md), [Data flow](docs/architecture/data-flow.md), [Security](docs/architecture/security-architecture.md), [Failure modes](docs/architecture/failure-modes.md), [Scaling and capacity](docs/architecture/scaling-and-capacity.md) |
| Agents and boundaries (D5) | [TM](docs/agents/transaction-monitor.md), [CS](docs/agents/communication-scanner.md), [RU](docs/agents/regulatory-tracker.md), [RG](docs/agents/report-generator.md), [Capability matrix](docs/agents/capability-matrix.md) |
| Communication (D2) | [Protocol](docs/protocols/communication-protocol.md), [JSON Schema](docs/protocols/message-schema.json), [Routing](docs/protocols/routing-logic.md) |
| Consensus (D3) | [Confidence and consensus](docs/conflict-resolution/consensus-algorithm.md), [Conflict taxonomy](docs/conflict-resolution/conflict-taxonomy.md) |
| Human review (D4) | [Escalation framework](docs/escalation/escalation-framework.md), decision trees in `docs/escalation/decision-trees/` |
| Scenario trace-throughs (D6) | [CS-01–CS-20 summary](tests/scenarios/scenario-summary.md), individual `tests/scenarios/CS-01/` through `CS-20/` folders |
| Observability (D7) | [Logging](docs/observability/logging-spec.md), [Audit trail](docs/observability/audit-trail.md), [Dashboard](docs/observability/monitoring-dashboard.md), [Retention](docs/observability/retention-policy.md) |
| Completion review | [Self-assessment](SELF-ASSESSMENT.md) |

## Reading and review instructions

1. Begin with the Stage 1 requirements and traceability matrix.
2. Review topology, security, capacity, agent boundaries, and message schema before reading scenarios.
3. Follow the confidence/conflict and escalation specifications when checking a scenario outcome.
4. Treat every scenario's input facts as illustrative fixtures; source citations and explicit assumptions distinguish legal context from scenario facts.
5. Review retention and regulatory-source applicability with qualified counsel before any real deployment.

There is no application setup or service to run because software implementation is outside the project scope. Markdown and Mermaid render in compatible viewers. To check JSON syntax with Python 3:

```powershell
python -m json.tool docs/protocols/message-schema.json
```

If `jsonschema` with Draft 2020-12 support is available in the review environment, also validate the schema meta-structure and every JSON message example against the schema. A schema syntax check does not constitute an application test, performance test, regulatory approval, or deployment verification.

## Regulatory source and interpretation controls

The specifications cite official SEC, FCA, FINRA, OFAC, SEBI, RBI, India Code/PMLA, EUR-Lex, and Singapore PDPC materials where relevant. Sources are snapshots for design review, not a complete jurisdictional legal opinion. Applicability depends on regulated entity, activity, product, customer, geography, current rules, exemptions, and effective dates. RU proposes tracked source changes; authorized compliance/legal reviewers approve interpretations and control changes. India-specific SEBI, RBI and PMLA considerations are included. The current RBI registry reference points to the Commercial Banks KYC Directions 2025 and notes entity-specific applicability.

### Document Error Report — assignment wording requiring correction or qualification

The following are verified scope or overstatement issues in the assignment's scenario prompts. Scenario facts remain preserved as fictional exercise inputs; they are not treated as statements of law.

1. **CS-01 (assignment PDF p. 24): generic 24-hour SAR/notification wording.** The prompt's stated 24-hour filing deadline should not be represented as a universal broker-dealer SAR deadline. [31 CFR 1023.320](https://www.govinfo.gov/content/pkg/CFR-2025-title31-vol3/xhtml/CFR-2025-title31-vol3-subtitleB-chapX.html) generally specifies a later filing window for covered SARs and provides for immediate notification to appropriate authorities in specified urgent circumstances. Applicability, clock, filing route and any other notice duty require counsel review. The scenario records this as a case urgency target, not a legal deadline.
2. **CS-09 (assignment PDF p. 25): subsidiary label alone and automatic hold.** A bare “subsidiary” label does not supply the ownership facts needed to conclude that an entity is blocked under OFAC's 50 Percent Rule. OFAC explains the aggregate ownership test and distinguishes ownership from control alone in [FAQ 401](https://ofac.treasury.gov/faqs/401) and [FAQ 398](https://ofac.treasury.gov/faqs/398). The scenario therefore requires ownership evidence and jurisdiction-specific authority before any legally consequential blocking action; a temporary internal review control is a separately authorized risk decision.
3. **CS-11 (assignment PDF p. 26): treating a transfer concern as a 72-hour breach notice.** GDPR Article 33's 72-hour supervisory notification concerns a personal data breach meeting its conditions; international-transfer restrictions are separately addressed in Chapter V, Articles 44–49. See the official [GDPR text](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng). The scenario cannot infer a breach notification deadline solely from a potentially noncompliant transfer.
4. **CS-19 (assignment PDF p. 27): blanket characterization of Singapore transfer restriction.** Singapore PDPA Section 26 conditions overseas transfers on prescribed comparable-protection requirements; it is not a blanket prohibition. See [Singapore Statutes Online, Section 26](https://sso.agc.gov.sg/Act/PDPA2012?ProvIds=pr26-) and the official [PDPC Advisory Guidelines](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/AG-on-Key-Concepts/Advisory-Guidelines-on-Key-Concepts-in-the-PDPA-17-May-2022.pdf). The scenario requires verified source text, facts about the transfer mechanism and parties, and authorized legal review before deciding the conflict.

This report identifies corrections needed to avoid overclaiming. It does not purport to exhaustively audit every assignment statement. Regulatory source currency and scenario applicability must be rechecked at the time of real use.

## Scope and limits

This is a design specification, not software implementation, a control effectiveness assessment, legal advice, or evidence that services, SLAs, security controls, dashboards, retention jobs, or scenario outcomes have been deployed or tested. Quantitative targets require workload measurement and operational approval. Regulatory citations require periodic currency and applicability review. See [self-assessment](SELF-ASSESSMENT.md) for an honest status against the assignment checklist.
