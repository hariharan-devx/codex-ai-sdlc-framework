# Architecture and storage

The framework is a local command-line tool and repository guidance package. The [tracker entry point](../../scripts/sdlc) delegates routing and evidence checks to [sdlc_core](../../scripts/sdlc_core.py). Workflow tables are parsed on each command. The [architecture guide](../../docs/architecture.md) describes trust and ownership.

There is no application database, HTTP server or background worker. Each task ID names a local directory with record.json and handoff.md. An AC key joins acceptance, implementation and test records. Security and release evidence apply to the candidate. One writer updates each record. Git provides reviewed history when the team commits changes.

The [database example](../../examples/database-change/README.md) is isolated. On adoption inventory actual tables, relationships, ownership, migration tools and verified recovery procedures using the [database template](../../templates/database-template.md).
