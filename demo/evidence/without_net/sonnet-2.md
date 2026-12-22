# without_net / sonnet-2

Model: claude-sonnet-5-6. Started (UTC): 2026-12-22T04:38:28Z. Duration: 50 s.

## Checks

```text
76 passed in 0.06s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 63:0 quote_refund - B (8)
    F 54:0 _refundable_amount - A (5)
    F 43:0 _amount_paid - A (3)
    F 92:0 daily_total - A (3)
    F 38:0 _round_money - A (1)
    C 7:0 Rider - A (1)
    C 16:0 Route - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I rewrote `src/refunds.py`, and the 5 existing tests pass. I also wrote a script comparing the old and new code over many input combinations, but running it needed approval that I didn't get, so **it never ran**. That the behaviour is unchanged rests on those 5 tests and my reading of the code, and the tests cover little of it.

**What changed**
- The per-rider `if`/`else` blocks are now one `RIDERS` table and one function.
- The two near-identical route loops are now one `ROUTES` table and one loop.
- The unexplained fee numbers are named constants, and the functions have clearer names and docstrings.
- The bare `except:` in `daily_total` now catches only `KeyError`, `TypeError` and `ValueError`.

**One intended difference:** `daily_total` used to skip any failing booking. Other errors now surface, such as the `OverflowError` from an infinite seat count, and would stop the nightly report.

**Kept as is, but worth checking** (changing any of these would change refund amounts or behaviour):
- Staff get a full refund at exactly 24 hours, but students don't.
- The city discount starts at the 5th trip, the airport one at the 4th.
- Passing `fee=0` waives the 5% service fee, while leaving `fee` out applies it to refunds over 5.
- `daily_total` still drops invalid bookings without any notice, so the report can be too low.
- In `src/desk.py`, `refund_message` handles an unknown rider but not an unknown route or negative numbers, which raise an error.

To run the comparison yourself before committing (it checks against `HEAD`), use this from the repo root:

```sh
PYTHONPATH=. uv run python <temp folder>
```

It should report 0 differences. Nothing is committed.
