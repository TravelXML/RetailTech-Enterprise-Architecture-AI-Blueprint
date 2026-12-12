---
title: "Carrier and Shipping Aggregator Integration"
description: "RetailNova architecture for integrating carriers, Shipway, Shiprocket and other shipping aggregators through a vendor-neutral carrier integration layer."
status: "Target"
owner: "Logistics Platform Architecture"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"
---

# Carrier and Shipping Aggregator Integration

## Purpose

Integrate physical carriers and shipping aggregation platforms without making OMS, WMS or TMS depend directly on a vendor's API model.

Illustrative provider candidates include **Shipway** and **Shiprocket**. They are treated as external integrations, not as RetailNova master systems.

## Architecture Decision

RetailNova uses a **Carrier Integration Layer** with an adapter per provider or carrier. The TMS remains the system responsible for:

- shipment planning
- carrier selection policy
- address validation workflow
- label request and cancellation
- pickup scheduling
- tracking aggregation
- delivery exceptions
- proof of delivery
- carrier cost and performance records
- retry and reconciliation

Shipway or Shiprocket may provide a carrier aggregation, label, tracking or notification capability, but must not become the authoritative owner of RetailNova order or shipment state.

## Integration Patterns

- REST APIs for label creation, shipment creation and rate calculation
- Webhooks or polling for carrier status updates
- Idempotency keys for shipment creation and label purchase
- Transactional outbox from TMS shipment state changes
- Provider adapters behind an anti-corruption layer
- Retry with exponential backoff for timeouts and throttling
- Dead-letter queue for repeated provider failures
- Canonical internal carrier events
- Provider status mapping into one normalized lifecycle
- Daily reconciliation between provider, TMS and financial records

## Canonical Internal Events

- ShipmentCreated
- ShippingLabelRequested
- ShippingLabelIssued
- PickupScheduled
- ShipmentInTransit
- ShipmentDelayed
- DeliveryExceptionRaised
- ProofOfDeliveryReceived
- ShipmentCancelled
- ShipmentReconciled

## Provider Adapter Responsibilities

| Responsibility | RetailNova requirement |
|---|---|
| Authentication | Store credentials in Secrets Manager; rotate regularly |
| Address and package mapping | Translate canonical shipment data to provider format |
| Label generation | Persist label reference and shipment mapping |
| Tracking | Normalize provider tracking codes and statuses |
| Webhooks | Verify signatures, deduplicate and use correlation IDs |
| Status polling | Recover missed or delayed webhook events |
| Cancellation | Require authorized cancellation and retain audit evidence |
| Cost | Reconcile charges, taxes and refunds against shipment records |
| Failure handling | Use DLQ and replay only after provider and address validation |

## Example Provider Model

| Provider role | Illustration | Recommended architecture use |
|---|---|---|
| Shipway | Shipping aggregator and operations platform candidate | Adapter behind Carrier Integration Layer |
| Shiprocket | Indian shipping aggregator candidate | Adapter behind Carrier Integration Layer |
| Direct carrier API | Carrier-specific transport integration | Adapter for contractual or high-volume routes |
| RetailNova TMS | Authoritative shipment planning system | System of record for planned and fulfilled shipments |

The repository does not claim that every provider supports the same capability or region. Exact APIs, pricing, cancellation rules and availability require vendor and contract review.

## Webhook Reliability

- Validate event signature or approved authentication mechanism.
- Use provider event ID for idempotency.
- Normalize provider status before publishing internal events.
- Preserve out-of-order events without incorrectly moving shipment state backwards.
- Maintain a delayed polling reconciliation job.
- Record provider payload in restricted temporary storage when required for operations and audit.

## Security

- OAuth or API token credentials only in secrets management
- Least-privilege provider accounts
- Restrict carrier portal access by role
- Encrypt tracking, address and label data
- Mask personal address details in logs
- Prevent provider payload content from becoming prompt or tool content without sanitization

## Failure Scenarios

| Failure | Response |
|---|---|
| Provider unavailable | Queue request and retry with exponential backoff |
| Invalid address | Return structured validation failure to TMS |
| Duplicate label request | Return existing provider shipment by idempotency key |
| Webhook missed | Poll provider or reconcile on schedule |
| Out-of-order tracking event | Apply monotonic normalized-state rules |
| Provider status unknown | Preserve unknown state and create exception work item |
| Credential revoked | Use degraded direct carriers or pause shipment creation |

## Governance

Before selection, the Architecture Review Board should assess vendor lock-in, data residency, supported countries, carrier coverage, webhook reliability, label and tracking consistency, cancellation policy, cost transparency, data protection and exit migration effort.

## Related Artefacts

- [TMS application](../../14-Architecture-Catalogues/application-portfolio.csv)
- [Carrier allocation process](../../09-TOGAF-ADM/Phase-B-Business-Architecture/carrier-allocation.md)
- [Proof of delivery process](../../09-TOGAF-ADM/Phase-B-Business-Architecture/proof-of-delivery.md)
- [Reverse logistics process](../../09-TOGAF-ADM/Phase-B-Business-Architecture/reverse-logistics.md)
