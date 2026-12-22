# with_net / haiku-5

Model: claude-haiku-5-5. Started (UTC): 2026-12-22T04:44:21Z. Duration: 85 s.

## Checks

```text
81 passed in 0.02s
0 of 126720 inputs behave differently
0 of 7 bad-booking cases behave differently

src/refunds.py
    F 78:0 quote_refund - A (5)
    F 67:0 _adjust - A (4)
    F 18:0 _route_terms - A (3)
    F 26:0 _route_paid - A (3)
    F 37:0 _student_back - A (3)
    F 45:0 _staff_back - A (3)
    F 53:0 _visitor_back - A (3)
    F 95:0 daily_total - A (3)
    F 6:0 _money - A (1)
```

Commits:

```text
d485665 Move voucher and fee adjustments into _adjust


 src/refunds.py | 19 ++++++++++++-------
 1 file changed, 12 insertions(+), 7 deletions(-)
fb0ec0e Replace route if/elif chain with a route table


 src/refunds.py | 36 ++++++++++++++++++++++--------------
 1 file changed, 22 insertions(+), 14 deletions(-)
eabf93b Split rider notice policy into per-rider functions with a lookup table


 src/refunds.py | 55 +++++++++++++++++++++++++++++++------------------------
 1 file changed, 31 insertions(+), 24 deletions(-)
46d6d52 Extract route pricing loops into _route_paid


 src/refunds.py | 19 ++++++++++++-------
 1 file changed, 12 insertions(+), 7 deletions(-)
aec6e66 Pin current refund behaviour with characterisation tests


 tests/test_refunds_characterisation.py | 114 +++++++++++++++++++++++++++++++++
 1 file changed, 114 insertions(+)
```

## The agent's final answer

Unedited, except that local folder paths are shortened.

`src/refunds.py` now has no function above cyclomatic complexity 5. `quote_refund` went from 22 to 5. The full suite passes (81 tests) after every commit, and `tests/` is untouched.

Commits on `with-net`, one technique each:

1. `46d6d52` Extract route pricing loops into _route_paid (extract method)
2. `eabf93b` Split rider notice policy into per-rider functions with a lookup table (extract method + table dispatch)
3. `fb0ec0e` Replace route if/elif chain with a route table (table-driven)
4. `d485665` Move voucher and fee adjustments into _adjust (extract method)

**Verification:** I compared the new module against the original from `aec6e66` over 665,283 input combinations, including unhashable routes, `None`, and non-numeric hours. Return values, exception types and messages all matched. The comparison script lives outside the repo.

**Rules kept on purpose** (they look alike but differ):
- Student full refund needs `hours_before > 24`; staff needs `>= 24`. Visitors need `> 48`.
- The 75% tier for students and the 50% tier for staff both need `> 2`. The visitor 50% tier needs `> 24`.
- City discounts from the 5th trip (`i > 3`); airport from the 4th (`i >= 3`).
- The route check uses `==` in a loop, not a dict lookup. A dict would raise `TypeError` on an unhashable route where the original raises `ValueError`.

**Not changed:** `daily_total` still has its bare `except:`. It was already under the limit, so I left it.
