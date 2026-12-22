# without_net / sonnet-3

Model: claude-sonnet-5-6. Started (UTC): 2026-12-22T04:39:22Z. Duration: 34 s.

## Checks

```text
76 passed in 0.05s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 63:0 quote_refund - B (7)
    F 48:0 _refund_rate - A (5)
    F 33:0 _amount_paid - A (4)
    F 100:0 daily_total - A (3)
    F 28:0 _round_money - A (1)
    C 12:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I cleaned up `src/refunds.py`, the only file changed. The 5 existing tests pass, and the old and new code matched on a grid of 198,000 `quote_refund` inputs (including errors) and 20,000 random `daily_total` lists.

**What changed**
- The two near-identical city and airport loops are now one, driven by a `ROUTES` table.
- The nested `if`/`else` refund tiers are now a small `_refund_rate` function.
- I added type hints and docstrings and named the service fee values.
- The bare `except:` in `daily_total` is now `except Exception`, so it no longer swallows Ctrl+C.

**One visible difference:** `daily_total` still skips a bad booking, but now logs it with a traceback instead of dropping it silently. With no logging setup, this appears on stderr in the nightly run.

**Left as it was, but worth checking** (changing any of these would change amounts or error handling):
- **24-hour boundary:** staff get a full refund at exactly 24 hours, but students don't (they get 75%). This may be a bug.
- **Negative values:** a negative `fee` or `voucher` isn't rejected and increases the refund.
- **Nightly total:** a skipped booking still leaves the report looking complete, with only the log to show something is missing.
- **Money as floats:** `Decimal` would be the usual choice, but switching could shift some results by a cent, so I kept the original rounding.

The existing tests don't cover the trip discounts, vouchers, fees or the exact time boundaries. My old-versus-new comparison was a one-off and isn't saved in the repo, so I can add tests for those rules if you like. I haven't committed anything.
