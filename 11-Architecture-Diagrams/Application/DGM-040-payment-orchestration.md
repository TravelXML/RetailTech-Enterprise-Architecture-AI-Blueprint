---
id: "DGM-040-payment-orchestration"
title: "Payment orchestration"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Payment orchestration

**Diagram concern:** Payment orchestration.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-040-payment-orchestration.mmd](./DGM-040-payment-orchestration.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
