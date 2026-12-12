---
id: "DGM-024-data-lifecycle"
title: "Data lifecycle"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Data lifecycle

**Diagram concern:** Data lifecycle.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-024-data-lifecycle.mmd](./DGM-024-data-lifecycle.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
