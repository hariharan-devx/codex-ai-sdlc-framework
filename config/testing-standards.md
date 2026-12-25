# Behavior-based testing

Find the existing runner, baseline command and CI flags. Use a clean local test database, deterministic seeds and clock, fake external transports and independent teardown. Capture baseline failures separately. If a runner is absent, use a minimal native harness with a documented command and a known-failing control before adding dependencies.

For risky code first pin observable behavior, including legacy oddities, with characterization tests. Label intended deltas separately. RED means the new assertion fails for the expected behavior. Resolve setup or import failures first. GREEN means the smallest fix passes it. REFACTOR in small steps, rerunning the focused suite and adjacent regression tests. A test must fail when the relevant behavior is broken. Avoid tautologies, blind snapshot updates, mocking the unit under test, arbitrary sleeps and coverage-only assertions.

| Layer | Evidence to collect |
| --- | --- |
| Unit | Pure business rule at below, equal and above limits |
| Integration | Real adapter, transaction rollback and concurrency in isolation |
| API | Schema, status, denial and error envelope |
| Component | Accessible name, state transitions, validation and retry |
| E2E | User-visible journey through the deployed test stack |
| Regression | Original failure plus unaffected neighboring paths |
| Smoke | Startup, health and one critical read against an approved target |
| Contract | Producer and consumer agree on version, optional fields and failures |
| Performance | Same dataset and warm-up, p95 and throughput against agreed budget |
| Accessibility | Keyboard, zoom, focus, screen reader and automated checks |

Map each criterion to positive, negative, edge and boundary scenarios as relevant. Include malformed inputs, competing updates and downstream failures. Report exact commands, scope, environment and observed result. Use passed or failed only after execution, blocked with the missing prerequisite, and not-run for work left unexecuted by choice. Record flaky reruns, omissions and residual risk in the [test report](../templates/test-report-template.md).
