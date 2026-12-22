# without_net / sonnet-4

Model: claude-sonnet-5-6. Started (UTC): 2026-12-22T04:40:29Z. Duration: 70 s.

## Checks

```text
76 passed in 0.06s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 67:0 quote_refund - B (8)
    F 58:0 _refundable - A (5)
    F 47:0 _amount_paid - A (3)
    F 102:0 daily_total - A (3)
    F 42:0 _round_money - A (1)
    C 9:0 Rider - A (1)
    C 19:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I've rewritten `src/refunds.py`, and the 5 existing tests pass.

**What changed**
- Fares, refund windows and trip discounts now live in two small tables, `RIDERS` and `ROUTES`, instead of repeated `if`/`else` branches.
- The work is split into two helpers, one for the amount paid and one for the refundable share.
- I added type hints and docstrings, and named the service fee values.
- The bare `except:` in `daily_total` now catches only the errors a bad booking raises. Ctrl-C and unexpected errors are no longer silently swallowed.
- `FARES` and `_money` are gone; `desk.py` and the tests don't use them.

**Checking behaviour**

I compared the old and new versions on 311,040 `quote_refund` inputs and 20,000 random `daily_total` batches. Refund amounts matched in every case, and so did the daily totals.

The one difference is in 2,700 inputs where a staff booking has `hours_before=None`. Both versions raise `TypeError`, but the message now names `>` instead of `>=`.

The comparison script is in `.pytest_cache/compare_refunds.py`, which git ignores. It isn't a permanent test, and the 5 existing tests cover only a few of the pricing rules. I can add tests for the boundaries and discounts if you like.

**Rules to check**

I kept these as they were, but they may not be intended:
- **Service fee:** a refund of 5.00 pays out 5.00, but 5.01 pays out 4.76.
- **Exactly 24 hours:** staff get a full refund, while students get only 75%.
- **Trip discounts:** city discounts start at the 5th trip, airport discounts at the 4th.
- **Negative values:** a negative `fee` or `voucher` is accepted and increases the refund.
- **Nightly report:** invalid bookings are still skipped without any warning, so the total can be too low without anyone noticing. Logging each skipped booking would be my first follow-up.
