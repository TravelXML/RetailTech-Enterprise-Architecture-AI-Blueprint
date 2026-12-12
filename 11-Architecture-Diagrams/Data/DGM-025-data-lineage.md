---
id: "DGM-025-data-lineage"
title: "Data lineage"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Data lineage

**Diagram concern:** Data lineage.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-025-data-lineage.mmd](./DGM-025-data-lineage.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
