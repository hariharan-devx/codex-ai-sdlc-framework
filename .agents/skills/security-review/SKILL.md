---
name: security-review
description: "Review a scoped design, change or reported exposure for trust-boundary failures and remediation evidence."
---

# Security Review

Map actors and data flows against the security matrix. Inspect server authorization, input and output constraints, credentials, failure handling and dependencies. Use authorized local fixtures, including two synthetic owners for object isolation. Do not probe live systems.

Record each risk with severity, component, evidence, reproduction conditions, business impact, remediation and verification status. Verify the control and legitimate access after a fix. State exclusions and residual risk even when no issues were observed.

Use the [working format](../../../templates/security-report-template.md) when recording evidence. For tracked work, follow the [workflow gates](../../../config/workflow-standards.md).
