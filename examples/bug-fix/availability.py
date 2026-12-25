"""Confirmed bookings use half-open intervals on one shared timeline."""


def available(start, end, bookings):
    if start >= end:
        raise ValueError("invalid interval")
    return not any(start < until and end > since for since, until in bookings)
