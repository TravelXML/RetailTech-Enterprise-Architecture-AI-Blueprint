---
id: "DGM-008-customer-journey"
title: "Customer journey"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Customer journey

**Diagram concern:** Customer journey.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-008-customer-journey.mmd](./DGM-008-customer-journey.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
