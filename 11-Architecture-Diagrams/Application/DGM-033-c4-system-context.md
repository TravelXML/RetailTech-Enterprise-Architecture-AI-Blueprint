---
id: "DGM-033-c4-system-context"
title: "C4 system context"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# C4 system context

**Diagram concern:** C4 system context.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-033-c4-system-context.mmd](./DGM-033-c4-system-context.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
