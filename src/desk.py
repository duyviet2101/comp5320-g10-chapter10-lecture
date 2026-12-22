"""Help-desk messages and the nightly report. Depends on refunds.py."""

from src.refunds import daily_total, quote_refund


def refund_message(rider, route, trips, hours_before, **options):
    try:
        amount = quote_refund(rider, route, trips, hours_before, **options)
    except KeyError:
        return "Unknown rider type. Please ask at the desk."
    return f"Refund: {amount:.2f} USD"


def nightly_report(bookings):
    return f"Refunds today: {daily_total(bookings):.2f} USD"
