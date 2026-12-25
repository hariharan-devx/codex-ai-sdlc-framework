# Install without replacing project work

Requires Python 3.11 or newer, Git and a POSIX-compatible shell for the executable examples. The scripts use the Python standard library. Install the [Codex CLI](https://developers.openai.com/codex/cli/) using the approved distribution and sign in through the client. PostgreSQL server binaries are optional for the integration demonstration. No application stack or MCP installation is required.

## Use this checkout

Open the folder containing AGENTS.md. Inspect the project configuration and scripts before granting trust. Run the checks in [getting started](getting-started.md). Launch `codex` here or reopen the folder in the Codex IDE extension and start a new chat. Verify the effective permissions and ask which instructions apply. The [CLI probe](../scripts/check-codex) uses a temporary home and cannot verify your own account or overrides.

## Install into a new repository

From the framework root choose a new, empty sibling directory. The following commands create a local repository and preview every destination before copying.

```sh
target=../checkout-service
mkdir "$target" && git -C "$target" init -b feature/bootstrap
scripts/install-framework "$target"
scripts/install-framework "$target" --apply
cd "$target"
scripts/validate-framework
scripts/validate-documentation
scripts/check-secrets
scripts/check-git
scripts/check-codex
codex
```

In Codex ask it to inspect the new repository, replace framework-specific context with the verified product overview, select a matching profile if appropriate, and identify missing test commands. Start the first requirement using the [usage guide](usage-guide.md). Report files describe the source distribution and examples, never local product validation. No commit is created.

## Existing repository

Inspect status, instructions, .codex settings, skill names and ignored paths first. Work on an isolated topic branch. Pass the existing root as the install target. The [manifest](../scripts/framework-files.txt) excludes live task directories. A normal conflict aborts preflight without copying. Run a preview with `--keep-local` to preserve differing README.md, AGENTS.md, .env.example, .gitignore or .codex/config.toml. Repeat with `--keep-local --apply` only after review. All other collisions still stop installation. Manually reconcile retained files and rerun checks. The validators expect the documented root guidance, heading and sandbox defaults. Preserve stricter local controls and adapt validation expectations in a reviewed change if needed. Inspect the diff including untracked files. A filesystem error during copying can leave a partial install. Retry after inspecting status. Identical files are skipped.

Use a clean distribution as the source. The manifest copies listed files as they exist, including any edits to project context or configuration. Do not propagate confidential project-specific changes. Upgrades follow the same preview and conflict process. Do not blindly regenerate the manifest from a consuming project.

## Instruction hierarchy

[Codex discovery](https://learn.chatgpt.com/docs/agent-configuration/agents-md) starts with the first applicable instructions under CODEX_HOME, normally ~/.codex. The [global sample](../templates/global-instructions.md) is optional and inert. Review and merge personal defaults there yourself if desired. The framework and project share one root AGENTS.md. Add verified project commands there or point to project context. Put a tailored [module sample](../templates/module-instructions.md) in a module's AGENTS.md. Start Codex in that module for automatic inclusion. From the root, explicitly inspect nested guidance before editing.

Each directory contributes at most one file. AGENTS.override.md takes precedence over AGENTS.md, then configured fallbacks. The chain runs from the Git root to the working directory, with more specific instructions later. The default combined project limit is 32 KiB. Prefer linked references. Project TOML applies in trusted projects and is subject to managed policy, user settings and session overrides. No installer changes personal configuration.
