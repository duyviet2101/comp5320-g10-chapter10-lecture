"""How strong is your safety net? Run in the starter folder: uv run python reveal.py

Part 1 puts eight wrong clean-ups into the ORIGINAL code, one at a time, and runs your tests.
Part 2 compares your current code with the original on many inputs.
Your files are not changed.
"""
import itertools
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
WRONG = [
    ("A3 discount starts at 51 copies, like A4", "if copies >= 50:", "if copies > 50:"),
    ("A4 discount starts at 50 copies, like A3", "if copies > 50:", "if copies >= 50:"),
    ("Staff discount also covers staples, moved before them",
     "        if staple:\n            t = t + prices.STAPLE * copies\n        t = t * 0.9",
     "        t = t * 0.9\n        if staple:\n            t = t + prices.STAPLE * copies"),
    ("rush_hours=0 is treated as 'no rush'", "if rush_hours is not None:", "if rush_hours:"),
    ("Rush price for exactly 2 hours is 50%, not 20%", "if rush_hours < 2:", "if rush_hours <= 2:"),
    ("Price of one copy is no longer rounded", "one = _cents(", "one = ("),
    ("Minimum charge also applies to colour", "if not colour:", "if True:"),
    ("Unknown paper raises ValueError, not KeyError", "raise KeyError(paper)", "raise ValueError(paper)"),
]


def original():
    return subprocess.run(["git", "show", "start:src/quote.py"], cwd=HERE, capture_output=True,
                          text=True, encoding="utf-8", check=True).stdout.replace("\r\n", "\n")


def tests_pass(folder, code):
    copy = Path(folder)
    shutil.copytree(HERE / "src", copy / "src", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copytree(HERE / "tests", copy / "tests", ignore=shutil.ignore_patterns("__pycache__"))
    shutil.copy(HERE / "pyproject.toml", copy)
    (copy / "src" / "quote.py").write_text(code, encoding="utf-8")
    result = subprocess.run([sys.executable, "-m", "pytest", "-q", "-x"], cwd=copy, capture_output=True, timeout=120)
    return result.returncode == 0


def run(code):
    with tempfile.TemporaryDirectory() as folder:
        return tests_pass(folder, code)


def outcome(function, *args):
    try:
        return round(function(*args), 6)
    except Exception as error:
        return type(error).__name__


def load(code):
    space = {"__name__": "quote_version"}
    exec(code, space)
    return space["quote"]


def compare(old_code, new_code):
    old, new = load(old_code), load(new_code)
    grid = itertools.product((0, 1, 3, 7, 20), (0, 1, 9, 49, 50, 51), ("a4", "a3", "a5"), (False, True), (False, True),
                             (None, "student", "staff", "alumni"), (False, True), (None, 0, 1, 2, 23, 24), (None, 0, 1, 500))
    total, different = 0, []
    for args in grid:
        total += 1
        before, after = outcome(old, *args), outcome(new, *args)
        if before != after:
            different.append((args, before, after))
    return total, different


def main():
    code = original()
    if not run(code):
        sys.exit("Your tests fail on the original code. Characterisation tests must pass on it first.")
    for name, old, _ in WRONG:
        assert old in code, name
    with ThreadPoolExecutor(4) as pool:
        survived = list(pool.map(run, [code.replace(old, new) for _, old, new in WRONG]))
    print("1. Wrong clean-ups caught by your tests\n")
    for (name, _, _), missed in zip(WRONG, survived):
        print(f"   {'MISSED' if missed else 'caught':>6}  {name}")
    print(f"\n   {survived.count(False)} of {len(WRONG)} caught\n")
    sys.path.insert(0, str(HERE))
    total, different = compare(code, (HERE / "src" / "quote.py").read_text(encoding="utf-8"))
    print(f"2. Your current code: {len(different)} of {total} inputs give a different result")
    for args, before, after in different[:3]:
        print(f"   quote{args}: was {before}, now {after}")


if __name__ == "__main__":
    main()
