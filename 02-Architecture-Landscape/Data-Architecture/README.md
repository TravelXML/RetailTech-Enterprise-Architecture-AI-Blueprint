---
id: "Data-Architecture"
title: "Data Architecture"
status: "Target"
owner: "Architecture Domain Owner"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Data Architecture

## Purpose

Design a governed enterprise data architecture for customer, product, inventory, order, payment, supplier and marketplace domains across 12 countries.

## Data domains

- Customer and identity
- Product and catalogue
- Supplier and seller
- Inventory and reservations
- Pricing and promotion
- Cart and order
- Payment and refund
- Store and location
- Fulfilment and logistics
- Financial and settlement
- Consent and privacy
- AI features and models

## Canonical entities

Product, SKU, Category, Brand, Supplier, Seller, Customer, Store, Warehouse, Inventory, Inventory Reservation, Price, Promotion, Cart, Order, Order Line, Purchase Order, Shipment, Payment, Refund, Return, Invoice, Settlement and Loyalty Account.

## Data ownership

- PIM owns authoritative product and SKU master data.
- IMS owns available inventory and reservation state.
- OMS owns order state and order line state.
- Payment platform owns authorization and capture records.
- ERP owns accounting and settlement records.
- CDP owns consented marketing profiles and segments.

Consuming applications receive master data through APIs or events and do not directly modify a system of record.

## Architecture capabilities

- Conceptual, logical and physical models
- Canonical JSON and event contracts
- Data dictionaries and classification
- Master data management and stewardship
- Data quality rules and monitoring
- Data lineage and metadata
- Customer 360 and Product 360
- Inventory 360 and real-time propagation
- Lakehouse and analytics platforms
- Consent management and retention
- Data mesh operating model assessment

## Baseline and target

The baseline uses fragmented sources and batch synchronization. The target uses domain ownership, published contracts, CDC and event streaming for operations, with lakehouse ingestion for analytics.

## Security and privacy

Data is classified as public, internal, confidential or restricted. Payment and customer data require tokenization, encryption, least privilege, purpose-based consent and regional retention controls.

## Constraints and limitations
This is an illustrative architecture objective. It does not claim achieved production performance or certification.

## Related artefacts
- [TOGAF ADM](../../09-TOGAF-ADM/README.md)
- [Architecture decisions](../../14-Architecture-Catalogues/architecture-decisions.csv)
- [Diagram library](../../11-Architecture-Diagrams/README.md)
