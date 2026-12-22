"""Compare two versions of refunds.py on the same generated inputs.

Usage: python tools/diff_fuzz.py ORIGINAL.py CHANGED.py
Exit code 0 = no difference found, 1 = behaviour differs.
"""

import importlib.util
import logging
import itertools
import sys


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    sys.modules[name] = module  # needed by dataclasses
    spec.loader.exec_module(module)
    return module


def outcome(func, args):
    try:
        return f"{float(func(*args)):.4f}"
    except Exception as error:  # the exception type is part of the behaviour
        return f"{type(error).__name__}: {error}"


INPUTS = list(itertools.product(
    ["student", "staff", "visitor", "alumni"],
    ["city", "airport", "moon"],
    [-1, 0, 1, 2, 3, 4, 5, 6, 10, 20],
    [0, 1, 2, 2.5, 3, 23, 24, 25, 47, 48, 49],
    [None, 0, 1, 2, 3, -1],
    [None, 0, 1, 2.5],
    [None, 0, 1, 50],
))


GOOD = {"rider": "student", "route": "city", "trips": 1, "hours_before": 48}
BAD_BOOKINGS = {
    "unknown rider": {**GOOD, "rider": "alumni"},
    "unknown route": {**GOOD, "route": "moon"},
    "trips is None": {**GOOD, "trips": None},
    "trips is text": {**GOOD, "trips": "2"},
    "hours_before missing": {k: v for k, v in GOOD.items() if k != "hours_before"},
    "extra field": {**GOOD, "note": "late bus"},
    "booking is None": None,
}


def check_daily_total(old, new):
    """One bad booking must not change how the good ones are reported."""
    changed = 0
    for name, bad in BAD_BOOKINGS.items():
        before = outcome(old.daily_total, ([GOOD, bad, GOOD],))
        after = outcome(new.daily_total, ([GOOD, bad, GOOD],))
        if before != after:
            changed += 1
            print(f"  daily_total with {name}\n    before: {before}\n    after:  {after}")
    print(f"{changed} of {len(BAD_BOOKINGS)} bad-booking cases behave differently")
    return changed


def main():
    logging.disable(logging.CRITICAL)
    old_module, new_module = load(sys.argv[1], "old"), load(sys.argv[2], "new")
    old, new = old_module.quote_refund, new_module.quote_refund
    diffs = [(a, outcome(old, a), outcome(new, a)) for a in INPUTS]
    diffs = [d for d in diffs if d[1] != d[2]]
    print(f"{len(diffs)} of {len(INPUTS)} inputs behave differently")
    seen = set()
    for args, before, after in diffs:
        key = (args[0], args[1], before.split(":")[0][:5].isalpha())
        if key not in seen and len(seen) < 8:
            seen.add(key)
            print(f"  quote_refund{args}\n    before: {before}\n    after:  {after}")
    changed = check_daily_total(old_module, new_module)
    return 1 if diffs or changed else 0


if __name__ == "__main__":
    sys.exit(main())
