# Run a work item

## Prompt and inspect

Give a goal, source, observed behavior, constraints, allowed paths, expected evidence and stop conditions. When a code comment is the prompt, point to its path and symbol, verify it against the current contract and remove stale instructions when resolved. Avoid copying sensitive payloads.

> Fix BOOK-203 in the booking service. A reservation ending at noon blocks the next one. Preserve overlapping restrictions. Investigate the interval convention, write a failing regression and run the adjacent scheduling tests. No production access or Git writes. Report exact commands and remaining risks.

For complex work, start with `/plan` where available. Request discovery, unresolved questions, file ownership, reversible steps and test selection. Resolve business blockers, then switch to implementation with the agreed scope. For greenfield projects initialize Git, inspect the framework guidance and establish a failing and passing test before adding product code. Use `/init` only when drafting missing instructions in a new project. Reconcile generated guidance with existing rules.

## Track work

```sh
scripts/sdlc route new-feature
scripts/sdlc start SHOP-102 new-feature --source 'Approved checkout brief revision 3'
printf '%s\n' 'Buyer requests checkout pricing under the approved brief.' | scripts/sdlc advance SHOP-102 intake
scripts/sdlc status SHOP-102
scripts/sdlc report SHOP-102
scripts/sdlc check SHOP-102 --ready
```

The last command exits nonzero until ready. Use an unused ID, uppercase letters or digits followed by a dash and digits. The start command refuses reuse. Choose a [category](../config/workflow-standards.md) using hyphens, including performance-improvement or infrastructure-change. Each stage is an instruction to the assigned person or Codex role. The CLI never runs commands from a record or contacts a service.

The coordinator can pipe evidence to `scripts/sdlc advance ID STAGE` to validate and save the next step and refresh the handoff. Use plain text for ordinary stages and JSON for structured stages. For corrections the coordinator edits `knowledge/project-context/tasks/SHOP-102/record.json` in workflow order, then runs report after each evidence change. Tell Codex to do this while working. Keep later stages empty during unresolved gates. Use the [complete example record](../examples/feature-development/record.json) for JSON syntax. Do not copy its outcomes into actual work.

| Stage | Value in stages |
| --- | --- |
| Ordinary stages | Short evidence text or safe reference. Record justified inapplicability where appropriate. |
| acceptance | Object mapping AC-1, AC-2 and further IDs to observable criteria |
| approval | Object with decision set to approved, authority reference and exact scope. Keep the object empty while blocked. |
| implementation | Same keys, each with summary and a nonempty files array of repository-relative paths |
| tests | Array of unique id, ac, command, status and evidence objects. Use passed, failed, blocked or not-run. Give the intended command and reason for unexecuted checks. |
| security | Object with scope, limitations and findings array. Each finding needs id, severity, component, evidence, conditions, impact, remediation and status. Use critical, high, medium or low and open, verified or blocked. |
| review | Object with reviewer, boolean independent, verdict (pass, changes-requested or blocked) and evidence |
| release | Object with candidate, decision (ready or hold), reason, owner and recovery |

Use `check` for structural consistency and `check --ready` for the stricter gate. Review the generated handoff before sharing. Blank stages stay pending. Earlier changes require rechecking downstream evidence. Preserve prior results in linked test reports and Git history. A failed baseline during TDD belongs in the test report. Record the current candidate's results in the tests array. If any remain unresolved, record hold. Ready never authorizes deployment.

## Work in VS Code

Open the trusted repository root with the [Codex IDE extension](https://developers.openai.com/codex/ide/). Sign in, inspect effective permissions, attach the relevant selection or files and name the skill explicitly. Start a fresh chat after configuration changes. Use the integrated terminal for tracker and test commands and Source Control to review all paths. Avoid sending entire workspaces or secret files. On resumption, read only the overview, current handoff and relevant decision records before rechecking status.
