import pytest

from src.refunds import daily_total, quote_refund


def test_student_gets_full_refund_two_days_before():
    assert quote_refund("student", "city", 2, 48) == 2.50


def test_no_refund_at_the_last_minute():
    assert quote_refund("staff", "city", 1, 1) == 0


def test_visitor_airport_partial_refund():
    assert quote_refund("visitor", "airport", 2, 30) == 5.92


def test_unknown_route_is_rejected():
    with pytest.raises(ValueError):
        quote_refund("student", "moon", 1, 48)


def test_daily_total_adds_refunds():
    booking = {"rider": "student", "route": "city", "trips": 1, "hours_before": 48}
    assert daily_total([booking, booking]) == 2.50
