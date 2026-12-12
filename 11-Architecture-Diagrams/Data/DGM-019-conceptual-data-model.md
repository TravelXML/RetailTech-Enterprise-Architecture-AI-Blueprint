---
id: "DGM-019-conceptual-data-model"
title: "Conceptual data model"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Conceptual data model

**Diagram concern:** Conceptual data model.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-019-conceptual-data-model.mmd](./DGM-019-conceptual-data-model.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
