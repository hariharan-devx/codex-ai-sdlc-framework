# ADR 001 · Keep lifecycle evidence local

Accepted on 2026-12-25 for the framework distribution.

Teams may have different stacks and no common issue tracker. A hosted orchestrator would introduce credentials, deployment and external availability to every change. Static checklists alone cannot check coverage or readiness.

Use versionable Markdown workflow tables, a task JSON document, a derived Markdown handoff and standard-library checks. Reuse native Codex discovery for instructions, roles and skills. Disable external connectors until explicitly configured.

This makes the gate inspectable offline. It does not authenticate sign-off, manage concurrent writers or prove supplied results. Revisit the decision if teams require tamper-evident approvals, concurrent task updates or centralized retention. Keep the portable record exportable.
