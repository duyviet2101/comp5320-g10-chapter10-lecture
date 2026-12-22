# without_net / sonnet-5

Model: claude-sonnet-5-6. Started (UTC): 2026-12-22T04:41:09Z. Duration: 65 s.

## Checks

```text
76 passed in 0.04s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 67:0 quote_refund - B (8)
    C 9:0 Rider - B (6)
    M 16:4 Rider.refund_rate - A (5)
    F 55:0 _price - A (3)
    F 105:0 daily_total - A (3)
    F 50:0 _round_cents - A (1)
    C 28:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I rewrote `src/refunds.py`, and the 5 existing tests pass.

**What changed**
- The `if`/`else` chains for riders and the two copied route loops are now two small tables, `RIDERS` and `ROUTES`. Changing a fare or threshold means editing one line.
- The pricing loop is now its own function, and the unexplained fee numbers have names.
- I added type hints and docstrings.
- In `daily_total`, the bare `except:` now catches only errors from bad bookings, so it no longer swallows Ctrl+C or unrelated failures.

**What should behave the same**
I intended no change to refund amounts, and `src/desk.py` needs no edits. I checked this by reading the two versions and running the tests. The tests don't cover discounts, fees, vouchers or the exact time cutoffs.

I wrote a script that compares old and new results across many inputs, but **it has not run** because it needed your approval. To run it from the repo root before committing:

```
python3 <temp folder>
```

**Questions for you**
I kept these as they were, because changing them could change amounts or reports:
- **Staff cutoff:** staff get a full refund at exactly 24 hours, but students need more than 24. Is that intended?
- **Skipped bookings:** `daily_total` still drops invalid bookings without saying so, which can make the nightly total too low. I'd suggest logging them.
- **Money as floats:** `Decimal` would be safer, but some results could differ by a cent.
- **Negative fee or voucher:** both are accepted and can increase the refund. You may want to reject them.

Nothing is committed.
