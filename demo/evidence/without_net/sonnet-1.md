# without_net / sonnet-1

Model: claude-sonnet-5-6. Started (UTC): 2026-12-22T04:38:28Z. Duration: 53 s.

## Checks

```text
76 passed in 0.05s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 80:0 quote_refund - B (8)
    C 12:0 Rider - B (6)
    M 21:4 Rider.refund_rate - A (5)
    F 68:0 _price_paid - A (3)
    F 119:0 daily_total - A (3)
    F 63:0 _round_money - A (1)
    C 33:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I rewrote `src/refunds.py`, and the 5 existing tests pass. I also compared it with the original on 272,250 quote inputs and 20,000 daily totals, including invalid ones. Results, error types and error messages were identical.

**What changed**
- The nested `if`/`else` blocks for each rider are now one table (`RIDERS`) and one method, `refund_rate`.
- The two near-identical route loops are now one function driven by a `ROUTES` table.
- Magic numbers have names, and the code has type hints and docstrings.
- The money rounding works as before. I didn't switch to `round()` or change when rounding happens, because either could change amounts by a cent.

**One intentional difference:** `daily_total` used a bare `except: pass`, so bad bookings vanished from the report without a trace. It still skips them, but now logs a warning for each. It also only catches bad-data errors (`KeyError`, `TypeError`, `ValueError`, `OverflowError`), so anything unexpected, including Ctrl+C, now stops the run.

**Worth checking**
I kept these as they were, but some may be bugs:
- **Exactly 24 hours' notice:** staff get a full refund, but students get only 75%.
- **Bulk discounts:** city discounts start at the 5th trip, airport discounts at the 4th.
- **Negative values:** a negative `fee` or `voucher` is accepted and increases the refund.
- **Money as floats:** `Decimal` or whole cents would be safer, but changing this needs a decision on the rounding rules first.

The existing tests don't cover most of these rules, such as discounts, vouchers, fees or the 24-hour cases. I can add tests for them so a later change can't alter them unnoticed.
