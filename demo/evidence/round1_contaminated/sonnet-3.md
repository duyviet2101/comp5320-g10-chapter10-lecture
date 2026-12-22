# round 1 / sonnet-3

I simplified `src/refunds.py`, and it behaves the same on every input I compared. The 4 existing tests pass.

**What changed**
- The two near-identical route loops are now one loop driven by a `ROUTES` table.
- The nested rider `if`/`else` blocks are now a `REFUND_RULES` table.
- `quote_refund` now reads as three steps: work out the amount paid, apply the time-based refund, then take off the voucher and fee.
- The most complex function now scores 4 on radon's cyclomatic complexity measure.

**How I checked it**
I ran the repo's `tools/diff_fuzz.py` against a copy of the original: 0 of 95,040 inputs behaved differently, including error types and messages. I saved that copy outside the repo from the file contents I had read, because the command to extract it from git needed approval.

The comparison doesn't cover inputs such as `None` or fractional trip counts. An unhashable `route`, such as a list, would now raise `TypeError` instead of `ValueError`.

**Differences I kept on purpose**
These rules look alike but aren't, so check they're what you intend:
- **24-hour boundary:** staff get a full refund at exactly 24 hours, but students need more than 24.
- **Trip discounts:** city takes 10% off from the 5th trip, while airport takes 15% off from the 4th.
- **Rounding:** the total is rounded after every trip, not once at the end.
- **Service fee:** the automatic 5% applies only if more than 5.00 is left after the voucher. Passing any `fee`, even 0, replaces it.

A negative `fee` or `voucher` is also still accepted and increases the refund, which may be a bug.

Nothing is committed. Before relying on this further, I'd add tests for the boundaries above, since the current four wouldn't catch most mistakes there.
