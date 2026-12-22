# without_net / opus-4

Model: claude-opus-5-6. Started (UTC): 2026-12-22T04:40:29Z. Duration: 38 s.

## Checks

```text
76 passed in 0.04s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 57:0 quote_refund - B (8)
    F 42:0 _refund_rate - A (5)
    F 32:0 _amount_paid - A (3)
    F 84:0 daily_total - A (3)
    F 27:0 _money - A (1)
    C 15:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I've rewritten `src/refunds.py`, and it calculates the same refunds as before. All 5 existing tests pass. I also compared it with the original on about 591,000 input combinations, including edge cases and invalid input, and found no differences in results or errors.

**What changed**
- **Routes:** the two near-identical trip loops are now one function, with each route's prices and discounts in a `ROUTES` table. A new route with the same kind of pricing is one more entry.
- **Cancellation rules:** the nested `if/else` blocks are now one short function, `_refund_rate`.
- **Service fee:** the unexplained `5` and `0.95` are now named constants.
- **Bad bookings:** `daily_total` used a bare `except: pass`, which hid every error and even blocked Ctrl-C. It still skips bad bookings, but now **logs a warning** with the booking's position and the error. This is the one intentional behaviour change, so the nightly job may show new warnings.

The function signatures are the same, so `desk.py` needed no changes.

**Oddities I kept, because changing them would change payouts**
- Staff get a full refund at exactly 24 hours, but students need more than 24 and visitors more than 48.
- The city discount starts on the 5th trip, and the airport discount on the 4th.
- The running total is rounded after every trip, so it can differ by a cent or so from rounding once at the end.
- The automatic 5% fee makes some larger refunds smaller than ones just under the limit: $5.00 pays $5.00, but $5.01 pays $4.76.
- The nightly total leaves out skipped bookings, and the report doesn't say so.

If any of these are mistakes, they're now easy to fix. The existing tests don't cover most of these rules, so I'd add tests for them before anyone changes the file again. I can write those if you'd like. Nothing is committed yet.
