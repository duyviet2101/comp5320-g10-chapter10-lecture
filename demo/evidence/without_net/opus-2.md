# without_net / opus-2

Model: claude-opus-5-6. Started (UTC): 2026-12-22T04:39:19Z. Duration: 62 s.

## Checks

```text
76 passed in 0.05s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 57:0 quote_refund - B (8)
    F 42:0 _refund_rate - A (5)
    F 32:0 _amount_paid - A (3)
    F 86:0 daily_total - A (3)
    F 27:0 _money - A (1)
    C 15:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I've rewritten `src/refunds.py`, and refund amounts are the same as before. All 5 existing tests pass. I also compared the old and new versions on 724,416 input combinations, including invalid ones, and found no differences in results or errors. Nothing is committed.

**What changed**
- **Routes:** the two copied trip loops are now one, and each route's multiplier and discount sit in a small `ROUTES` table. Adding a route takes one line.
- **Refund rules:** the nested `if/else` blocks are now a short `_refund_rate` function.
- **`quote_refund`:** it now reads as a sequence of steps: validate, amount paid, refund share, voucher, fee. The service fee numbers have names, and the docstring lists the errors it can raise.
- **`daily_total`:** the bare `except: pass` is gone. Bad bookings are still skipped, but each one now logs a warning, and Ctrl-C is no longer swallowed. **This is the one intended behaviour change**, so the nightly job may now print warnings to stderr.

**Oddities I kept, which you may want to check**
- Staff get a full refund at exactly 24 hours, but students need more than 24 and visitors more than 48.
- City discounts start on the 5th trip, and airport discounts on the 4th.
- Passing `fee=0` means no fee, while leaving it out charges 5% on refunds over $5. A refund of $5.01 therefore pays out $4.76, less than a $5.00 refund.
- An unknown rider raises `KeyError`, while an unknown route raises `ValueError`. `desk.py` only catches the `KeyError`, so an unknown route crashes `refund_message`.

The 5 tests don't cover vouchers, fees, trip discounts or the exact hour limits. I'd add tests for those next, since my comparison was a one-off and isn't in the repo.
