---
id: "ADR-013"
title: "Offline POS Synchronisation"
status: "Approved"
owner: "Architecture Review Board"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Offline POS Synchronisation

## Context
RetailNova requires a governed and reversible decision for offline pos synchronisation.

## Options considered
1. Adopt the proposed target pattern.
2. Retain the baseline pattern for a bounded transition period.
3. Defer the decision while documenting capability gaps.

## Decision
Adopt the first option, with phased implementation and measurable exit criteria.

## Consequences
This improves architectural consistency but requires investment, operational guardrails and periodic review.

## Related artefacts
- [Architecture principles](../../03-Reference-Library/Architecture-Principles/principles.csv)
- [ABBs](../../05-Solutions-Landscape/Architecture-Building-Blocks/abb-catalogue.csv)

