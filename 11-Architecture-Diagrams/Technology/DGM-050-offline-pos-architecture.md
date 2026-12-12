---
id: "DGM-050-offline-pos-architecture"
title: "Offline POS architecture"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Offline POS architecture

**Diagram concern:** Offline POS architecture.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-050-offline-pos-architecture.mmd](./DGM-050-offline-pos-architecture.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
