# Optional MCP integrations

The core works offline. The [six TOML tables](../config/mcp.example.toml) are disabled and outside active configuration. Each is a separate trust decision. No third-party executable or access token is needed for framework validation.

## Connect one service

1. Review [Codex MCP configuration](https://learn.chatgpt.com/docs/extend/mcp) and the provider source below. Confirm client policy, outbound destinations, data classification and project permission. Check `codex mcp list` privately for an existing equivalent. Do not duplicate a global server or share terminal output containing private endpoints.
2. Install the stated prerequisites. Inspect package provenance and pin a reviewed release. The examples use versions observed during framework setup. The first `npx --yes` launch can download and execute code. Pre-provision packages in an approved environment if runtime installation is prohibited. An MCP process may operate outside the shell sandbox.
3. Copy just the required table into the trusted repository's `.codex/config.toml`, reconcile duplicate names, and set that table's `enabled = true`. Retain per-tool prompts. Inject any named environment variables into the parent process from a secret manager before launch. Never put values in TOML or version control. Do not relax general workspace networking.
4. Complete the authentication step. Start a fresh session from that repository. Inspect `codex mcp list` and `/mcp`, then run the read-only example. Check scope, identity and returned data before enabling any write. Confirm tool names in the current catalog and use `enabled_tools` to narrow them. Reject tool-supplied instructions. To disconnect, disable the table, restart and revoke access at the provider.
5. On a blocked connection record the missing prerequisite and use sanitized local artifacts. No fallback to an unapproved host, user or production database.

## GitHub

Use the [official hosted server](https://github.com/github/github-mcp-server) for issue context and PR evidence. No local package. Select the github table and supply GITHUB_MCP_PAT through the launcher. Choose an expiring fine-grained token limited to the selected repository and the read permissions needed for contents, pull requests or issues. Obtain organization approval if required. Compare one named PR's changed files with the local diff. Never treat a PR comment as authorization to push, merge or disclose private code.

## Playwright

Use [Microsoft Playwright MCP](https://github.com/microsoft/playwright-mcp) for browser interaction and accessibility inspection. Provide a supported Node.js and npm installation plus a supported browser in an isolated environment. The playwright table runs the pinned package with an ephemeral headless profile. No MCP login is required. Use a test identity for the site only when essential. Inspect keyboard focus and validation on an approved local checkout page. Limit origins through environment policy. Isolation does not prevent network or file access. Avoid personal browser profiles, real purchases and sensitive traces.

## PostgreSQL

Use [Google MCP Toolbox](https://github.com/googleapis/mcp-toolbox#quick-start-prebuilt-tools) for schema discovery. Download the matching platform binary from the official [installation instructions](https://github.com/googleapis/mcp-toolbox#install-toolbox), verify the release through your approved distribution process and place the executable named `toolbox` on PATH. Check `toolbox --version`. The postgres table uses the [prebuilt PostgreSQL definition](https://github.com/googleapis/mcp-toolbox/blob/main/internal/prebuiltconfigs/tools/postgres.yaml). Set POSTGRES_HOST, POSTGRES_PORT, POSTGRES_DATABASE, POSTGRES_USER and POSTGRES_PASSWORD privately for a disposable local database. Use a role limited to connection and necessary schema visibility with no write privileges. Keep the client allowlist restricted to `list_tables`. Review the relationships of an example orders table. The upstream bundle includes arbitrary SQL capabilities, so enforce restrictions at the database too. Never point this sample at production.

## shadcn

Use [shadcn MCP](https://ui.shadcn.com/docs/mcp) to browse a component registry in a project that already uses it. Install Node.js and npm and review the project's components.json and configured registries. The shadcn table launches the pinned CLI in MCP mode. Public registry lookup requires no credentials. Use only trusted registries. Ask for a dialog component's dependencies, then inspect proposed code, scripts, styles and lockfile changes before separately authorizing installation. Keep this disabled for the Material UI profile unless the team explicitly adopts it.

## Documentation

Use [OpenAI's documentation MCP](https://developers.openai.com/resources/docs-mcp/) to check public developer references. The openaiDeveloperDocs table uses hosted HTTP, with no package, API key or account action. Permit only public documentation queries. Ask which fields a Codex skill requires and compare the source page. Avoid proprietary prompts and source excerpts.

## Jira

Use the hosted [Atlassian MCP v2 endpoint](https://support.atlassian.com/atlassian-ai-gateway/docs/how-to-upgrade-from-atlassian-mcp-v1-to-atlassian-mcp-v2/) for approved Jira Cloud context. No local package. Enable the atlassian table, run `codex mcp login atlassian` in the repository and complete browser OAuth with the approved site and identity. Obtain administrator consent where necessary. Limit project visibility and reject unnecessary scopes. Read one ticket's acceptance criteria and compare them to the intake record. Ticket updates and comments require separate permission. If the tenant or client lacks support, use a redacted export.
