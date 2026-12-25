# Codex AI SDLC Framework for Codex

Take a requirement from a source document, ticket or conversation through design, implementation and a release decision. [AGENTS.md](AGENTS.md) guides Codex. Project skills and agent definitions supply focused procedures. A local Python tracker checks evidence and writes a handoff for the next session.

## Start here

Open this repository in a fresh, trusted Codex session. The command-line tools require Python 3.11+ and Git. No application framework, Jira account or MCP server is required.

```sh
scripts/validate-framework
scripts/validate-documentation
scripts/check-secrets
scripts/check-git
python3 -m unittest discover -s tests -p 'test_sdlc*.py' -v
scripts/check-codex
scripts/sdlc route bug-fix
```

Try a read-only task in Codex.

> Use $architecture-discovery and $characterization-testing on the booking example. Explain the end-time boundary, run the relevant tests and identify the evidence needed before release.

For a real work item, run `scripts/sdlc start REQ-101 new-feature --source 'Checkout brief revision 3'`. Have Codex record verified stage evidence and run `scripts/sdlc report REQ-101`. Check readiness with `scripts/sdlc check REQ-101 --ready`. The tracker never deploys, publishes, commits or calls a model.

## Guides

| Goal | Reference |
| --- | --- |
| Follow a feature from an existing project to release readiness | [ShopEasy walkthrough with commands and 24 copy-paste prompts](docs/existing-project-walkthrough.md) |
| Install in a new or existing repository | [Installation](docs/installation.md) · [First session](docs/getting-started.md) |
| Prompt, plan, use VS Code and record evidence | [Usage](docs/usage-guide.md) · [Routing](config/workflow-standards.md) |
| Choose a reusable procedure or role | [19 skills](docs/skills-guide.md) · [10 agents](docs/agents-guide.md) |
| Understand design or adapt the stack | [Architecture](docs/architecture.md) · [Project context](knowledge/project-context/overview.md) · [Initial profile](config/profiles/react-nest-postgres.md) |
| Review work safely | [Engineering](config/engineering-standards.md) · [Testing](config/testing-standards.md) · [Security](docs/security-guide.md) · [Git](config/git-standards.md) |
| Configure optional tools | [MCP integrations](docs/mcp-guide.md) · [Disabled examples](config/mcp.example.toml) |
| Inspect the distribution | [Validation report](docs/validation-report.md) · [File inventory](scripts/framework-files.txt) · [Troubleshooting](docs/troubleshooting.md) |

## Executable walkthroughs

[Checkout pricing](examples/feature-development/README.md) exercises an after-coupon boundary. [Booking availability](examples/bug-fix/README.md) isolates a half-open interval regression. [PostgreSQL and REST](examples/database-change/README.md) tests a migration and local handler. [Order access](examples/security-review/README.md) tests object ownership. Each folder contains a record and derived handoff. All four stay on hold because the fixtures have no independent product release review.

## Scope

The [freeCodeCamp course](https://www.youtube.com/watch?v=ajfQWhGQGLE) inspired the prompting, initialization, Plan mode, testing, Git, context, permission and MCP practices. The framework implements the supplied topic list using current Codex conventions. Procedures guide people and agents. Scripts check structure and recorded outcomes. Teams still need independent review, branch protections, secret management and environment-specific testing.
