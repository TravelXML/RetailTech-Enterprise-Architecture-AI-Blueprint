---
id: "DGM-001-enterprise-context"
title: "Enterprise context"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Enterprise context

**Diagram concern:** Enterprise context.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-001-enterprise-context.mmd](./DGM-001-enterprise-context.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
