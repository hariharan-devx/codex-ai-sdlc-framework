# How the framework runs

The root [instruction file](../AGENTS.md) routes tasks to [standards](../config/workflow-standards.md). Codex discovers skill metadata and project agent TOML at session startup. The selected workflow table binds an ordered stage key to a role, skill and evidence expectation. The same table drives the [tracker](../scripts/sdlc_core.py), so there is one ordering to maintain.

```text
source → classification → ordered workflow → named role + skill
                                ↓
                       task/record.json
                                ↓
                 evidence validation → handoff.md
                                ↓
                   ready or hold → human decision
```

The coordinator owns a task directory under knowledge/project-context/tasks. JSON is authoritative for that task. The handoff is a derived view. The editor and the CLI do not need an account, database, daemon or network to maintain it. Each criterion maps to one change summary with paths and one or more test records. Design, security, review and decision apply to the whole item. Split candidates when risk or ownership differs.

[ADR 001](../knowledge/decisions/001-local-evidence.md) explains the choice. The tool checks structure and recorded outcomes. It cannot determine whether an assertion is true, an approver has authority or a candidate matches a deployment. Verify these independently. Treat records as trusted, reviewed Markdown input, never paste arbitrary third-party text into them. Use one writer and review revision changes in Git.

Extend the package by adding a route to the tracker and matching workflow, updating registration lists, tests, distribution manifest and guides. Preserve stage keys or explicitly migrate old records. For project adaptations, select a profile and document verified commands in project context. Keep the universal defaults stack-neutral.
