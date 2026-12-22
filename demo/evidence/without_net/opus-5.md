# without_net / opus-5

Model: claude-opus-5-6. Started (UTC): 2026-12-22T04:41:19Z. Duration: 69 s.

## Checks

```text
76 passed in 0.04s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 77:0 quote_refund - B (8)
    C 10:0 RiderRules - B (6)
    M 17:4 RiderRules.refund_rate - A (5)
    F 67:0 _amount_paid - A (3)
    F 106:0 daily_total - A (3)
    F 62:0 _money - A (1)
    C 28:0 RouteRules - A (1)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

I rewrote `src/refunds.py`, and refunds come out the same as before. All 5 existing tests pass.

Those tests cover few of the rules, so I also ran the old and new versions side by side on about 1.5 million input combinations. Every refund amount matched. The only difference is the wording of Python's `TypeError` when `hours_before` is `None` for staff.

**What changed**
- **Rules as data:** fares, time limits and discounts now sit in two small tables, `RIDERS` and `ROUTES`. They replace the nested `if`s and duplicated loops, so most rule changes are now a one-line edit. `RIDERS` also replaces the old `FARES` constant, which nothing else in the repo used.
- **Smaller functions:** the amount paid, the refund rate and the final quote are now separate steps. The service fee numbers have names, and the docstrings explain the less obvious behaviour.
- **Error handling:** `daily_total` used a bare `except:`, which also swallowed Ctrl-C. It now uses `except Exception`.

**Worth checking**

I left these as they were, because changing them would change refunds or reports:
- **Exact cutoff:** staff get a full refund at exactly 24 hours. Students at 24 and visitors at 48 only get a partial one.
- **Trip discounts:** the city discount starts on the 5th trip, but the airport discount starts on the 4th.
- **Skipped bookings:** `daily_total` silently ignores bookings it can't price, so bad data makes the nightly total too low with no warning. I'd log these.
- **Unknown routes:** `refund_message` in `desk.py` handles an unknown rider, but an unknown route raises an error.

None of these cutoffs or discounts are covered by the existing tests, so I'd add tests for them before the next rule change. Nothing is committed. My comparison script is still in `/tmp/refunds_check_r2_20261222` and can be deleted.
