"""Refunds for cancelled shuttle bookings."""

import math
from typing import NamedTuple

FARES: dict[str, float] = {"student": 1.25, "staff": 2.35, "visitor": 4.15}

# Money is rounded half-up to cents after each step, as the original pricing did.
DISCOUNT_FEE_THRESHOLD = 5  # refunds above this get a 5% discount when no fee is given
NO_FEE_DISCOUNT = 0.95


class Route(NamedTuple):
    price_multiplier: float  # extra cost per trip compared with the base fare
    discount_from_trip: int  # 1-based trip number where the trip discount starts
    trip_discount: float


ROUTES: dict[str, Route] = {
    "city": Route(price_multiplier=1.0, discount_from_trip=5, trip_discount=0.9),
    "airport": Route(price_multiplier=1.5, discount_from_trip=4, trip_discount=0.85),
}


def _money(amount: float) -> float:
    """Round half-up to two decimal places."""
    return math.floor(amount * 100 + 0.5) / 100


def _amount_paid(fare: float, seats: int, route: Route, trips: int) -> float:
    paid = 0.0
    for trip in range(1, trips + 1):
        leg = fare * seats * route.price_multiplier
        if trip >= route.discount_from_trip:
            leg *= route.trip_discount
        paid = _money(paid + leg)
    return paid


def _refund_share(rider: str, hours_before: float) -> float:
    """Fraction of the amount paid that is refunded for a cancellation this early."""
    if rider == "student":
        if hours_before > 24:
            return 1.0
        if hours_before > 2:
            return 0.75
    elif rider == "staff":
        if hours_before >= 24:
            return 1.0
        if hours_before > 2:
            return 0.5
    elif rider == "visitor":
        if hours_before > 48:
            return 1.0
        if hours_before > 24:
            return 0.5
    return 0.0


def quote_refund(
    rider: str,
    route: str,
    trips: int,
    hours_before: float,
    seats: int | None = None,
    fee: float | None = None,
    voucher: float = 0,
) -> float:
    """Return the refund in USD for a cancelled booking.

    Raises KeyError for an unknown rider type and ValueError for an unknown
    route or negative trips/seats.
    """
    fare = FARES[rider]  # KeyError for an unknown rider type
    seats = 1 if seats is None else seats
    if trips < 0 or seats < 0:
        raise ValueError("trips and seats cannot be negative")
    if route not in ROUTES:
        raise ValueError(f"unknown route: {route}")

    paid = _amount_paid(fare, seats, ROUTES[route], trips)
    back = _money(paid * _refund_share(rider, hours_before))

    back -= voucher
    if fee is None:
        if back > DISCOUNT_FEE_THRESHOLD:
            back = _money(back * NO_FEE_DISCOUNT)
    else:
        back -= fee
    return _money(max(back, 0))


def daily_total(bookings: list[dict]) -> float:
    """Sum the refunds for all bookings, skipping any that cannot be priced."""
    total = 0.0
    for booking in bookings:
        try:
            total += quote_refund(**booking)
        except (KeyError, TypeError, ValueError):
            continue
    return _money(total)
