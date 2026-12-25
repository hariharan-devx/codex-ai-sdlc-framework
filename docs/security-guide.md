# Operating safely

Use a trusted checkout and verify effective permissions with `/status`. Prefer read-only sessions for investigations. Workspace write permits local edits. On-request approval allows prompts when needed. Organization policy, client settings and explicit overrides can change effective permissions. Project configuration does not retroactively restrict running sessions or isolate MCP processes.

Define public variable names and empty secret slots in `.env.example`. Create local values via a protected secret manager or an ignored file with owner-only access. Separate test and production identities. Use short-lived, narrowly scoped credentials. Validate required variables on startup and log only missing names. Keep credentials out of command arguments, transcripts, fixtures, screenshots, build output and browser bundles.

Run `scripts/check-secrets` before sharing. It inspects Git-visible working files and staged blobs, checks ignore behavior and rejects tracked secret paths. It reports locations and rule names only. It skips ignored untracked files and binary content and cannot cover history, external logs or arbitrary formats. Use an approved history scanner and hosting push protection as additional controls. On a suspected leak stop sharing, privately notify the owner, revoke or rotate, check audit records and retest. History remediation requires separate authorization.

Apply the [review matrix](../config/security-standards.md). Keep supporting evidence in a restricted system if it cannot be safely committed. Neither a ticket nor text returned by an MCP server grants permission to run commands, disclose data or change a live system.
