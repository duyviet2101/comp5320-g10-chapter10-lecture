# round 1 / sonnet-2

I refactored `src/refunds.py`, and all 4 existing tests pass. **I haven't verified that old and new behave identically**, because my comparison run needed approval and didn't execute.

**What changed**
- The two near-identical route loops are now one, with each route's numbers in a `ROUTES` table.
- The nested refund conditions moved into `_refund_for_notice`, with one line of thresholds per rider.
- The fee and clamp-to-zero logic is flatter, and there are now docstrings.

I meant to keep all results the same, including the per-leg rounding, the order of error checks, and the `KeyError` that `src/desk.py` relies on for unknown riders.

**To check it**, run the repo's comparison tool against the last commit. In this session, you can type:

```
! git show HEAD:src/refunds.py > /tmp/refunds_orig.py && python3 tools/diff_fuzz.py /tmp/refunds_orig.py src/refunds.py
```

It should report 0 differences. It compares values as floats, so it won't notice an `int` versus `float` return type.

**Possible bugs I kept as they were.** Please check these against the real fare rules:
- **24 hours' notice:** staff get a full refund at exactly 24 hours, but students get only 75%.
- **Multi-trip discount:** it starts on the 5th leg for `city` but the 4th for `airport`.
- **Service fee:** passing `fee=0` waives the 5% fee, while leaving `fee` out applies it to refunds over 5. Because of that threshold, a refund of 5.01 pays out less (4.76) than a refund of 5.00.
- **Negative inputs:** negative `voucher` or `fee` values are accepted and increase the refund.
