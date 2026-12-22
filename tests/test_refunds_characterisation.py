"""Characterisation tests: what src/refunds.py does NOW, not what it should do."""

import pytest

from src.refunds import daily_total, quote_refund

BASE = {"rider": "student", "route": "city", "trips": 1, "hours_before": 100}  # refunds 1.25


def outcome(function, *args, **kwargs):
    """The return value, or the type of the exception raised."""
    try:
        return function(*args, **kwargs)
    except Exception as error:
        return type(error)


# Trips 0 to 8, no fee. City discounts from the 5th trip, airport from the 4th.
@pytest.mark.parametrize("rider, route, expected", [
    ("student", "city", [0, 1.25, 2.5, 3.75, 5.0, 6.13, 7.26, 8.39, 9.52]),
    ("student", "airport", [0, 1.88, 3.76, 5.64, 7.23, 8.82, 10.41, 12.0, 13.59]),
    ("staff", "city", [0, 2.35, 4.7, 7.05, 9.4, 11.52, 13.64, 15.76, 17.88]),
    ("staff", "airport", [0, 3.53, 7.06, 10.59, 13.59, 16.59, 19.59, 22.59, 25.59]),
    ("visitor", "city", [0, 4.15, 8.3, 12.45, 16.6, 20.34, 24.08, 27.82, 31.56]),
    ("visitor", "airport", [0, 6.23, 12.46, 18.69, 23.98, 29.27, 34.56, 39.85, 45.14]),
])
def test_trip_counts(rider, route, expected):
    assert [quote_refund(rider, route, n, 100, fee=0) for n in range(9)] == expected


HOURS = [-1, 0, 2, 2.01, 23.99, 24, 24.01, 48, 48.01]


@pytest.mark.parametrize("rider, expected", [
    ("student", [0, 0, 0, 1.88, 1.88, 1.88, 2.5, 2.5, 2.5]),
    ("staff", [0, 0, 0, 2.35, 2.35, 4.7, 4.7, 4.7, 4.7]),
    ("visitor", [0, 0, 0, 0, 0, 0, 4.15, 4.15, 7.89]),
])
def test_notice_boundaries(rider, expected):
    assert [quote_refund(rider, "city", 2, h) for h in HOURS] == expected


# The loops round after every trip. Rounding once at the end would often differ.
@pytest.mark.parametrize("rider, route, trips, seats, expected", [
    ("student", "airport", 2, 1, 3.76),  # end rounding: 3.75
    ("staff", "airport", 3, 1, 10.59),  # end rounding: 10.58 or so
    ("staff", "airport", 10, 1, 31.59),  # end rounding: 31.55
    ("visitor", "airport", 10, 1, 55.72),  # end rounding: 55.71
])
def test_rounding_inside_loops(rider, route, trips, seats, expected):
    assert quote_refund(rider, route, trips, 100, seats=seats, fee=0) == expected


@pytest.mark.parametrize("changes, expected", [
    # seats
    ({"seats": None}, 1.25), ({"seats": 0}, 0), ({"seats": 2}, 2.5), ({"seats": 1.5}, 1.88),
    # default 5% fee applies only above 5
    ({"trips": 4}, 5.0), ({"seats": 4}, 5.0), ({"seats": 4.01}, 4.76),
    # explicit fee
    ({"fee": None}, 1.25), ({"fee": 0}, 1.25), ({"trips": 5, "fee": 0}, 6.13),
    ({"fee": 0.5}, 0.75), ({"fee": 99}, 0), ({"fee": -1}, 2.25),
    # voucher
    ({"voucher": 0}, 1.25), ({"voucher": None}, 1.25), ({"voucher": ""}, 1.25),
    ({"voucher": 0.25}, 1.0), ({"voucher": 99}, 0), ({"voucher": -10}, 10.69),
    ({"voucher": 1, "hours_before": 0}, 0), ({"voucher": -1, "hours_before": 0}, 1.0),
    # KeyError: unknown rider, checked before the trips check
    ({"rider": "alien"}, KeyError), ({"rider": "Student"}, KeyError),
    ({"rider": None}, KeyError), ({"rider": "alien", "trips": -1}, KeyError),
    # ValueError
    ({"trips": -1}, ValueError), ({"seats": -1}, ValueError), ({"route": None}, ValueError),
    ({"route": "moon", "trips": 0}, ValueError),
    # TypeError
    ({"rider": []}, TypeError), ({"trips": None}, TypeError), ({"trips": 1.5}, TypeError),
    ({"seats": "2"}, TypeError), ({"hours_before": None}, TypeError),
    ({"hours_before": None, "trips": 0}, TypeError), ({"hours_before": "48"}, TypeError),
    ({"fee": "1"}, TypeError), ({"voucher": "1"}, TypeError), ({"extra": 1}, TypeError),
])
def test_single_argument_changes(changes, expected):
    assert outcome(quote_refund, **{**BASE, **changes}) == expected


def test_missing_argument():
    assert outcome(quote_refund, "student", "city", 1) == TypeError


@pytest.mark.parametrize("changes, message", [
    ({"trips": -1}, "trips and seats cannot be negative"),
    ({"seats": -1}, "trips and seats cannot be negative"),
    ({"route": "moon"}, "unknown route: moon"),
    ({"route": None}, "unknown route: None"),
])
def test_our_error_messages(changes, message):
    with pytest.raises(ValueError) as caught:
        quote_refund(**{**BASE, **changes})
    assert str(caught.value) == message


# One broken booking between two good ones: it is silently left out.
@pytest.mark.parametrize("broken", [
    None, 3, "booking", {}, {"rider": "student"},
    {**BASE, "rider": "alien"}, {**BASE, "route": "moon"}, {**BASE, "trips": -1},
    {**BASE, "trips": None}, {**BASE, "hours_before": None}, {**BASE, "extra": 1},
])
def test_daily_total_skips_a_broken_booking(broken):
    assert daily_total([BASE, broken, BASE]) == 2.5


@pytest.mark.parametrize("bookings, expected", [
    ([], 0), ((), 0), (BASE, 0),
    ([BASE], 1.25), ([BASE] * 10, 12.5), ((b for b in [BASE, BASE]), 2.5),
    (None, TypeError), (5, TypeError),
])
def test_daily_total_inputs(bookings, expected):
    assert outcome(daily_total, bookings) == expected
