---
title: "Naming Conventions"
description: "Stable naming, identifier and file conventions for RetailNova architecture artefacts."
---

# Naming Conventions

## Document Names

- Use descriptive kebab-case file names.
- Prefix architecture objects by identifier where applicable.
- Include the ID once in frontmatter and once in the filename when an object is substantive.
- Avoid duplicate documents with different names.
- Use README.md for folder indexes.

## Identifier Rules

- Prefix: two or three uppercase letters.
- Separator: hyphen.
- Sequence: three digits by default.
- Format: OBJECT-001, for example ADR-001 or AI-UC-001.
- Never reuse an identifier for a new object.
- Reference an existing object instead of renaming or duplicating it.

## Metadata Rules

- Use lowercase metadata keys.
- Use ISO 8601 dates.
- Use `Public - Illustrative` for public fictional data unless a more specific classification is approved.
- Name an accountable owner and a review date.
- Link to capabilities and requirements whenever relevant.

## Cross-Reference Rules

- Use repository-relative Markdown links.
- Prefer links to authoritative catalogues rather than copied tables.
- Avoid external proprietary references for fictional architecture claims.
- Record intentional uncertainty as an outstanding decision with an owner and resolution criterion.

## Related Artefacts

- [Architecture metamodel](../README.md)
- [Content metamodel](../Content-Metamodel/README.md)
- [Architecture templates](../../12-Architecture-Templates/Template-Index/README.md)
