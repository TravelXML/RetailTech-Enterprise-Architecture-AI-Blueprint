---
id: "DGM-011-order-to-cash"
title: "Order-to-cash"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Order-to-cash

**Diagram concern:** Order-to-cash.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-011-order-to-cash.mmd](./DGM-011-order-to-cash.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
