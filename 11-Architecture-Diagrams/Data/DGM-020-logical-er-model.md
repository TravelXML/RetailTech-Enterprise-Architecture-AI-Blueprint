---
id: "DGM-020-logical-er-model"
title: "Logical ER model"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Logical ER model

**Diagram concern:** Logical ER model.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-020-logical-er-model.mmd](./DGM-020-logical-er-model.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
