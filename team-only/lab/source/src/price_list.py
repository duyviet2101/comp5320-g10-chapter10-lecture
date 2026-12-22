"""Reads the supplier's yearly price list."""


def read_price_list(text):
    out = {}
    for raw in text.split("\n"):
        line = raw.strip()
        if line and not line.startswith("#"):
            parts = line.split(";")
            if len(parts) >= 2:
                name = parts[0].strip().lower()
                price = parts[1].strip()
                if price.startswith("EUR"):
                    price = price[3:].strip()
                    rate = 1.08
                elif price.startswith("USD") or price.startswith("$"):
                    price = price.replace("USD", "").replace("$", "").strip()
                    rate = 1
                else:
                    rate = 1
                if "," in price and "." not in price:
                    price = price.replace(",", ".")
                elif "," in price:
                    price = price.replace(",", "")
                try:
                    value = float(price) * rate
                except ValueError:
                    continue
                if len(parts) > 2 and parts[2].strip():
                    pack = parts[2].strip()
                    if pack.isdigit() and int(pack) > 0:
                        value = value / int(pack)
                    elif pack == "ream":
                        value = value / 500
                    elif pack == "box":
                        value = value / 2500
                if name in out:
                    if value < out[name]:
                        out[name] = value
                else:
                    out[name] = value
    return out
