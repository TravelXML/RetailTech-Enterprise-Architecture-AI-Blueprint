---
id: "DGM-046-network-topology"
title: "Network topology"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Network topology

**Diagram concern:** Network topology.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-046-network-topology.mmd](./DGM-046-network-topology.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
