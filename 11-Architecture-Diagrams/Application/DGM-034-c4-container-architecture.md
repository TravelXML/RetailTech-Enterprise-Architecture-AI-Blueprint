---
id: "DGM-034-c4-container-architecture"
title: "C4 container architecture"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# C4 container architecture

**Diagram concern:** C4 container architecture.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-034-c4-container-architecture.mmd](./DGM-034-c4-container-architecture.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
