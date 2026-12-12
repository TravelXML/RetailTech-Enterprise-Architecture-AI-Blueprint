---
title: "Enterprise Metamodel"
description: "Enterprise object model for RetailNova motivation, business, information, application and technology architecture."
---

# Enterprise Metamodel

## Purpose

The Enterprise Metamodel defines how strategy and operational architecture objects connect across RetailNova.

## Core Object Groups

### Motivation

- Strategic objective
- Business driver
- Stakeholder
- Concern
- Architecture principle
- Risk
- KPI

### Business

- Business capability
- Value stream
- Business process
- Business service
- Organization
- Actor
- Business role
- Control

### Information

- Data domain
- Data entity
- Canonical data model
- Data product
- Data owner
- Data steward
- Data contract

### Application

- Application portfolio item
- Component
- Interface
- API
- Event
- Integration dependency

### Technology

- Cloud platform
- Cluster
- Data platform
- Network zone
- Store edge service
- Observability service
- Technology standard

## Ownership Rules

- A data owner is accountable for authorized use and classification.
- A technical owner is accountable for service operation.
- A solution architect is responsible for defining the conforming implementation.
- A model owner is accountable for AI model approval, monitoring and retirement.

## Relationship Example

```mermaid
flowchart LR
  Obj[OBJ strategic objective] --> Cap[CAP business capability]
  Cap --> Proc[PROC business process]
  Proc --> Req[REQ requirement]
  Req --> Abb[ABB reusable capability]
  Abb --> Sbb[SBB concrete implementation]
  Sbb --> App[APP application]
```

## Related Artefacts

- [Identifier conventions](../Naming-Conventions/README.md)
- [Relationships](../Architecture-Relationships/README.md)
- [Architecture catalogues](../../14-Architecture-Catalogues/README.md)
