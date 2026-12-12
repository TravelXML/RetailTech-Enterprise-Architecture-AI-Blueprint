---
id: "Integration-Architecture"
title: "Integration Architecture"
status: "Target"
owner: "Architecture Domain Owner"
classification: "Public - Illustrative"
last_reviewed: "2026-12-12"---

# Integration Architecture

## Purpose

REST APIs support request-response interactions while event streaming provides resilient asynchronous state propagation. External partner integrations use anti-corruption adapters and canonical internal contracts.

## Carrier integration

RetailNova uses the TMS as shipment system of record and a vendor-neutral Carrier Integration Layer for external providers. Illustrative shipping aggregator candidates include Shipway and Shiprocket.

- [Carrier and Shipping Aggregator Integration](carrier-integration.md)
- [Carrier provider catalogue](../../14-Architecture-Catalogues/carrier-provider-catalogue.md)

## Constraints and limitations

This is an illustrative architecture objective. Exact provider capability, contractual terms, pricing and regional coverage require vendor review.

## Related artefacts
- [TOGAF ADM](../../09-TOGAF-ADM/README.md)
- [Architecture decisions](../../14-Architecture-Catalogues/architecture-decisions.csv)
- [Diagram library](../../11-Architecture-Diagrams/README.md)
