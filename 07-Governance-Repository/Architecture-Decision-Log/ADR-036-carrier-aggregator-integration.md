---
id: "ADR-036"
title: "Carrier Aggregator Integration Strategy"
status: "Evaluated"
owner: "Architecture Review Board"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"
architecture_domain: "Integration"
adm_phase: "Phase-C"
related_capabilities:
  - CAP-067
  - CAP-068
related_requirements:
  - REQ-067
related_building_blocks:
  - ABB-041
---

# ADR-036: Carrier Aggregator Integration Strategy

## Context

RetailNova requires label generation, carrier allocation, pickup scheduling, tracking and delivery exception handling across stores, fulfilment centres and 12 countries.

Shipway and Shiprocket are possible shipping aggregation options in supported regions. Direct carrier APIs may be required for contracted, high-volume or cross-border routes.

## Problem

A provider-specific integration could spread carrier status models, credentials, retry behavior and data formats across OMS, WMS and TMS. This would make carrier migration and reconciliation difficult.

## Options Considered

1. Integrate Shipway or Shiprocket directly with OMS and WMS.
2. Use the TMS with direct integrations for every carrier.
3. Use a vendor-neutral Carrier Integration Layer with provider adapters and a canonical internal contract.

## Decision

Adopt option 3. The TMS remains shipment system of record. Shipway and Shiprocket are evaluated behind provider adapters. The adapters implement canonical shipment operations and normalized events.

## Decision Drivers

- Vendor replaceability
- Idempotent label and shipment creation
- Reconciliation
- Regional carrier coverage
- Webhook reliability
- Security and data residency
- Exit strategy
- Direct carrier fallback

## Consequences

- Carrier API changes remain isolated in provider adapters.
- TMS controls shipment state and carrier policy.
- An adapter operation may require mapping and reconciliation work.
- Provider selection remains a commercial and operational decision.
- A provider does not receive unrestricted access to RetailNova inventory or order systems.

## Risks and Mitigations

| Risk | Mitigation |
|---|---|
| Provider webhook loss | Polling and reconciliation |
| Duplicate shipment or label | Idempotency key and provider reference mapping |
| Out-of-order tracking events | Monotonic normalized state rules |
| Credential compromise | Secret vault, least privilege and rotation |
| Address data exposure | Classification, masking and regional controls |
| Vendor lock-in | Canonical API and adapter interfaces |

## Unsuitability

This approach becomes unsuitable if a carrier requires transaction behavior that cannot be represented in a canonical contract or if integration latency is insufficient for a real-time fulfillment process. In that case, the direct carrier adapter must be reassessed under a specific ADR.

## Related Artefacts

- [Carrier Integration Architecture](../../02-Architecture-Landscape/Integration-Architecture/carrier-integration.md)
- [Carrier Provider Catalogue](../../14-Architecture-Catalogues/carrier-provider-catalogue.md)
- [Carrier allocation process](../../09-TOGAF-ADM/Phase-B-Business-Architecture/carrier-allocation.md)
