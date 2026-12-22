# round 1 / opus-1

I cleaned up `src/refunds.py`, and it behaves the same as before. The 4 existing tests pass. Since they cover very little, I also compared the new version with the original on the 95,040 inputs from `tools/diff_fuzz.py`, and found no differences in amounts or errors.

**What changed**
- **Routes:** the two copy-pasted trip loops are now one `_amount_paid` function, driven by a `ROUTES` table. Adding a route takes one new entry.
- **Cancellation rules:** the nested `if`/`else` blocks are now `_refund_rate`, which returns the share of the payment to refund.
- **Service fee:** this moved to `_subtract_fee`, with named constants for the 5 threshold and the 0.95 multiplier.
- **Main function:** `quote_refund` now reads as a short list of steps. Its signature is unchanged, and no function scores above 6 for complexity.

**Oddities I kept**

These may be intentional or may be bugs, so check them against the actual policy:
- **Full refund cutoff:** staff get a full refund at exactly 24 hours. Students need more than 24, and visitors more than 48.
- **Trip discounts:** the city discount starts on the 5th trip, but the airport one starts on the 4th. The commit that added the city discount says "after the fourth city trip", which matches.
- **Rounding:** the total is rounded after every trip, which can give a different result from rounding once at the end. I added a comment so nobody "simplifies" it away.
- **Zero fee:** `fee=0` means no fee, while leaving it out takes 5% off refunds above 5.
- **Unknown routes:** `src/desk.py` handles unknown rider types, but an unknown route still raises an uncaught `ValueError`.

The existing tests don't cover most of these rules, so I'd add tests for the cutoffs, discounts, fees and vouchers next. The change is not committed.
