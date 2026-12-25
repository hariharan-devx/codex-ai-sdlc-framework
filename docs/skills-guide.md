# Skill catalog

Codex discovers repo skills under .agents/skills. Invoke one with a dollar sign followed by its name or describe the task. Start with metadata, then read the selected procedure and its linked template only as needed. See the [official skills guide](https://developers.openai.com/codex/skills/).

For example, ask “Use $characterization-testing to capture existing booking boundaries before changing availability. Keep the intended correction in a separate regression test.”

| Skill | When to use it |
| --- | --- |
| [$acceptance-criteria](../.agents/skills/acceptance-criteria/SKILL.md) | Convert resolved rules into observable, traceable acceptance criteria before design or testing. |
| [$architecture-discovery](../.agents/skills/architecture-discovery/SKILL.md) | Map an unfamiliar codebase or change surface from entry point through persistence and deployment. |
| [$backend-development](../.agents/skills/backend-development/SKILL.md) | Implement or change a server-side rule, service or REST endpoint behind an agreed contract. |
| [$characterization-testing](../.agents/skills/characterization-testing/SKILL.md) | Capture observable legacy behavior before a risky refactor, defect fix or migration. |
| [$clarification-engine](../.agents/skills/clarification-engine/SKILL.md) | Resolve gaps or contradictions that could change business outcomes, security or acceptance tests. |
| [$code-review](../.agents/skills/code-review/SKILL.md) | Perform an independent, evidence-based review of a patch against criteria and regression risks. |
| [$context-management](../.agents/skills/context-management/SKILL.md) | Resume a task, compact working context or prepare a durable handoff across sessions. |
| [$database-engineering](../.agents/skills/database-engineering/SKILL.md) | Design and validate a schema, migration, index or transactional persistence change. |
| [$documentation](../.agents/skills/documentation/SKILL.md) | Synchronize API, schema, decision and release notes with verified changes. |
| [$frontend-development](../.agents/skills/frontend-development/SKILL.md) | Implement a user-facing flow with project components, accessible state transitions and responsive layout. |
| [$gap-analysis](../.agents/skills/gap-analysis/SKILL.md) | Compare current behavior against requested criteria to isolate root cause or missing capability. |
| [$implementation-planning](../.agents/skills/implementation-planning/SKILL.md) | Sequence an approved goal into reversible tasks with owners, dependencies and verification gates. |
| [$integration-engineering](../.agents/skills/integration-engineering/SKILL.md) | Implement a provider adapter, webhook or infrastructure boundary with bounded failure behavior. |
| [$release-readiness](../.agents/skills/release-readiness/SKILL.md) | Assess a candidate against traceability, test, security, review and recovery evidence without deploying. |
| [$requirement-analysis](../.agents/skills/requirement-analysis/SKILL.md) | Extract business rules, impact and non-functional constraints from a sourced requirement. |
| [$requirement-intake](../.agents/skills/requirement-intake/SKILL.md) | Normalize a brief, screenshot, ticket or change request into a sourced requirement before analysis. |
| [$security-review](../.agents/skills/security-review/SKILL.md) | Review a scoped design, change or reported exposure for trust-boundary failures and remediation evidence. |
| [$technical-design](../.agents/skills/technical-design/SKILL.md) | Choose a compatible design for a verified gap, including contracts, failure handling and rollback. |
| [$testing-and-tdd](../.agents/skills/testing-and-tdd/SKILL.md) | Design and execute behavioral tests for an acceptance criterion or regression using red, green and refactor. |
