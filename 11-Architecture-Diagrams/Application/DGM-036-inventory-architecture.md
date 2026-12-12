---
id: "DGM-036-inventory-architecture"
title: "Inventory architecture"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Inventory architecture

**Diagram concern:** Inventory architecture.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-036-inventory-architecture.mmd](./DGM-036-inventory-architecture.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
