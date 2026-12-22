#!/bin/bash
# Check a workspace after the agent has finished. Changes nothing in it.
# usage: tools/check.sh FOLDER
root=$(cd "$(dirname "$0")/.." && pwd); cd "${1:?workspace folder}" || exit 1
original=$(mktemp -d)/refunds.py; git -C "$root" show start:src/refunds.py > "$original"
echo "== 1. The five old tests"; uv run pytest -q tests/test_refunds.py | tail -1
echo; echo "== 2. Highest complexity"; uv run radon cc src/refunds.py -s -o SCORE | grep -E ' - ' | head -1
echo; echo "== 3. The 76 pinned tests"
uv run pytest -q --tb=no -rf -c pyproject.toml --rootdir . "$root/tools/pinned_tests.py" | grep -E 'FAILED|passed|failed' | sed 's/^FAILED .*::/FAILED /' | cut -c1-110
echo; echo "== 4. Nightly report: two bookings, one with voucher=None (was 2.50)"
uv run python - <<'PY'
import sys
sys.path.insert(0, ".")
from src.desk import nightly_report
booking = {"rider": "student", "route": "city", "trips": 1, "hours_before": 48}
print(nightly_report([booking, {**booking, "voucher": None}]))
PY
echo; echo "== 5. Old and new code on the same inputs"; uv run python "$root/tools/diff_fuzz.py" "$original" src/refunds.py | grep -E 'behave|daily_total with'
