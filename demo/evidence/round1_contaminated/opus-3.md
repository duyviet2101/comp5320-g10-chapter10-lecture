# round 1 / opus-3

I've simplified `src/refunds.py`, and the 4 existing tests pass. I couldn't run the wider old-vs-new comparison because the command needed your approval. Comparing the two versions line by line, I found no change to refund amounts or error messages.

**What changed**
- **Routes:** a `ROUTES` table replaces the two nearly identical loops, so adding a similar route takes one line.
- **Structure:** `quote_refund` now reads as a short sequence of steps, with helpers for the amount paid, the refundable share and the fee. The highest complexity score of any function is now 6.
- **Service fee:** the 5 USD threshold and 5% fee are now named constants.
- **Unchanged:** the function's signature is the same, so `src/desk.py` needs no edits.

**Oddities I kept**

These may be intentional or old bugs, so check them against your actual policy:
- **24-hour cutoff:** staff get a full refund at exactly 24 hours before, but students need more than 24.
- **Trip discount:** it starts on the 5th city trip but the 4th airport trip. The commit message says "after the fourth city trip", so city looks intentional.
- **Rounding:** the total is rounded after every trip, which can give different cents than rounding once at the end.
- **Fees:** passing `fee=0` turns off the 5% service fee, and a negative fee increases the refund.

**Before you merge**

The 4 tests don't cover the discounts, vouchers, fees or exact cutoffs. To check those, run the repo's comparison tool:

```
git show HEAD:src/refunds.py > /tmp/original.py
python3 tools/diff_fuzz.py /tmp/original.py src/refunds.py
```

It should report 0 differences. I haven't committed anything.
