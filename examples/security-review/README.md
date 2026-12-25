# SEC-404 · security-remediation · hold

Source — Synthetic exercise. Review a reported order IDOR with synthetic users only.

## Handoff

Owner — Example maintainer. Educational fixture only. No independent release review.

- Independent passing review required
- Owner decision is hold

## Traceability

passed 2 · failed 0 · blocked 0 · not-run 0

### AC-1 — The owner receives only id and total.

Check ownership before projection
- examples/security-review/orders.py
- T-1 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_order_isolation — Owner projection matched. Other user and missing orders returned the same empty 404.

### AC-2 — A different user cannot distinguish missing and inaccessible orders.

Check ownership before projection
- examples/security-review/orders.py
- T-2 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_order_isolation — Owner projection matched. Other user and missing orders returned the same empty 404.

## Intake

Review a reported order IDOR with synthetic users only.

## Analysis

An unrelated customer must never read another buyer’s total. The buyer still needs access. Avoid leaking object existence.

## Clarification

The scenario policy returns the same 404 and empty body for absent and inaccessible orders.

## Validation

Review the synthetic fixture only. The incoming allegation does not establish production exposure.

## Risk

Potential cross-customer data disclosure warrants high priority and private handling.

## Architecture

orders.py accepts a trusted session actor and projects only the allowed order fields.

## Baseline

Preserve the owner response and missing-order response.

## Design

Check ownership before projection. If a regression occurs, disable the read path until the guard is restored.

## Plan

Run the isolated test_order_isolation checks against the local fixture, inspect error cases and record gaps.

## Approval

- decision — approved
- scope — Synthetic demonstration files and local checks only
- authority — Framework project brief, demonstration scenarios

## Retest

Synthetic owner, other owner, absent order and missing session controls passed.

## Security

- scope — orders.py accepts a trusted session actor and projects only the allowed order fields.
- limitations — Only a local fixture was exercised. No production identity, traffic or hosting was assessed.

- id — F-1
- severity — high
- component — Order read policy
- conditions — Two synthetic actors and one owned order
- evidence — Reported missing owner check, assessed against the corrected local guard only.
- impact — Disclosure of another buyer’s order total
- remediation — Enforce actor ownership before serializing.
- status — verified

## Review

- reviewer — Fixture author
- independent — False
- verdict — blocked
- evidence — Local assertions only. Independent product review remains outstanding.

## Documentation

See examples/security-review/README.md for verification limits.

## Release

- candidate — SEC-404 local example
- decision — hold
- reason — Educational fixture only. No independent release review.
- owner — Example maintainer
- recovery — Discard the isolated fixture. No production state was changed.
