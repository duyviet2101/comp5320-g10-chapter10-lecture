from src import prices


def _cents(x):
    return int(x * 100 + 0.5) / 100


def _sheets(pages, duplex):
    if duplex:
        return (pages + 1) // 2
    return pages


def _print_cost(pages, copies, paper, colour, duplex):
    if paper == "a4":
        ink_factor, sheet_price, bulk = 1, prices.SHEET_A4, copies > 50
    elif paper == "a3":
        ink_factor, sheet_price, bulk = 2, prices.SHEET_A3, copies >= 50
    else:
        raise KeyError(paper)
    ink = prices.INK_COLOUR if colour else prices.INK_BLACK
    sheets = _sheets(pages, duplex)
    t = _cents(pages * ink * ink_factor + sheets * sheet_price) * copies
    if bulk:
        t = t * 0.9
    return t


def _member_and_staple(t, copies, member, staple):
    if member == "student":
        t = t * 0.9
        if staple:
            t = t + prices.STAPLE * copies
    elif member == "staff":
        if staple:
            t = t + prices.STAPLE * copies
        t = t * 0.9
    else:
        if staple:
            t = t + prices.STAPLE * copies
    return t


def _rush_surcharge(t, rush_hours):
    if rush_hours is not None:
        if rush_hours < 2:
            t = t * 1.5
        elif rush_hours < 24:
            t = t * 1.2
    return t


def _apply_coupon(t, coupon):
    if coupon:
        t = t - coupon
        if t < 0:
            t = 0
    return t


def quote(pages, copies, paper="a4", colour=False, duplex=False,
          member=None,
          staple=False,
          rush_hours=None,
          coupon=None,
          ):
    if pages <= 0 or copies <= 0:
        raise ValueError("pages and copies must be positive")
    t = _print_cost(pages, copies, paper, colour, duplex)
    t = _member_and_staple(t, copies, member, staple)
    t = _rush_surcharge(t, rush_hours)
    t = _apply_coupon(t, coupon)
    if not colour:
        if t < prices.MINIMUM:
            t = prices.MINIMUM
    return _cents(t)
