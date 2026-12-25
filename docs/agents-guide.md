# Roles and coordination

The executable definitions are [project TOML files](../.codex/agents). Markdown role cards support people. See [Codex subagents](https://learn.chatgpt.com/docs/agent-configuration/subagents). Agents inherit parent permissions, provider and MCP access. Role boundaries are instructions. For hard read-only isolation use a separate restricted parent session. Avoid granting tools the task does not need.

The primary coordinator owns the work item, interface order, file assignments and final checks. If delegation is unavailable or unapproved, apply role procedures sequentially. A self-review cannot count as independent review. Request a separate reviewer or report hold.

Example request — “Use business-analyst and solution-architect for independent read-only analysis of SHOP-102. Return sourced rules and the current call path. Wait for both, reconcile gaps and assign a single writer per path before any edits.”

Freeze shared contracts first. Route UI to frontend-engineer, services to backend-engineer, persistence to database-engineer and adapters to integration-engineer. Serialize schema, generated clients and lockfile edits. On overlap stop both writers, merge through one owner, rebase the plan on verified state and rerun integration checks. Keep security and review independent of authorship.

| Role card | Responsibility |
| --- | --- |
| [backend-engineer](../agents/backend-engineer.md) | Deliver server-side behavior behind a validated contract. |
| [business-analyst](../agents/business-analyst.md) | Extract testable rules and resolve ambiguity with decision owners. |
| [code-reviewer](../agents/code-reviewer.md) | Independently review a candidate for defects and regressions. |
| [database-engineer](../agents/database-engineer.md) | Prepare compatible persistence changes and recovery evidence. |
| [frontend-engineer](../agents/frontend-engineer.md) | Build accessible interfaces consistent with the local design system. |
| [integration-engineer](../agents/integration-engineer.md) | Implement external contracts and resilient failure handling. |
| [orchestrator](../agents/orchestrator.md) | Coordinate delivery across ordered gates and reconcile conflicting evidence. |
| [qa-engineer](../agents/qa-engineer.md) | Verify behavior and preserve regression evidence. |
| [security-engineer](../agents/security-engineer.md) | Evaluate trust boundaries and independently retest reported risk. |
| [solution-architect](../agents/solution-architect.md) | Trace system seams and choose a compatible design. |
