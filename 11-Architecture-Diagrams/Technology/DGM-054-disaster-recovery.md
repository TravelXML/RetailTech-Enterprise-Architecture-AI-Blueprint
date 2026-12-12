---
id: "DGM-054-disaster-recovery"
title: "Disaster recovery"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Disaster recovery

**Diagram concern:** Disaster recovery.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-054-disaster-recovery.mmd](./DGM-054-disaster-recovery.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
