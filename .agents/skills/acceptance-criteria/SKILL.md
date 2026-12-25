---
name: acceptance-criteria
description: "Convert resolved rules into observable, traceable acceptance criteria before design or testing."
---

# Acceptance Criteria

Assign stable AC-1 style IDs. For each, specify actor, initial state, action and observable result using Given, When and Then. Include denied, empty, duplicate and limit cases where relevant. Avoid implementation details and unapproved numeric thresholds.

Check that each rule has a criterion and each criterion a source. Ask for missing policy, remove duplicates, link planned test IDs and enter the criterion map in the tracker.

Use the [working format](../../../templates/test-plan-template.md) when recording evidence. For tracked work, follow the [workflow gates](../../../config/workflow-standards.md).
