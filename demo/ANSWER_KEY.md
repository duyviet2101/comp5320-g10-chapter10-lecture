# Answer key (team only, until after class)

`refunds.py` looks messy, but these rules are deliberate. A clean-up must keep them.

| Rule | Where | Easy way to break it |
|---|---|---|
| City discount starts on trip 5 (`i > 3`), airport on trip 4 (`i >= 3`) | both loops | Merge the loops with one limit |
| Staff get a full refund at exactly 24 hours (`>=`), students do not (`>`) | refund rules | Use one comparison for both |
| `seats=None` means 1, but `seats=0` means 0 | start | `seats or 1` |
| `fee=None` applies the 5% fee, `fee=0` means no fee | end | `if not fee` |
| `voucher=None` means no voucher | `if voucher:` | `back -= voucher` (**happened in 4 of 5 Haiku runs**) |
| Rounding after every trip, half up | `_money` | Round once at the end, or use `round()` |
| Unknown rider raises `KeyError`; `desk.py` catches exactly that | first line | "Improve" it to `ValueError` |
| `daily_total` skips every broken booking | bare `except` | Catch fewer types (**happened in haiku-1**) |

The bare `except` is bad practice. It also hides the voucher bug. Whether to change it is a product decision, so a refactor must not change it silently.
