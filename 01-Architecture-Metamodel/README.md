---
title: "Architecture Metamodel"
description: "RetailNova enterprise architecture metamodel, identifier conventions, object relationships, taxonomy and architecture methodology."
---

# Architecture Metamodel

## Purpose

The Architecture Metamodel defines the reusable concepts, identifiers and relationships used throughout the RetailNova Enterprise Architecture repository. It provides one shared vocabulary for strategy, business architecture, data, applications, technology, requirements, governance and enterprise AI.

The metamodel supports TOGAF 10 architecture practice while remaining a practical implementation tailored to RetailNova. It is not intended to reproduce proprietary TOGAF publications or define a mandatory external certification model.

## Metamodel Scope

| Architecture layer | Representative objects | Representative relationships |
|---|---|---|
| Motivation | Business objective, strategic driver, stakeholder concern | Objective is realized by capability; driver motivates objective |
| Business | Capability, value stream, process, service, role, organization | Capability supports objective; process realizes capability |
| Information | Data domain, entity, data product, owner, contract | Entity is owned by system; service consumes entity |
| Application | Application, component, interface, service | Application supports capability; interface exchanges data |
| Technology | Platform, service, infrastructure, device, network | Application deploys on platform; platform uses technology standard |
| Governance | Principle, decision, risk, control, exception | Decision realizes requirement; control mitigates risk |
| Delivery | Gap, work package, project, KPI | Work package closes gap; project realizes work package |
| AI | Use case, model, agent, tool, risk assessment | Use case realizes capability; agent uses authorized tools |

## Core Relationship Chain

```mermaid
flowchart LR
  OBJ[Business objective] --> CAP[Business capability]
  CAP --> PROC[Business process]
  PROC --> REQ[Architecture requirement]
  REQ --> ABB[Architecture Building Block]
  ABB --> SBB[Solution Building Block]
  SBB --> APP[Application or platform]
  APP --> ADR[Architecture decision]
  ADR --> WP[Work package]
  WP --> PRJ[Project]
  PRJ --> KPI[Business KPI]
```

## Identifier Conventions

| Object | Identifier format | Example |
|---|---|---|
| Business objective | OBJ-001 | OBJ-001 |
| Business driver | DRV-001 | DRV-001 |
| Business capability | CAP-001 | CAP-021 |
| Business process | PROC-001 | PROC-003 |
| Requirement | REQ-001 | REQ-034 |
| Non-functional requirement | NFR-001 | NFR-001 |
| Data entity | DATA-001 | DATA-015 |
| Application | APP-001 | APP-014 |
| Technology | TECH-001 | TECH-006 |
| Architecture principle | PRIN-001 | PRIN-001 |
| Architecture Building Block | ABB-001 | ABB-012 |
| Solution Building Block | SBB-001 | SBB-012 |
| Architecture decision | ADR-001 | ADR-009 |
| Work package | WP-001 | WP-001 |
| Project | PRJ-001 | PRJ-014 |
| Architecture risk | RISK-001 | RISK-001 |
| Security control | CTRL-001 | CTRL-001 |
| KPI | KPI-001 | KPI-001 |
| AI use case | AI-UC-001 | AI-UC-001 |
| AI agent | AGENT-001 | AGENT-001 |
| AI model | MODEL-001 | MODEL-001 |
| Architecture gap | GAP-001 | GAP-001 |
| Architecture exception | EXC-001 | EXC-001 |

Identifiers are immutable once published. Superseded objects retain their identifier and receive a lifecycle status such as Proposed, Approved, Active, Deprecated or Retired. Reuse is preferred to renumbering.

## Object Lifecycle

1. **Proposed**: The object exists for review but is not an approved architecture baseline.
2. **Assessed**: Evidence, owner and relationships have been checked.
3. **Approved**: The Architecture Review Board or accountable decision owner has approved the object.
4. **Active**: The object is used by implementation or operations.
5. **Deprecated**: The object remains visible for migration and traceability but is not preferred for new work.
6. **Retired**: The object is no longer used and remains in the repository for history and audit.

## Metamodel Rules

- An architecture object must have a unique identifier, owner, status and lifecycle review date.
- Relationships must point to existing objects rather than repeating business descriptions.
- ABBs describe reusable architectural capabilities; SBBs describe concrete RetailNova implementations.
- Applications and technologies are not master data owners unless the repository explicitly records that ownership.
- Financial, inventory and pricing actions require deterministic policy and authorization outside an AI model.
- Fictional sample data must not be interpreted as a production benchmark or achieved result.
- Links must use stable repository-relative paths.

## Subfolders

- [Architecture Method](Architecture-Method/README.md)
- [Enterprise Metamodel](Enterprise-Metamodel/README.md)
- [Content Metamodel](Content-Metamodel/README.md)
- [Architecture Relationships](Architecture-Relationships/README.md)
- [Architecture Taxonomy](Architecture-Taxonomy/README.md)
- [Naming Conventions](Naming-Conventions/README.md)

## Related Repository Components

- [Enterprise assumptions](../00-Enterprise-Context/Sample-Data/retailnova-assumptions.yaml)
- [Architecture principles](../03-Reference-Library/Architecture-Principles/principles.csv)
- [Architecture catalogues](../14-Architecture-Catalogues/README.md)
- [Architecture matrices](../15-Architecture-Matrices/README.md)
- [Traceability report](../TRACEABILITY-REPORT.md)
- [TOGAF ADM](../09-TOGAF-ADM/README.md)
