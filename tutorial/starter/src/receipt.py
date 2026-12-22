from src.quote import quote


def receipt_line(order):
    try:
        return f"{order['name']}: {quote(**order['job']):.2f} USD"
    except KeyError as e:
        return f"{order['name']}: we do not stock {e.args[0]} paper"


def day_total(orders):
    return round(sum(quote(**o["job"]) for o in orders), 2)
