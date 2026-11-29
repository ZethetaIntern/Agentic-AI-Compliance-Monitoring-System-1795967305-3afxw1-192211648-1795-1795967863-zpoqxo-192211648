# Decision Tree: Conflict, Missing Evidence and Jurisdiction

**Version:** 1.0  
**Date:** 2026-11-29

```mermaid
%% Title: Evidence conflict and uncertainty route
%% Version: 1.0 | Date: 2026-11-29
flowchart TD
  A[Agents/evidence disagree or required evidence missing] --> B{Identity, integrity and authorization valid?}
  B -- No --> C[Quarantine; security/source incident; preserve hashes]
  B -- Yes --> D[Classify conflict C01-C12; preserve both positions]
  D --> E{Cross-jurisdiction or regulatory interpretation?}
  E -- Yes --> F[RU source packet: authority, version, scope, effective date]
  F --> G[T3 Legal/Reg Affairs review; validate sources and facts]
  G --> H{Authorized resolution recorded?}
  H -- No --> I[Keep P2 minimum; T4 if material; remain open]
  H -- Yes --> J[Record resolved disposition, rationale, and sources]
  E -- No --> K{Can deterministic evidence reconciliation resolve?}
  K -- Yes --> L[Recompute MDEC from unique verified evidence]
  K -- No --> M[Mark UNRESOLVED; route T2/T3 by risk and confidence]
  L --> N{C < 40 and S >= 70?}
  M --> N
  N -- Yes --> O[T3 review; never suppress or downgrade]
  N -- No --> P[Apply D4 risk-tier rules]
  O --> Q[Audit full chain; re-evaluate case]
  P --> Q
  J --> Q
  I --> Q
```

**Legend:** `UNRESOLVED` is a state requiring review, not a completed scenario outcome for CS-19. No machine tie-break decides law. **Version 1.0; 2026-11-29.**
