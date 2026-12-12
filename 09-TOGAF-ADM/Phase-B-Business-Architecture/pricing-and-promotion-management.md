---
id: "PROC-016"
title: "Pricing and promotion management"
status: "Baseline/Target"
owner: "Supply Chain Process Owner"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Pricing and promotion management

## Actors
Primary process owner, customer or trading partner, operations staff, system services and control functions.

## Trigger
Scheduled or user-initiated event

## Main flow
1. Receive and validate request.
2. Check applicable policy and authorization.
3. Execute the deterministic state transition.
4. Publish an auditable business event.
5. Notify the appropriate party and update the operational view.

## Alternative and exception flows
Duplicate request: return the prior result by idempotency key. Invalid data: reject with structured error contract. Dependency failure: queue, retry and escalate after SLA breach.

## Business rules
Only the identified system of record may modify authoritative state. Financial and high-risk actions require separation of duties.
