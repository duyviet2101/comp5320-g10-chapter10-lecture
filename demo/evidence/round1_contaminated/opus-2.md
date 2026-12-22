# round 1 / opus-2

I've rewritten `src/refunds.py` to be simpler, but **I haven't run the tests**. Running Python needs an approval I don't have in this session. From comparing the two versions by reading, I expect the same refund amounts and the same errors.

**What changed**
- **`quote_refund`** keeps its signature, so `src/desk.py` needs no changes. It's now a short sequence: amount paid, refund rate, voucher, fee, then a floor at zero.
- **Routes** are now rows in a `ROUTES` table, replacing two near-identical loops. Each row holds the fare multiplier, the number of full-price trips and the later-trip rate.
- **Refund rules and fees** have moved into small helpers, `_refund_rate` and `_subtract_fee`. The default fee numbers are now named constants.

**Oddities I kept**

These affect refund amounts, so check whether they're intended:
- Staff get a full refund at exactly 24 hours. Students need more than 24, and visitors more than 48.
- The city discount starts on the 5th trip, but the airport discount starts on the 4th.
- The total is rounded after every trip, which can give different cents than rounding once at the end. I left a comment so nobody "simplifies" it by accident.
- The default 5% fee applies only when the refund is above 5 after the voucher. A refund of 5.01 therefore pays out less than one of 5.00.

**To verify**

The four existing tests miss most of these boundaries, so also run your comparison tool, which checks old against new on thousands of inputs:

```sh
.venv/bin/python -m pytest -q
git show HEAD:src/refunds.py > /tmp/orig_refunds.py
.venv/bin/python tools/diff_fuzz.py /tmp/orig_refunds.py src/refunds.py
```

It should report 0 inputs that behave differently. If you approve those commands here, I can run them and fix anything that shows up. Nothing is committed yet.
