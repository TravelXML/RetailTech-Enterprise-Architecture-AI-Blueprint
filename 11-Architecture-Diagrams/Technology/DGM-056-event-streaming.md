---
id: "DGM-056-event-streaming"
title: "Event streaming"
status: "Draft"
owner: "Architecture Visualization"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Event streaming

**Diagram concern:** Event streaming.

```mermaid
flowchart LR
  A[Business / External Actor] --> B[RetailNova Service]
  B --> C[Data or Platform Capability]
  C --> D[Operational Outcome]
  classDef accent fill:#ff7a00,stroke:#222,color:#fff;
  class B accent;
```

**Editable source:** [DGM-056-event-streaming.mmd](./DGM-056-event-streaming.mmd)

**Related:** [architecture catalogues](../../14-Architecture-Catalogues/README.md)
