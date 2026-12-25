"""Synthetic rule agreed for this example only. Amounts are in paise."""


def shipping(subtotal, coupon):
    if not 0 <= coupon <= subtotal:
        raise ValueError("invalid coupon")
    return 0 if subtotal - coupon >= 100_000 else 5_000
