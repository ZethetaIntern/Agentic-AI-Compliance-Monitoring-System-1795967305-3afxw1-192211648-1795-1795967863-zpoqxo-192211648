# Scenario Summary â€” CS-01 through CS-20

**Version:** 1.0  | **Date:** 2026-11-29  
**Scope:** Synthetic architecture trace-throughs based on assignment scenario descriptions. No production records, software execution, or test outcomes are represented.

| Scenario | Primary agents | Priority / risk score | Confidence | Conflict disposition | Escalation | Expected outcome |
|---|---|---:|---:|---|---|---|
| [CS-01](./CS-01/scenario.md) â€” Insider Trading â€” Pre-Announcement Accumulation | TM + CS | P1 Critical / R90 | C86 | See trace | Critical alert routed for urgent human investigation |
| [CS-02](./CS-02/scenario.md) â€” Market Manipulation â€” Futures Spoofing Pattern | TM | P2 High / R79 | C89 | See trace | High alert for human market-surveillance review |
| [CS-03](./CS-03/scenario.md) â€” Unsuitable Investment Recommendation | CS + TM | P2 High / R73 | C85 | See trace | High alert to suitability review |
| [CS-04](./CS-04/scenario.md) â€” AML â€” Repeated Cash Deposits Across Branches | TM | P1 Critical / R91 | C90 | See trace | Critical alert routed to AML/MLRO for investigation and reporting decision. |
| [CS-05](./CS-05/scenario.md) â€” Information Barrier â€” Confidential M&A Communication | CS | P1 Critical / R87 | C88 | See trace | Critical alert for restricted legal/compliance review |
| [CS-06](./CS-06/scenario.md) â€” Wash Trading â€” Cross-Account Matching | TM | P2 High / R71 | C95 | See trace | High alert for market surveillance |
| [CS-07](./CS-07/scenario.md) â€” Regulatory Change â€” Margin Requirement Impact | RU | P3 Medium / R55 | C95 | See trace | Impact-assessment work item |
| [CS-08](./CS-08/scenario.md) â€” Misleading Marketing â€” Performance and Risk Claims | CS | P1 Critical / R88 | C97 | See trace | Critical alert and human review |
| [CS-09](./CS-09/scenario.md) â€” Sanctions â€” Intermediary Banks and Beneficial Ownership | TM + RU | P1 Critical / R90 | C83 | See trace | Urgent human sanctions review |
| [CS-10](./CS-10/scenario.md) â€” Front-Running â€” Personal Trade Before Client Orders | TM | P1 Critical / R93 | C95 | See trace | Critical alert routed for conduct investigation |
| [CS-11](./CS-11/scenario.md) â€” Cross-Border Personal Data Transfer | CS + RU | P2 High / R75 | C81 | See trace | Human privacy review and migration control |
| [CS-12](./CS-12/scenario.md) â€” Portfolio Concentration â€” Sector Limit Breach | TM | P3 Medium / R58 | C90 | See trace | Medium alert for portfolio compliance review |
| [CS-13](./CS-13/scenario.md) â€” Off-Channel Business Communications | CS | P2 High / R70 | C82 | See trace | High alert for communication-recordkeeping investigation |
| [CS-14](./CS-14/scenario.md) â€” Late Trading â€” Mutual Fund Order Timestamp Mismatch | TM | P1 Critical / R94 | C87 | See trace | Critical alert for investigation |
| [CS-15](./CS-15/scenario.md) â€” Best Execution â€” Order Routing Concentration | TM | P2 High / R77 | C95 | See trace | High alert for best-execution review |
| [CS-16](./CS-16/scenario.md) â€” Research Independence â€” Rating Change Before Offering | CS + TM | P1 Critical / R91 | C84 | See trace | Critical alert for independent review |
| [CS-17](./CS-17/scenario.md) â€” Elder Financial Exploitation Indicators | TM + CS | P1 Critical / R89 | C87 | See trace | Critical human review |
| [CS-18](./CS-18/scenario.md) â€” False Positive â€” Legitimate $450M Institutional Block Trade | TM | P3 candidate suppressed; no alert/escalation / R51 | C100 | See trace | NO ALERT. No human escalation |
| [CS-19](./CS-19/scenario.md) â€” Multi-Jurisdiction Conflict â€” EU Derivative Reporting and Singapore Transfer Controls | RU | P2 High / R75 | C99 | See trace | Authorized source-supported resolution recorded. If transfer safeguard or EMIR scope is not verified, case remains blocked and CS-19 is not complete. |
| [CS-20](./CS-20/scenario.md) â€” Coordinated Scenario â€” Complex Money Laundering through Trade Finance | TM + CS + RU + RG | P1 Critical / R95 | C98 | See trace | All-four-agent coordination; restricted internal exercise report approved; case open for evidence follow-up |

## Special acceptance checks

- **CS-18:** `SUPPRESSED_VERIFIED`, evidence-backed, no alert and no human risk escalation. The audit disposition remains recorded.
- **CS-19:** Authorized, source-supported resolution decision using EMIR Article 9 and Singapore PDPA transfer guidance under explicitly stated exercise assumptions. It does not treat Singapore law as a blanket data-export ban.
- **CS-20:** TM, CS, RU, and RG participate; simulated authorized reviewers record bounded dispositions and approve a restricted internal exercise report. The case remains open; no violation, sanctions match, hold, external transmission, or filing is claimed.

## Shared interpretation rules

1. Each detailed trace contains detection, evidence, agent participation, a complete example MAMP message, reproducible confidence/risk arithmetic, conflict disposition, escalation rationale, RG output, ordered audit entries, and final outcome.
2. Priority/risk scores are design illustrations under MDEC-1.0; they are not calibrated against real labeled data.
3. Regulatory citations are candidate sources for reviewer validation. Assignment-provided scenario assertions are not treated as independently established facts unless the trace explicitly records validated source evidence.
4. If an assumption fails, the case stays open, is re-scored or re-routed, and is not falsely reported as resolved.
