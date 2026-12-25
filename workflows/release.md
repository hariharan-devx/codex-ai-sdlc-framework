# Release

## Entry

A named candidate and linked change records. Use the [routing rules](../config/workflow-standards.md).

## Approval

Assess existing changes only. Obtain separate authorization for publication or deployment.

## Outputs

| Stage | Owner | Skill | Evidence |
| --- | --- | --- | --- |
| intake | business-analyst | requirement-intake | Classify the source, owner, scope and desired outcome. |
| analysis | business-analyst | requirement-analysis | Record actors, rules, functional and quality constraints, dependencies, edge cases and impact. |
| clarification | business-analyst | clarification-engine | Resolve conflicts and missing decisions with sources or explain why none remain. |
| acceptance | business-analyst | acceptance-criteria | Assign observable AC IDs including denied and boundary cases. |
| candidate | orchestrator | release-readiness | Identify immutable candidate, linked changes, target and prior deployed version. |
| architecture | solution-architect | architecture-discovery | Cite the relevant call path, data ownership, dependencies and deployment boundary. |
| design | solution-architect | technical-design | Link approved designs and deployment order to the candidate criteria. |
| plan | orchestrator | implementation-planning | Sequence dependencies, assign paths, tests and rollback owners. |
| approval | orchestrator | implementation-planning | Confirm authority to assess the candidate only. |
| implementation | orchestrator | implementation-planning | Trace existing candidate changes and paths to each AC without editing product code. |
| tests | qa-engineer | testing-and-tdd | Record commands and observed outcomes against every criterion. |
| recovery | orchestrator | release-readiness | Verify rollback rehearsal, abort metrics, on-call owner and communication plan. |
| security | security-engineer | security-review | Record scope, limitations and verified or unresolved findings. |
| review | code-reviewer | code-review | Independently inspect the final diff and record verdict and evidence. |
| documentation | orchestrator | context-management | Apply $documentation to affected contracts, decisions, changelog and handoff. |
| release | orchestrator | release-readiness | Record ready or hold, rationale, monitoring owner and recovery path. No deployment. |

## Completion

Evidence matches the candidate and recovery, owners and decision are recorded. Require [readiness](../templates/release-report-template.md) evidence for ready. Otherwise record hold, blockers and next owner.
