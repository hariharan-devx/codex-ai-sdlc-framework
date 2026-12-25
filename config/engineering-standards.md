# Engineering decisions

Follow one representative request and one failure end to end. Record code locations, owners, invariants, trust zones, deployment units and side effects in the [map](../templates/architecture-template.md). Mark absences as unknown until checked. Inspect manifests, lockfiles and CI to select commands. Preserve supported runtimes and avoid a second toolchain for application code.

Choose the smallest solution meeting the criteria. Compare extending the present seam, changing a contract and doing nothing. Require measured benefit, transition cost and a rollback route before replacing an existing design. New dependencies need a capability gap, maintenance and license review, lockfile review and a removal path.

For a monolith follow call sites and shared transactions. For a modular monolith check module ownership, import direction and events. For microservices trace versioned producers, consumers and independent deploy order. In distributed flows document consistency lag, retries, out-of-order events, reconciliation and what happens after partial success. Define latency or throughput targets against a reproducible baseline when performance matters.

Use [coding practices](coding-standards.md) with the project profile named in [context](../knowledge/project-context/overview.md). Runtime configuration is validated at startup. Reject invalid or missing required values without echoing them. Keep public client settings separate from server-only settings.
