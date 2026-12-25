---
name: characterization-testing
description: "Capture observable legacy behavior before a risky refactor, defect fix or migration."
---

# Characterization Testing

Choose a public seam and representative fixtures including quirks, boundary values, errors and side effects. Stabilize clock, IDs and external calls. Observe the unmodified code twice. Capture only meaningful outputs and state transitions.

Run these assertions against the baseline. Separate an intentional bug correction into its own failing regression test. After editing, compare deltas to the approved change and investigate other drift. Never refresh fixtures blindly.

Use the [working format](../../../templates/test-plan-template.md) when recording evidence. For tracked work, follow the [workflow gates](../../../config/workflow-standards.md).
