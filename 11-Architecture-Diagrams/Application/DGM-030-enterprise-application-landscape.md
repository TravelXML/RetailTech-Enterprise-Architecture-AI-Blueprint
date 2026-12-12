---
id: "DGM-030-enterprise-application-landscape"
title: "Enterprise application landscape"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Enterprise application landscape

**Diagram concern:** Enterprise application landscape.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-030-enterprise-application-landscape.mmd](./DGM-030-enterprise-application-landscape.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
