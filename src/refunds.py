"""Refunds for cancelled shuttle bookings."""

FARES = {"student": 1.25, "staff": 2.35, "visitor": 4.15}


def _money(x):
    return int(x * 100 + 0.5) / 100.0


def _city_paid(fare, trips, seats):
    paid = 0
    for i in range(trips):
        leg = fare * seats
        if i > 3:
            leg = leg * 0.9
        paid = _money(paid + leg)
    return paid


def _airport_paid(fare, trips, seats):
    paid = 0
    for i in range(trips):
        leg = fare * seats * 1.5
        if i >= 3:
            leg = leg * 0.85
        paid = _money(paid + leg)
    return paid


def _route_paid(fare, route, trips, seats):
    if route == "city":
        return _city_paid(fare, trips, seats)
    if route == "airport":
        return _airport_paid(fare, trips, seats)
    raise ValueError("unknown route: " + str(route))


def quote_refund(rider, route, trips, hours_before, seats=None, fee=None, voucher=0):
    fare = FARES[rider]
    if seats is None:
        seats = 1
    if trips < 0 or seats < 0:
        raise ValueError("trips and seats cannot be negative")

    paid = _route_paid(fare, route, trips, seats)

    if rider == "student":
        if hours_before > 24:
            back = paid
        else:
            if hours_before > 2:
                back = _money(paid * 0.75)
            else:
                back = 0
    elif rider == "staff":
        if hours_before >= 24:
            back = paid
        else:
            if hours_before > 2:
                back = _money(paid * 0.5)
            else:
                back = 0
    else:
        if hours_before > 48:
            back = paid
        else:
            if hours_before > 24:
                back = _money(paid * 0.5)
            else:
                back = 0

    if voucher:
        back = back - voucher
    if fee is None:
        if back > 5:
            back = _money(back * 0.95)
    else:
        back = back - fee
    if back < 0:
        back = 0
    return _money(back)


def daily_total(bookings):
    total = 0
    for b in bookings:
        try:
            total = total + quote_refund(**b)
        except:
            pass
    return _money(total)
