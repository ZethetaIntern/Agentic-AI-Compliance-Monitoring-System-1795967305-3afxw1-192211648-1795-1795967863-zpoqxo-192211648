# Decision Tree: Risk and Priority Escalation

**Version:** 1.1  
**Date:** 2026-11-29

```mermaid
%% Title: Risk score to human escalation tier
%% Version: 1.1 | Date: 2026-11-29
flowchart TD
  A[Validated finding received] --> B{Integrity mismatch?}
  B -- Yes --> S[Quarantine evidence; security incident; T3/T4 by impact]
  B -- No --> C{Urgent hard trigger or R >= 85?}
  C -- Yes --> T4[T4 Director/CCO; P1; T3 executes]
  C -- No --> C1{C < 40 and S >= 70?}
  C1 -- Yes --> T3U[T3 high-impact uncertainty; at least P2]
  C1 -- No --> D{R 70-84 or conflict or material missing data?}
  D -- Yes --> T3[T3 Manager / specialist; P2]
  D -- No --> E{R 50-69 or C < 60 with R >= 25?}
  E -- Yes --> T2[T2 Senior Analyst; second-person review]
  E -- No --> F{R 25-49 and C >= 60?}
  F -- Yes --> T1[T1 Analyst; validate and disposition]
  F -- No --> G[Informational/no alert under policy; retain required audit]
  T1 --> H{Deadline met and evidence complete?}
  T2 --> H
  T3 --> H
  T3U --> H
  T4 --> H
  H -- No --> I[Notify backup; re-escalate by priority SLA]
  H -- Yes --> J[Record reviewer action and reason]
  I --> J
```

**Legend:** R=risk score, C=confidence, S=impact factor. The C<40 and S>=70 rule takes precedence over lower risk-score branches and routes to at least T3/P2. Risk bands and hard triggers are defined in MDEC and D4. An alert is a review signal, not a legal finding. **Version 1.1; 2026-11-29.**
