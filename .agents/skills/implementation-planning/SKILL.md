---
name: implementation-planning
description: "Sequence an approved goal into reversible tasks with owners, dependencies and verification gates."
---

# Implementation Planning

Break the design into vertical, independently checkable increments. Put baseline tests and shared contracts first. Assign one writer to each path. Record prerequisites, command, expected signal and reversal for each task.

Identify business, destructive, production and external approval boundaries. Check scope against existing authorization. Return ordered steps, parallelizable reads and explicit stop conditions. Leave blocked actions unexecuted.

Use the [working format](../../../templates/implementation-plan-template.md) when recording evidence. For tracked work, follow the [workflow gates](../../../config/workflow-standards.md).
