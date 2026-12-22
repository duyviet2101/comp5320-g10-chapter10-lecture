from src import prices


def _cents(x):
    return int(x * 100 + 0.5) / 100


def quote(pages, copies, paper="a4", colour=False, duplex=False,
          member=None,
          staple=False,
          rush_hours=None,
          coupon=None,
          ):
    if pages <= 0 or copies <= 0:
        raise ValueError("pages and copies must be positive")
    if paper == "a4":
        if duplex:
            sheets = (pages + 1) // 2
        else:
            sheets = pages
        if colour:
            one = _cents(pages * prices.INK_COLOUR + sheets * prices.SHEET_A4)
        else:
            one = _cents(pages * prices.INK_BLACK + sheets * prices.SHEET_A4)
        t = one * copies
        if copies > 50:
            t = t * 0.9
    elif paper == "a3":
        if duplex:
            sheets = (pages + 1) // 2
        else:
            sheets = pages
        if colour:
            one = _cents(pages * prices.INK_COLOUR * 2 + sheets * prices.SHEET_A3)
        else:
            one = _cents(pages * prices.INK_BLACK * 2 + sheets * prices.SHEET_A3)
        t = one * copies
        if copies >= 50:
            t = t * 0.9
    else:
        raise KeyError(paper)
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
    if rush_hours is not None:
        if rush_hours < 2:
            t = t * 1.5
        elif rush_hours < 24:
            t = t * 1.2
    if coupon:
        t = t - coupon
        if t < 0:
            t = 0
    if not colour:
        if t < prices.MINIMUM:
            t = prices.MINIMUM
    return _cents(t)
