---
id: "DGM-051-observability-architecture"
title: "Observability architecture"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Observability architecture

**Diagram concern:** Observability architecture.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-051-observability-architecture.mmd](./DGM-051-observability-architecture.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
