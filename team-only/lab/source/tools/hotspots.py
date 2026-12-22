"""List Python files by (number of commits that changed them) x (highest function complexity).

    uv run python tools/hotspots.py                  this folder
    uv run python tools/hotspots.py ../my-project    another Git repo
    uv run python tools/hotspots.py . --since "6 months ago"
"""
import argparse
import subprocess
from collections import Counter
from pathlib import Path

from radon.complexity import cc_visit

SKIP = {"tests", "test", "tools", ".venv", "venv", "node_modules", "migrations"}


def commits_per_file(repo, since):
    command = ["git", "-C", str(repo), "-c", "core.quotepath=off", "log", "--relative", "--name-only", "--pretty=format:"]
    if since:
        command.append(f"--since={since}")
    log = subprocess.run(command, capture_output=True, text=True, encoding="utf-8", check=True).stdout
    return Counter(line for line in log.splitlines() if line.endswith(".py"))


def highest_complexity(path):
    try:
        blocks = cc_visit(path.read_text(encoding="utf-8"))
    except (SyntaxError, UnicodeDecodeError):
        return None, "could not read"
    if not blocks:
        return 1, "-"
    worst = max(blocks, key=lambda block: block.complexity)
    return worst.complexity, worst.name


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("repo", nargs="?", default=".", type=Path)
    parser.add_argument("--since")
    options = parser.parse_args()
    rows = []
    for name, commits in commits_per_file(options.repo, options.since).items():
        path = options.repo / name
        if not path.exists() or SKIP & set(Path(name).parts[:-1]) or path.name.startswith("test_"):
            continue
        complexity, function = highest_complexity(path)
        if complexity is not None:
            rows.append((commits * complexity, commits, complexity, name, function))
    print(f"{'score':>6} {'commits':>8} {'complexity':>11}  file (most complex function)")
    for score, commits, complexity, name, function in sorted(rows, reverse=True)[:15]:
        print(f"{score:>6} {commits:>8} {complexity:>11}  {name} ({function})")


if __name__ == "__main__":
    main()
