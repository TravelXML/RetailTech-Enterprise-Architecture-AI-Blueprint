---
title: "RetailNova Sample Data"
description: "Synthetic RetailNova enterprise, retail and integration sample datasets for architecture examples and testing."
---

# RetailNova Sample Data

## Purpose

These datasets demonstrate enterprise-scale RetailNova architecture relationships without containing personal, payment card or credential data. They are synthetic and must not be interpreted as real operational records or production-scale benchmarks.

## Authoritative Assumptions

The canonical enterprise profile is maintained in [retailnova-assumptions.yaml](retailnova-assumptions.yaml).

## Enterprise Datasets

| Dataset | Records | Primary use |
|---|---:|---|
| [stores.csv](stores.csv) | 12 | Store operations, POS and fulfilment |
| [products.csv](products.csv) | 20 | PIM, catalogue and pricing examples |
| [warehouses.csv](warehouses.csv) | 12 | Distribution and fulfilment planning |
| [inventory.csv](inventory.csv) | 24 | ATP, reservations and stock visibility |
| [customers.csv](customers.csv) | 20 | Customer segments, loyalty and consent |
| [orders.csv](orders.csv) | 30 | Order channels, status and fulfilment |
| [suppliers.csv](suppliers.csv) | 12 | Supplier onboarding and risk |
| [sellers.csv](sellers.csv) | 15 | Marketplace seller operations |
| [payments.csv](payments.csv) | 20 | Payment status and idempotency examples |

## Event Payloads

- [order-sample.json](order-sample.json): Synthetic order payload
- [inventory-reserved-event.json](inventory-reserved-event.json): Synthetic reservation event
- [OrderCreated event example](../../18-Data-and-Integration-Contracts/order-created-event.json): OrderCreated event contract example

## Usage Rules

- Never infer real customer identity from synthetic IDs.
- Never use these values as payment credentials or test card details.
- Preserve cross-reference IDs in joined examples.
- Regenerate data with `python3 scripts/generate_sample_data.py`.
- Use illustrative totals and quantities only for architecture demonstrations.

## Relationship Examples

```mermaid
flowchart LR
  Customer --> Order
  Order --> Payment
  Order --> InventoryReservation
  InventoryReservation --> StoreOrWarehouse
  StoreOrWarehouse --> Fulfilment
  Order --> SellerOrSupplier
```

## Data Quality

Synthetic datasets include stable identifiers, valid statuses and realistic domain relationships. They do not include enough records to train or evaluate production AI models.
