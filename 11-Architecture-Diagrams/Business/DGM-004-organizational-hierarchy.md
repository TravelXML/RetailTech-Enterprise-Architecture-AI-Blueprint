---
id: "DGM-004-organizational-hierarchy"
title: "Organizational hierarchy"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Organizational hierarchy

**Diagram concern:** Organizational hierarchy.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-004-organizational-hierarchy.mmd](./DGM-004-organizational-hierarchy.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
