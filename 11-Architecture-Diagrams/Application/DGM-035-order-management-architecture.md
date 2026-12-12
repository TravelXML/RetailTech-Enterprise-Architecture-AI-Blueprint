---
id: "DGM-035-order-management-architecture"
title: "Order management architecture"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Order management architecture

**Diagram concern:** Order management architecture.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-035-order-management-architecture.mmd](./DGM-035-order-management-architecture.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
