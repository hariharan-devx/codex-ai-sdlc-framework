# Implementation boundaries

## Frontend

Compose semantic controls using the local design system. Extract components for repeated behavior or an independent responsibility. Keep form state local, derive display values and give remote data one cache owner. Check submit validation on both sides. Cover keyboard order, focus after errors, accessible labels and status announcements, contrast, zoom, narrow and wide layouts. Prevent duplicate submits. Distinguish loading, empty, success, offline and recoverable error states. Invalidate only affected cache keys.

## Backend

Keep transport parsing and DTO validation at the edge, policy and invariants in services, parameterized queries in repositories. Authenticate before resolving tenant context and authorize each action and resource. Explicitly select response fields. Specify error codes and safe messages with correlation IDs. Bound pagination and fan-out. Inspect query counts and plans for hot paths, set deadlines and measure tail latency. Avoid sensitive logs.

## Database

Model ownership, keys, relationship cardinality, nullability, precision and deletion behavior. Enforce invariants with foreign keys, unique and check constraints. Choose indexes from actual filters and ordering. Verify write cost and plans on representative data. Define transaction boundary, isolation and concurrent-write behavior. Expand compatibly, backfill in resumable batches, verify counts and constraints, switch reads, then retire old columns in a separate authorized change. Rehearse lock budgets, restore or forward repair and old/new client compatibility on disposable data.

## Integrations

Write a versioned contract with examples, pagination, error taxonomy, credential scope and deadline. Retry only transient failures with a cap, jitter and a total budget. Honor retry hints. Use a durable idempotency key bound to actor and payload for side effects. Reconcile ambiguous timeouts before repeating work. Verify webhook signatures using provider libraries over original bytes, enforce freshness, deduplicate delivery IDs and handle reordering. Isolate unavailable services with bounded queues, fallback or explicit failure. Test provider drift against fixtures and an authorized sandbox.
