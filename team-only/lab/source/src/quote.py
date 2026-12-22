from src import prices


def _cents(x):
    return int(x * 100 + 0.5) / 100


def quote(pages, copies, paper="a4", colour=False, duplex=False,
          member=None,  #@4
          staple=False,  #@6
          rush_hours=None,  #@9
          coupon=None,  #@11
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
        if copies > 50:  #@7
            t = t * 0.9  #@7
    elif paper == "a3":  #@2
        if duplex:  #@2
            sheets = (pages + 1) // 2  #@2
        else:  #@2
            sheets = pages  #@2
        if colour:  #@2
            one = _cents(pages * prices.INK_COLOUR * 2 + sheets * prices.SHEET_A3)  #@2
        else:  #@2
            one = _cents(pages * prices.INK_BLACK * 2 + sheets * prices.SHEET_A3)  #@2
        t = one * copies  #@2
        if copies >= 50:  #@8
            t = t * 0.9  #@8
    else:
        raise KeyError(paper)
    if member == "student":  #@4
        t = t * 0.9  #@4
        if staple:  #@6
            t = t + prices.STAPLE * copies  #@6
    elif member == "staff":  #@6
        if staple:  #@6
            t = t + prices.STAPLE * copies  #@6
        t = t * 0.9  #@6
    else:  #@6
        if staple:  #@6
            t = t + prices.STAPLE * copies  #@6
    if rush_hours is not None:  #@9
        if rush_hours < 2:  #@9
            t = t * 1.5  #@9
        elif rush_hours < 24:  #@9
            t = t * 1.2  #@9
    if coupon:  #@11
        t = t - coupon  #@11
        if t < 0:  #@11
            t = 0  #@11
    if not colour:  #@12
        if t < prices.MINIMUM:  #@12
            t = prices.MINIMUM  #@12
    return _cents(t)
