---
id: "DGM-044-erp-integration"
title: "ERP integration"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# ERP integration

**Diagram concern:** ERP integration.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-044-erp-integration.mmd](./DGM-044-erp-integration.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
