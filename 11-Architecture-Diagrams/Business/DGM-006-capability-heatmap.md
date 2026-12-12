---
id: "DGM-006-capability-heatmap"
title: "Capability heatmap"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Capability heatmap

**Diagram concern:** Capability heatmap.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-006-capability-heatmap.mmd](./DGM-006-capability-heatmap.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
