---
title: "Architecture Relationships"
description: "Bidirectional relationship rules for RetailNova architecture objects."
---

# Architecture Relationships

## Purpose

Architecture relationships make it possible to trace business strategy to implementation and assess change impact in both directions.

## Relationship Types

| Relationship | Example |
|---|---|
| Realizes | Capability realizes strategic objective |
| Decomposes | Level 1 capability decomposes into Level 2 and Level 3 capabilities |
| Supports | Application supports capability |
| Owns | Data owner owns data entity |
| Consumes | Application consumes data entity |
| Implements | SBB implements ABB |
| Requires | Work package requires requirement |
| Mitigates | Control mitigates risk |
| Resolves | Work package closes architecture gap |
| Measures | KPI measures objective |

## Bidirectional Traceability

### Forward Trace

Business objective -> capability -> requirement -> ABB -> SBB -> application/technology -> decision -> work package -> project -> KPI.

### Reverse Trace

KPI -> project -> work package -> decision -> application/technology -> SBB -> ABB -> requirement -> capability -> objective.

## Prohibited Relationships

- An application must not be presented as an arbitrary master data owner without domain approval.
- An AI use case must not bypass a risk assessment or model owner.
- An SBB must not claim to realize an ABB without a documented implementation relationship.
- A work package must not lack a business or capability justification.

## Related Artefacts

- [Architecture matrices](../../15-Architecture-Matrices/README.md)
- [Traceability report](../../TRACEABILITY-REPORT.md)
- [Enterprise metamodel](../Enterprise-Metamodel/README.md)
