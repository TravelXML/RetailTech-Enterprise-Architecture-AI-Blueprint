---
id: "DGM-038-product-catalogue-architecture"
title: "Product catalogue architecture"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Product catalogue architecture

**Diagram concern:** Product catalogue architecture.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-038-product-catalogue-architecture.mmd](./DGM-038-product-catalogue-architecture.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
