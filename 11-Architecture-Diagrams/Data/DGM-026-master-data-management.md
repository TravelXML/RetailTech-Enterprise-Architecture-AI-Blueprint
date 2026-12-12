---
id: "DGM-026-master-data-management"
title: "Master data management"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Master data management

**Diagram concern:** Master data management.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-026-master-data-management.mmd](./DGM-026-master-data-management.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
