# Retention and Legal Hold Policy Design

**Deliverable:** D7 — retention policy  
**Version:** 1.0  
**Date:** 2026-11-29  
**Status:** Design proposal; deployment schedule requires legal approval

## Policy rules

Retention is assigned per record class, regulated entity, business activity, jurisdiction, and applicable legal basis. Do not apply one global 7–10 year duration to every log and evidence object. The minimums below are authoritative-source examples, not a determination that a rule applies to this system or entity. Counsel must approve the actual schedule, reconcile overlapping regimes and privacy obligations, and document the governing rule and start event for each class.

| Record class / jurisdiction | Source-grounded example | Design handling |
|---|---|---|
| U.S. broker-dealer books and records | SEC Rule 17a-4 specifies different periods for different record types, including three-year and six-year categories. [Current eCFR text](https://www.ecfr.gov/current/title-17/chapter-II/part-240/section-240.17a-4) | Map each record to the applicable paragraph and start date; do not infer one period for all agent logs. |
| FINRA member records | FINRA Rule 4511 provides a six-year default where no other FINRA rule or applicable Exchange Act rule specifies a period; Rule 4512 separately addresses account information. [Rule 4511](https://www.finra.org/rules-guidance/rulebooks/finra-rules/4511) | Applicability and record classification reviewed by member counsel. |
| OFAC transaction / blocked-property records | 31 CFR §501.601 generally requires covered transaction records for at least 10 years; blocked-property records are retained while blocked and for at least 10 years after unblocking. [2025 final rule](https://ofac.treasury.gov/media/934131/download), [OFAC overview](https://ofac.treasury.gov/system/files/2026-06/20260601_ofac_intro.pdf) | Apply only to records within scope; maintain blocked-property hold/status lineage. |
| India PMLA records | PMLA section 12 distinguishes transaction records and client identity/account files and states five-year periods with different triggering events. [India Code PMLA](https://www.indiacode.nic.in/handle/123456789/2036) | Verify current amendments, reporting-entity status, rules, record type, and date trigger with Indian counsel before configuring. |
| RBI KYC controls | RBI replaced the 2016 KYC Direction with directions applicable by regulated-entity category in 2025; the commercial-bank direction is one such source. [RBI Commercial Banks KYC Directions, 2025](https://rbi.org.in/Scripts/BS_ViewMasDirections.aspx?id=13141), [RBI circular on replacement](https://www.rbi.org.in/Scripts/BS_CircularIndexDisplay.aspx?Id=13171) | Resolve entity-specific direction and amendments; do not cite the repealed 2016 instrument as current. |
| EU personal data | GDPR storage limitation requires identifiable personal data to be kept no longer than necessary for its purpose, subject to the Regulation's stated exceptions. [GDPR Article 5](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng) | Document purpose, lawful basis, minimization, review interval, and any applicable sector-specific duty. |
| Singapore personal data | PDPA transfer limitation and retention obligations are not a single blanket duration; PDPC guidance addresses comparable protection for transfers and cessation of retention when purpose/legal or business need ends. [PDPC Advisory Guidelines](https://www.pdpc.gov.sg/-/media/Files/PDPC/PDF-Files/Advisory-Guidelines/AG-on-Key-Concepts/Advisory-Guidelines-on-Key-Concepts-in-the-PDPA-17-May-2022.pdf) | Apply legal review to transfer and retention purposes; specify approved safeguards and deletion criteria. |

SEC/FINRA examples apply only where the relevant regulated entity, record, and activity are in scope. The PMLA/RBI examples are India-specific and entity-dependent. This table is intentionally not a complete legal inventory for all seven requested regulators.

## Classes and lifecycle

At minimum maintain distinct schedules for (a) source transaction and communication evidence, (b) finding and case records, (c) agent messages and operational logs, (d) human decisions and overrides, (e) regulatory-source snapshots and validation records, (f) reports and delivery evidence, (g) access/security events, and (h) backups and derived analytics. Each schedule records owner, jurisdictions, trigger event, approved duration, basis/source, review date, deletion method, and hold state.

Deletion is controlled, logged, and propagated to replicas, indexes, and eligible derived copies. Where a rule requires preservation, preserve only the necessary record classes. A legal hold records authority, scope, custodian, issue/release dates, review owner, and affected stores; it suspends otherwise scheduled deletion until an authorized release. Holds are reviewed periodically and release re-enables the approved deletion schedule. Backups expire through a documented cycle, with held objects handled through a controlled preservation mechanism.

## Approval and unresolved work

Before implementation, legal/privacy owners must approve a jurisdiction-by-record-class schedule, including conflicts between retention and data-minimization duties, cross-border access, litigation/regulatory holds, and regulator-specific recordkeeping. The assignment's suggested 7–10 years is not applied indiscriminately. No actual retention configuration or deletion process is claimed as implemented.
