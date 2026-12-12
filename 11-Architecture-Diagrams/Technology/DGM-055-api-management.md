---
id: "DGM-055-api-management"
title: "API management"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# API management

**Diagram concern:** API management.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-055-api-management.mmd](./DGM-055-api-management.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
