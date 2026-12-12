---
title: "Carrier Provider Catalogue"
description: "RetailNova carrier, shipping aggregator and direct carrier integration catalogue."
status: "Populated"
owner: "Logistics Platform Owner"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"
---

# Carrier Provider Catalogue

## Purpose

Catalogues external shipping providers and defines the RetailNova approval and integration model. Shipway and Shiprocket are illustrative vendor candidates, not approved production integrations.

## Catalogue

[carrier-provider-catalogue.csv](carrier-provider-catalogue.csv)

## Provider Selection Rules

1. TMS remains the shipment system of record.
2. A provider adapter must implement canonical shipment operations.
3. Carrier selection must remain deterministic and policy-controlled.
4. Webhooks must be authenticated and idempotent.
5. Shipment labels and tracking identifiers must be reconciled.
6. Vendor exit and fallback routes must be documented.

## Governance

Selection requires commercial, security, data protection, availability, carrier coverage and performance review. Vendor names do not imply a contractual relationship or confirmed implementation.
