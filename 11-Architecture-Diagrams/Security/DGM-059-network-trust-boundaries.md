---
id: "DGM-059-network-trust-boundaries"
title: "Network trust boundaries"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Network trust boundaries

**Diagram concern:** Network trust boundaries.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-059-network-trust-boundaries.mmd](./DGM-059-network-trust-boundaries.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
