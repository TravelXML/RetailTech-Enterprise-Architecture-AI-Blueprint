---
title: "Content Metamodel"
description: "Document, artefact and building-block metadata model for the RetailNova architecture repository."
---

# Content Metamodel

## Purpose

The Content Metamodel defines the repository documents and metadata required to distinguish TOGAF deliverables, architecture artefacts and implementation evidence.

## Content Types

| Type | Meaning | Example |
|---|---|---|
| Deliverable | Formal approved architecture package | Architecture Vision |
| Artefact | Structured evidence or model | Capability catalogue |
| Building block | Reusable capability or implementation | ABB-012 or SBB-012 |
| Decision | Recorded technology or architecture choice | ADR-009 |
| Requirement | Controlled business or technical need | REQ-034 or NFR-001 |
| Contract | Implementation obligations | Architecture contract |
| Exception | Approved deviation with expiry | EXC-001 |
| Record | Governance evidence | ARB minutes |

## Metadata Requirements

Every substantive document should include:

- Stable ID
- Title
- Version
- Status
- Decision or document owner
- Classification
- Architecture domain
- ADM phase where applicable
- Related capabilities
- Related requirements
- Related building blocks
- Last review date

## Document Lifecycle

- Draft
- Review
- Approved
- Active
- Superseded
- Retired

## Example Metadata

```yaml
id: ADR-EXAMPLE
title: Distributed Inventory Reservation Strategy
version: "1.0"
status: Approved
owner: Retail Platform Architecture
classification: Public - Illustrative
architecture_domain: Application
adm_phase: Phase-C
related_capabilities:
  - CAP-021
related_requirements:
  - REQ-034
related_building_blocks:
  - ABB-012
last_reviewed: 2026-12-12
```

## Related Artefacts

- [Naming conventions](../Naming-Conventions/README.md)
- [Architecture templates](../../12-Architecture-Templates/Template-Index/README.md)
