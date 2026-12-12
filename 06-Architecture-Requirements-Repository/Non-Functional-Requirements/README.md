---
id: "NFR-CATALOGUE"
title: "RetailNova NFR Catalogue"
status: "Approved"
owner: "Solution Architecture"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# RetailNova Non-Functional Requirements

## Capacity model
- Sustained: normal daily demand of 350,000 orders.
- Peak: up to 1 million daily orders.
- Burst: capacity must absorb event bursts and preserve accepted state.

## Critical targets
- 99.99% store checkout availability
- 99.95% eCommerce availability
- Product search p95 below 200 ms
- Inventory lookup p95 below 150 ms
- Inventory event propagation p99 below 5 seconds
- Peak order intake 500 orders/second
- Critical commerce RTO 15 minutes
- Critical commerce RPO 1 minute
- Zero duplicate payment captures
- Policy-validated and auditable AI financial actions

## Measurement boundaries
Each target is measured at a documented service boundary under defined workload assumptions. Targets are design objectives, not guaranteed operational performance.

## Target catalogue
[Target SLO catalogue](target-slo-catalogue.csv)

