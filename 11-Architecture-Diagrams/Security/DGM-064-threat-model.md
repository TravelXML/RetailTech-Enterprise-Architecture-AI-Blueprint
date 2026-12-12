---
id: "DGM-064-threat-model"
title: "Threat model"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Threat model

**Diagram concern:** Threat model.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-064-threat-model.mmd](./DGM-064-threat-model.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
