# Troubleshooting

| Symptom | Narrow check and recovery |
| --- | --- |
| Wrong instructions | Check the Git root, working directory, AGENTS.override.md, nested guidance and total bytes. Start a new session. |
| Missing skill | Confirm the exact folder and YAML name. Run scripts/validate-framework, then scripts/check-codex. Inspect duplicate personal skills and trust. |
| Missing role | Check standalone TOML and current CLI support. Verify parent policy allows delegation. Use the role card sequentially if necessary. |
| Probe unavailable | Run codex --version and codex debug prompt-input --help. The probe requires a compatible CLI. Inspect discovery manually in a new session if absent. Never publish raw prompt dumps. |
| Permission denied | Check effective policy and writable root. Use a local fixture or record a blocked check. Do not disable the sandbox. |
| Integration unavailable | Inspect the selected table and credential source privately. Check [MCP setup](mcp-guide.md), administrator consent, pinned package availability and tool scope. |
| Failing handoff | Recheck stage order, exact AC keys and test IDs. Run scripts/sdlc report with the ID after editing JSON. Keep the decision on hold until all evidence exists. |
| Git check fails | Inspect status, conflicts, tracked sensitive paths and branch policy. Preserve unrelated changes. |
| Secret alert | Examine the reported location privately, including the index. Follow the [incident guidance](security-guide.md). |
| PostgreSQL test skipped | A non-root POSIX user needs pg_config, initdb, pg_ctl and psql from the same local installation. The test never needs an existing server. |
| Installer collision | Compare the named paths. Preserve local policy, use the documented keep-local option for supported files and reconcile remaining differences in a reviewed branch. |
