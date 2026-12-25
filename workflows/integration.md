# Integration

## Entry

A provider contract or infrastructure change with a target environment. Use the [routing rules](../config/workflow-standards.md).

## Approval

Require separate authority for external writes, credentials and environment changes.

## Outputs

| Stage | Owner | Skill | Evidence |
| --- | --- | --- | --- |
| intake | business-analyst | requirement-intake | Classify the source, owner, scope and desired outcome. |
| analysis | business-analyst | requirement-analysis | Record actors, rules, functional and quality constraints, dependencies, edge cases and impact. |
| clarification | business-analyst | clarification-engine | Resolve conflicts and missing decisions with sources or explain why none remain. |
| acceptance | business-analyst | acceptance-criteria | Assign observable AC IDs including denied and boundary cases. |
| architecture | solution-architect | architecture-discovery | Cite the relevant call path, data ownership, dependencies and deployment boundary. |
| contract | integration-engineer | integration-engineering | Version payloads and record authentication, timeout and replay semantics. |
| gap | solution-architect | gap-analysis | Compare current behavior and proposed outcomes per AC. |
| design | solution-architect | technical-design | Choose the smallest compatible change and document failure handling and reversal. |
| plan | orchestrator | implementation-planning | Sequence dependencies, assign paths, tests and rollback owners. |
| approval | orchestrator | implementation-planning | Cite scope and authorization. Leave blank pending any necessary decision. |
| implementation | integration-engineer | integration-engineering | Assign matching engineering skills by surface. Consolidate implementation summaries and file paths per AC. |
| tests | qa-engineer | testing-and-tdd | Record commands and observed outcomes against every criterion. |
| security | security-engineer | security-review | Record scope, limitations and verified or unresolved findings. |
| review | code-reviewer | code-review | Independently inspect the final diff and record verdict and evidence. |
| documentation | orchestrator | context-management | Apply $documentation to affected contracts, decisions, changelog and handoff. |
| release | orchestrator | release-readiness | Record ready or hold, rationale, monitoring owner and recovery path. No deployment. |

## Completion

Contract fixtures verify compatibility, bounded failure and recovery. Require [readiness](../templates/release-report-template.md) evidence for ready. Otherwise record hold, blockers and next owner.
