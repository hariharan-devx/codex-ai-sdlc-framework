---
name: code-review
description: "Perform an independent, evidence-based review of a patch against criteria and regression risks."
---

# Code Review

Read the requirement and diff including untracked changes, then trace callers and tests without relying on the author summary. Check correctness, authorization, concurrency, migration compatibility, error paths and assertion strength. Re-run a discriminating check where permitted.

Report prioritized findings with path, line, condition, impact and recommended verification. Separate uncertain questions. Give an explicit pass, changes-requested or blocked verdict with residual gaps. Remain read-only and disclose any lack of independence.

Use the [working format](../../../templates/code-review-template.md) when recording evidence. For tracked work, follow the [workflow gates](../../../config/workflow-standards.md).
