---
title: "RetailNova Sample Data Dictionary"
description: "Definitions and relationships for synthetic RetailNova CSV and JSON sample data."
---

# RetailNova Sample Data Dictionary

## Identity Fields

| Field | Format | Description |
|---|---|---|
| store_id | STORE-### | Synthetic store identifier |
| warehouse_id | WH-### | Synthetic distribution or fulfilment location identifier |
| sku | SKU-#### | Synthetic stock keeping unit identifier |
| customer_id | CUST-SYN-##### | Non-personal synthetic customer identifier |
| order_id | ORD-SYN-##### | Synthetic order identifier |
| supplier_id | SUP-SYN-#### | Synthetic supplier identifier |
| seller_id | SELL-SYN-##### | Synthetic marketplace seller identifier |
| payment_id | PAY-SYN-##### | Synthetic payment identifier |
| inventory_id | INV-#### | Synthetic inventory record identifier |

## Key Relationships

- A customer creates one or more orders.
- An order may contain one or more SKUs.
- An SKU may have inventory at stores or warehouses.
- A store or warehouse provides fulfilment for an order.
- A supplier supplies products and purchase requirements.
- A seller sells marketplace products and receives settlements.
- A payment belongs to an order and has a unique idempotency key.

## Synthetic Constraints

- Names do not represent real people or organizations.
- Countries and cities are representative but the identifiers are synthetic.
- Prices and quantities are illustrative, not market claims.
- Payment provider names are fictional placeholders.
- Consent values demonstrate policy behavior, not real consent evidence.
