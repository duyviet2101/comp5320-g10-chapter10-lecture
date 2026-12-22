# without_net / opus-1

Model: claude-opus-5-6. Started (UTC): 2026-12-22T04:38:28Z. Duration: 65 s.

## Checks

```text
76 passed in 0.04s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 42:0 _refund_rate - B (9)
    F 59:0 quote_refund - B (8)
    F 31:0 _amount_paid - A (3)
    F 89:0 daily_total - A (3)
    F 26:0 _money - A (1)
    C 14:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I've rewritten `src/refunds.py`, and all 5 existing tests pass. From reading the code, refund amounts should be unchanged, but **I haven't confirmed that by running old against new**. The tests don't cover fees, vouchers, multiple seats, trip discounts or most time limits.

I wrote a script that compares the two versions over several hundred thousand input combinations, but running it needed an approval I didn't have. I recommend running it before you merge or commit, because it compares against the version in `HEAD`:

`python3 <temp folder> <temp folder>`

**What changed**
- **Routes:** the two copied trip loops are now one, driven by a `ROUTES` table. A new route with the same kind of pricing is one extra line.
- **Structure:** the payment calculation and refund rates are now small separate functions instead of nested `if`/`else` blocks.
- **Readability:** the service fee numbers have names, and docstrings explain the rules that aren't obvious.
- **Bad bookings:** `daily_total` had a bare `except: pass` that hid every error. It still skips bad bookings, but now logs a warning with the error details. It also no longer swallows Ctrl-C.

**What I kept on purpose**
- Amounts are rounded after every trip, because rounding only at the end can change the cents.
- An unknown rider still raises `KeyError`, because `desk.py` relies on it for its help-desk message.
- The function arguments are the same, including `fee=None` (automatic 5% fee) being different from `fee=0` (no fee).

**Questions for you**
- Should staff get a full refund at exactly 24 hours? They do now, while students need more than 24 and visitors more than 48.
- Is the jump in the service fee intended? It applies to the whole refund once it passes $5, so a $5.01 refund pays out $4.76 while a $5.00 refund pays out in full.
- Should the nightly report show how many bookings were skipped? Right now its total can be too low, and only the log would tell you.
