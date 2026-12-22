# round 1 / sonnet-1

I cleaned up `src/refunds.py`, and it behaves the same as before. The 4 existing tests pass, and `tools/diff_fuzz.py` found 0 differences from the original across 95,040 generated inputs.

**What changed**
- `quote_refund` keeps its signature and now reads as three steps: work out the amount paid, apply the notice rules, then apply deductions.
- The two near-identical city and airport loops are now one loop, with each route's numbers in a `ROUTES` table.
- The nested `if`/`else` blocks are now flat.
- Each function now has a cyclomatic complexity of 5 or less.

**Differences I kept on purpose**

These look inconsistent, so check that they're intended:
- **24 hours' notice:** staff get a full refund at exactly 24 hours, but students need more than 24.
- **Discounts:** city discounts start on the 5th trip, airport discounts on the 4th.
- **Service fee:** the 5% is taken only when the refund is above 5, so a refund just over 5 pays out less than one of exactly 5. Passing `fee=0` waives it.
- **Negative values:** negative `trips` and `seats` are rejected, but a negative `fee` or `voucher` is accepted and increases the refund.

The changes aren't committed. The comparison only covers the inputs the tool generates, so it's strong evidence rather than proof.
