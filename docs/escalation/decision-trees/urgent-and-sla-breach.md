# Decision Tree: Urgent Action and Missed SLA

**Version:** 1.0  
**Date:** 2026-11-29

```mermaid
%% Title: Urgent case action and response deadline handling
%% Version: 1.0 | Date: 2026-11-29
flowchart TD
  A[Potential urgent case or P1/P2 deadline] --> B{Evidence supports immediate safety/control concern?}
  B -- No/uncertain --> C[Keep priority based on MDEC; request human validation]
  B -- Yes --> D[Set P1; route T3/T4; preserve uncertainty]
  D --> E{Does action require external/legal or funds-control authority?}
  E -- Yes --> F[Authorized human reviews source and delegated policy]
  E -- No --> G[Reviewer chooses reversible internal containment]
  F --> H{Authorized approval and required dual control?}
  H -- No --> I[Do not execute; seek approver; retain queue and escalate]
  H -- Yes --> J[Execute through separate controlled system]
  G --> J
  C --> K{Reviewer ACK by SLA?}
  I --> K
  J --> L[Record decision, action ID, evidence, actor, timestamp]
  K -- No --> M[Page backup; re-escalate one tier; preserve original deadline]
  K -- Yes --> N[Reviewer takes ownership; decision package retained]
  M --> L
  N --> L
```

**Legend:** Agents do not hold/release funds or file reports. Human action authority is defined by bank delegation, not inferred from a score. **Version 1.0; 2026-11-29.**
