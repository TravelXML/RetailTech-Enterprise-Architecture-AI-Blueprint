---
id: "DGM-066-llm-gateway"
title: "LLM gateway"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# LLM gateway

**Diagram concern:** LLM gateway.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-066-llm-gateway.mmd](./DGM-066-llm-gateway.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
