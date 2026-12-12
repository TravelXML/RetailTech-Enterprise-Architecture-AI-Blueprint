---
id: "DGM-032-application-interaction"
title: "Application interaction"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Application interaction

**Diagram concern:** Application interaction.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-032-application-interaction.mmd](./DGM-032-application-interaction.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
