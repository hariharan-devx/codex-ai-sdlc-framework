# Database Change

## Entry

A persistence need with data ownership and current schema. Use the [routing rules](../config/workflow-standards.md).

## Approval

Review SQL and data safety first. Production execution requires separate authorization.

## Outputs

| Stage | Owner | Skill | Evidence |
| --- | --- | --- | --- |
| intake | business-analyst | requirement-intake | Classify the source, owner, scope and desired outcome. |
| analysis | business-analyst | requirement-analysis | Record actors, rules, functional and quality constraints, dependencies, edge cases and impact. |
| clarification | business-analyst | clarification-engine | Resolve conflicts and missing decisions with sources or explain why none remain. |
| acceptance | business-analyst | acceptance-criteria | Assign observable AC IDs including denied and boundary cases. |
| architecture | solution-architect | architecture-discovery | Cite the relevant call path, data ownership, dependencies and deployment boundary. |
| baseline | qa-engineer | characterization-testing | Pin observable legacy behavior and record the baseline command and result. |
| design | solution-architect | technical-design | Choose the smallest compatible change and document failure handling and reversal. |
| safety | database-engineer | database-engineering | Assess locks, integrity, compatibility, backup and recovery rehearsal. |
| plan | orchestrator | implementation-planning | Sequence dependencies, assign paths, tests and rollback owners. |
| approval | orchestrator | implementation-planning | Cite scope and authorization. Leave blank pending any necessary decision. |
| implementation | database-engineer | database-engineering | Assign matching engineering skills by surface. Consolidate implementation summaries and file paths per AC. |
| migration | database-engineer | database-engineering | Validate clean setup, upgrade, concurrent writes and rollback or forward repair. |
| tests | qa-engineer | testing-and-tdd | Record commands and observed outcomes against every criterion. |
| security | security-engineer | security-review | Record scope, limitations and verified or unresolved findings. |
| review | code-reviewer | code-review | Independently inspect the final diff and record verdict and evidence. |
| documentation | orchestrator | context-management | Apply $documentation to affected contracts, decisions, changelog and handoff. |
| release | orchestrator | release-readiness | Record ready or hold, rationale, monitoring owner and recovery path. No deployment. |

## Completion

Disposable upgrade, integrity and recovery evidence cover affected consumers. Require [readiness](../templates/release-report-template.md) evidence for ready. Otherwise record hold, blockers and next owner.
