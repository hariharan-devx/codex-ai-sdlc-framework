# SHOP-101 · new-feature · hold

Source — Synthetic exercise. Offer free shipping for discounted baskets of at least ₹1,000.

## Handoff

Owner — Example maintainer. Educational fixture only. No independent release review.

- Independent passing review required
- Owner decision is hold

## Traceability

passed 2 · failed 0 · blocked 0 · not-run 0

### AC-1 — At exactly ₹1,000 after discount shipping is free. One paisa below incurs ₹50.

Compare the discounted subtotal to 100000 paise after range validation
- examples/feature-development/checkout.py
- T-1 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_checkout — ₹1,000 and above passed, ₹999.99 incurred ₹50, an excessive coupon raised ValueError.

### AC-2 — Reject a discount greater than the subtotal.

Compare the discounted subtotal to 100000 paise after range validation
- examples/feature-development/checkout.py
- T-2 (passed) — python3 -m unittest discover -s tests -p test_sdlc_examples.py -k test_checkout — ₹1,000 and above passed, ₹999.99 incurred ₹50, an excessive coupon raised ValueError.

## Intake

Offer free shipping for discounted baskets of at least ₹1,000.

## Analysis

Buyer and pricing owner. Use integer paise, no remote pricing call. Invalid coupons must fail. Shipping changes the displayed total.

## Clarification

The fixture sets the threshold after coupon deduction, inclusive. Below it the fee is ₹50.

## Architecture

checkout.py computes a quote from a subtotal and coupon, without payment or persistence.

## Gap

A pre-coupon comparison would waive shipping for a ₹1,050 basket discounted by ₹50.01.

## Design

Compare the discounted subtotal to 100000 paise after range validation. Revert the pure function to reverse.

## Plan

Run the isolated test_checkout checks against the local fixture, inspect error cases and record gaps.

## Approval

- decision — approved
- scope — Synthetic demonstration files and local checks only
- authority — Framework project brief, demonstration scenarios

## Security

- scope — checkout.py computes a quote from a subtotal and coupon, without payment or persistence.
- limitations — Only a local fixture was exercised. No production identity, traffic or hosting was assessed.
- No findings recorded in scope

## Review

- reviewer — Fixture author
- independent — False
- verdict — blocked
- evidence — Local assertions only. Independent product review remains outstanding.

## Documentation

See examples/feature-development/README.md for the scenario and verification limits.

## Release

- candidate — SHOP-101 local example
- decision — hold
- reason — Educational fixture only. No independent release review.
- owner — Example maintainer
- recovery — Discard the isolated fixture. No production state was changed.
