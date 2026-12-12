---
id: "DGM-048-multi-region-deployment"
title: "Multi-region deployment"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Multi-region deployment

**Diagram concern:** Multi-region deployment.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-048-multi-region-deployment.mmd](./DGM-048-multi-region-deployment.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
