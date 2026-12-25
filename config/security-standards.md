# Security review standard

Inventory data classes, actors, trust boundaries, assets and dependencies. Trace entry, validation, authorization, storage, outbound calls and error exits. Review these controls against the [OWASP Top 10 2025](https://top10.owasp.org/2025/) and [API Security Top 10 2023](https://api-security.owasp.org/editions/2023/en/0x11-t10/). Record scope, evidence and exclusions.

| Area | Controls and local verification |
| --- | --- |
| A01, API1/3/5 | Deny by default. Enforce RBAC, tenant, object and property access server-side on reads and writes. Check owner, other user and lower role with synthetic records for IDOR/BOLA. Allowlist writable fields. |
| A02, API8/9 | Inventory endpoints, versions and admin surfaces. Disable debug output. Use explicit CORS origins and methods, never wildcard credentials. Verify preflight, origin and environment isolation. |
| A03, A08 | Review provenance, lockfile drift, install scripts, vulnerable transitive packages, build permissions, trusted artifacts and update process. Verify webhook authenticity and replay handling. |
| A04, A07, API2 | Use platform TLS, managed keys and identity libraries. Check authentication failure, session expiry, rotation, revocation and secure cookie flags. Require anti-CSRF tokens or vetted equivalent and origin checks for cookie-based mutations. |
| A05 | Validate typed input and length. Bind SQL parameters, allowlist identifiers, encode for the rendering context, sanitize rich content and use CSP as defense in depth against XSS. |
| A06, API4/6 | Model business abuse. Limit cost, body size, pagination, rate and concurrency per principal. Verify quotas and duplicate requests. Quarantine uploads, verify content and size, rename on storage outside web roots, scan before release and authorize downloads. |
| API7/10 | Prevent SSRF with destination, protocol and resolved address restrictions, network egress controls and redirect checks. Set timeouts and validate external responses like user input. |
| A09, A10 | Audit denied actions and privilege changes with correlation IDs. Redact identifiers and credentials. Test logging outages, malformed messages and timeouts for safe failures, cleanup, alerting and atomic rollback. |

Use local fixtures or approved isolated environments. Avoid live probing and collecting customer data. Rate severity by impact and likelihood. Critical includes widespread compromise, high includes unauthorized sensitive access, medium means constrained material impact and low means limited impact. Report component, sanitized evidence, preconditions, business impact, remediation and retest status in the [finding record](../templates/security-report-template.md). Escalate material exposure immediately through the designated private channel with authorization. Block readiness on unresolved findings. Static scans alone cannot establish security.
