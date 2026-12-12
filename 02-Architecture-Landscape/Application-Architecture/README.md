---
id: "Application-Architecture"
title: "Application Architecture"
status: "Target"
owner: "Architecture Domain Owner"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Application Architecture

## Purpose

Define the target application portfolio and boundaries for RetailNova commerce, fulfilment, supply chain, financial and corporate functions.

## Target portfolio

- eCommerce storefront and mobile app
- Store POS and mobile POS
- API gateway and identity provider
- PIM, DAM and catalogue service
- Search, pricing, promotion, cart and checkout
- OMS and inventory reservation service
- WMS and TMS
- Supplier management and marketplace platform
- Payment orchestration and fraud platform
- Returns management
- ERP, CRM and customer data platform
- Loyalty and notification services
- Data and AI platforms
- Enterprise integration platform

## Architectural boundaries

Each domain owns its authoritative state. Cross-domain changes use versioned APIs or events. UI applications compose data but do not become shared master data systems.

## Rationalization

- Invest: catalogue, search, inventory, OMS, payment, data and AI platforms
- Migrate: storefront, pricing, PIM, supplier, WMS and ERP integrations
- Tolerate: stable legacy capabilities during coexistence
- Eliminate: duplicate integration hubs, redundant inventory stores and legacy interfaces after evidence-based cutover

## Application characteristics

Every application records ID, purpose, capabilities, business and technical owners, lifecycle, technology stack, data ownership, security, availability, recovery objectives, deployment model, risk, cost and modernization disposition.

## Interaction principles

- Use APIs for request-response operations.
- Use events for durable state propagation.
- Use transactional outbox for atomic database and event publication.
- Use idempotency keys for checkout and payment operations.
- Use anti-corruption layers at legacy boundaries.

## Constraints and limitations
This is an illustrative architecture objective. It does not claim achieved production performance or certification.

## Related artefacts
- [TOGAF ADM](../../09-TOGAF-ADM/README.md)
- [Architecture decisions](../../14-Architecture-Catalogues/architecture-decisions.csv)
- [Diagram library](../../11-Architecture-Diagrams/README.md)
