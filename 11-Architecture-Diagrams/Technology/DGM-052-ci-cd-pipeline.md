---
id: "DGM-052-ci-cd-pipeline"
title: "CI/CD pipeline"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# CI/CD pipeline

**Diagram concern:** CI/CD pipeline.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-052-ci-cd-pipeline.mmd](./DGM-052-ci-cd-pipeline.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
