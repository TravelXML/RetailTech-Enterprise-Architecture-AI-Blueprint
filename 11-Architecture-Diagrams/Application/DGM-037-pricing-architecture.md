---
id: "DGM-037-pricing-architecture"
title: "Pricing architecture"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Pricing architecture

**Diagram concern:** Pricing architecture.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-037-pricing-architecture.mmd](./DGM-037-pricing-architecture.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
