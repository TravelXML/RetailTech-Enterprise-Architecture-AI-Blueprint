---
id: "DGM-031-application-communication"
title: "Application communication"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Application communication

**Diagram concern:** Application communication.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-031-application-communication.mmd](./DGM-031-application-communication.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
