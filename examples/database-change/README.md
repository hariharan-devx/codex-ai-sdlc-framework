# DATA-303 · database-change · hold

Source — Synthetic exercise. Allow an order owner to post a delivery note via POST /orders/{id}/notes.

## Handoff

Owner — Example maintainer. Educational fixture only. No independent release review.

- Independent passing review required
- Owner decision is hold

## Traceability

passed 2 · failed 0 · blocked 0 · not-run 0

### AC-1 — An owner can create a note and a retry keeps one row.

Add a child table with a unique pair and a foreign key
- examples/database-change/migration.sql
- examples/database-change/endpoint.py
- T-1 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_postgres_migration_and_handler — Owner received 201 and stable ID, other owner received 404, integrity and rollback assertions passed.

### AC-2 — Other owners receive 404. Blank and orphaned rows are rejected.

Add a child table with a unique pair and a foreign key
- examples/database-change/migration.sql
- examples/database-change/endpoint.py
- T-2 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_postgres_migration_and_handler — Owner received 201 and stable ID, other owner received 404, integrity and rollback assertions passed.

## Intake

Allow an order owner to post a delivery note via POST /orders/{id}/notes.

## Analysis

Buyer and fulfillment team need durable notes. Depend on orders.id. Keep existing orders valid and prevent duplicates or cross-owner writes.

## Clarification

The fixture trims spaces and accepts 1–500 characters. Repeating identical text returns the same ID.

## Architecture

endpoint.py validates requests. The test adapter scopes INSERT SELECT by order owner. migration.sql references orders.

## Baseline

The isolated cluster starts with one pre-existing order. No existing row needs a new field.

## Design

Add a child table with a unique pair and a foreign key. Revert client writes first and retain stored notes pending recovery review.

## Safety

Additive table only. Inspect foreign key locking and rehearse recovery before any real rollout.

## Plan

Run the isolated test_postgres_migration_and_handler checks against the local fixture, inspect error cases and record gaps.

## Approval

- decision — approved
- scope — Synthetic demonstration files and local checks only
- authority — Framework project brief, demonstration scenarios

## Migration

Temporary PostgreSQL upgraded the fixture. A repeated insert preserved one row. Orphans and blank bodies failed and transaction rollback restored the note.

## Security

- scope — endpoint.py validates requests. The test adapter scopes INSERT SELECT by order owner. migration.sql references orders.
- limitations — Only a local fixture was exercised. No production identity, traffic or hosting was assessed.
- No findings recorded in scope

## Review

- reviewer — Fixture author
- independent — False
- verdict — blocked
- evidence — Local assertions only. Independent product review remains outstanding.

## Documentation

See examples/database-change/README.md for verification limits.

## Release

- candidate — DATA-303 local example
- decision — hold
- reason — Educational fixture only. No independent release review.
- owner — Example maintainer
- recovery — Discard the isolated fixture. No production state was changed.
