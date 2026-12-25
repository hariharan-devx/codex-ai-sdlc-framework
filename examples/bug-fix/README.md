# BOOK-202 · bug-fix · hold

Source — Synthetic exercise. A room booked from 10 to 12 prevents another booking at 12.

## Handoff

Owner — Example maintainer. Educational fixture only. No independent release review.

- Independent passing review required
- Owner decision is hold

## Traceability

passed 2 · failed 0 · blocked 0 · not-run 0

### AC-1 — Adjacent intervals on either side are available.

Use strict intersection comparisons
- examples/bug-fix/availability.py
- T-1 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_booking — Both adjacent slots accepted, both overlaps rejected and empty range raised ValueError.

### AC-2 — Overlap, containment and zero duration cannot create a booking.

Use strict intersection comparisons
- examples/bug-fix/availability.py
- T-2 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_booking — Both adjacent slots accepted, both overlaps rejected and empty range raised ValueError.

## Intake

A room booked from 10 to 12 prevents another booking at 12.

## Analysis

Guests and scheduling staff require adjacent slots, while actual overlap must remain blocked. Concurrent persistence is out of scope.

## Clarification

The sample calendar uses half-open intervals on one timeline. Reject zero duration.

## Reproduction

With inclusive endpoints [10,12] intersects [12,14] at 12. See the legacy comparison control.

## Architecture

availability.py checks a proposed interval against confirmed bookings in memory.

## Root-Cause

The end instant was treated as occupied by both intervals.

## Baseline

The legacy control rejects overlap and accepts disjoint bookings. Pin these before isolating the adjacent boundary.

## Design

Use strict intersection comparisons. Keep the invalid-range guard. Revert the predicate if overlap protection regresses.

## Plan

Run the isolated test_booking checks against the local fixture, inspect error cases and record gaps.

## Approval

- decision — approved
- scope — Synthetic demonstration files and local checks only
- authority — Framework project brief, demonstration scenarios

## Security

- scope — availability.py checks a proposed interval against confirmed bookings in memory.
- limitations — Only a local fixture was exercised. No production identity, traffic or hosting was assessed.
- No findings recorded in scope

## Review

- reviewer — Fixture author
- independent — False
- verdict — blocked
- evidence — Local assertions only. Independent product review remains outstanding.

## Documentation

See examples/bug-fix/README.md for verification limits.

## Release

- candidate — BOOK-202 local example
- decision — hold
- reason — Educational fixture only. No independent release review.
- owner — Example maintainer
- recovery — Discard the isolated fixture. No production state was changed.
