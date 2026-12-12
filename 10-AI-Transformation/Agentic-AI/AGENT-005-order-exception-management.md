---
id: "AGENT-005"
title: "Order exception management"
status: "Specified"
owner: "AI Platform Owner"
classification: "Internal - Illustrative"
last_reviewed: "2026-12-12"---

# Order exception management

## Responsibilities
Prepare recommendations and invoke only allow-listed tools.

## Execution boundaries
- AI recommendations require deterministic policy validation.
- Financial, inventory and pricing changes require named human approval.
- Maximum retry budget: 3.
- Kill switch: disable tool execution immediately.
- Audit: record prompt, retrieved context, tool calls, policy decisions and outcome.

## Memory and state
Short-term workflow state is encrypted and short lived; durable memory requires an approved data classification and retention rule.
