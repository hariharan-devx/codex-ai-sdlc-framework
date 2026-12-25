# Refactoring

## Entry

A named design problem and behavior to preserve. Use the [routing rules](../config/workflow-standards.md).

## Approval

Keep public behavior fixed. Route any intended change to enhancement.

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
| plan | orchestrator | implementation-planning | Sequence dependencies, assign paths, tests and rollback owners. |
| approval | orchestrator | implementation-planning | Cite scope and authorization. Leave blank pending any necessary decision. |
| implementation | orchestrator | implementation-planning | Make one reversible change at a time. Run the baseline after each and record affected paths. |
| tests | qa-engineer | testing-and-tdd | Record commands and observed outcomes against every criterion. |
| security | security-engineer | security-review | Record scope, limitations and verified or unresolved findings. |
| review | code-reviewer | code-review | Independently inspect the final diff and record verdict and evidence. |
| documentation | orchestrator | context-management | Apply $documentation to affected contracts, decisions, changelog and handoff. |
| release | orchestrator | release-readiness | Record ready or hold, rationale, monitoring owner and recovery path. No deployment. |

## Completion

Each increment preserves the baseline and reduces the named maintenance problem. Require [readiness](../templates/release-report-template.md) evidence for ready. Otherwise record hold, blockers and next owner.
