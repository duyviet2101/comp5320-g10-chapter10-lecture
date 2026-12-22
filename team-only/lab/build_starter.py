"""Build tutorial/starter/ and tutorial/starter.zip from team-only/lab/source/.

Lines in source/src/quote.py that end in "#@n" first appear in seeded commit n.
Usage: python3 team-only/lab/build_starter.py
"""
import os
import re
import shutil
import subprocess
import tempfile
import zipfile
from pathlib import Path

LAB = Path(__file__).resolve().parent
ROOT = LAB.parent.parent
SOURCE = LAB / "source"
MARK = re.compile(r"  #@(\d+)$")

# (date, message, files written). quote.py is cut to the commit's number; numbers in brackets change prices.
HISTORY = [
    (1, "2026-02-03", "Quote black and colour printing on A4"),
    (2, "2026-02-17", "Add A3"),
    (3, "2026-03-02", "Read the supplier price list"),
    (4, "2026-03-19", "Student discount"),
    (5, "2026-04-07", "Print receipts"),
    (6, "2026-04-28", "Stapling, and staff discount"),
    (7, "2026-05-20", "Bulk discount for A4"),
    (8, "2026-06-15", "Bulk discount for A3"),
    (9, "2026-08-24", "Rush jobs before the semester"),
    (10, "2026-09-10", "New ink prices"),
    (11, "2026-10-06", "Welcome-week coupons"),
    (12, "2026-11-12", "Minimum charge for black and white"),
]
OLD_INK = {1: ("0.03", "0.15"), 2: ("0.03", "0.16"), 4: ("0.04", "0.16"), 6: ("0.04", "0.17"), 7: ("0.04", "0.18"), 9: ("0.04", "0.19")}


def text(path):
    return (SOURCE / path).read_text(encoding="utf-8")


def quote_at(step):
    keep = []
    for line in text("src/quote.py").splitlines():
        found = MARK.search(line)
        if not found or int(found.group(1)) <= step:
            keep.append(MARK.sub("", line))
    return "\n".join(keep) + "\n"


def git(folder, *args, date=None):
    who = {"GIT_AUTHOR_NAME": "Print Shop Team", "GIT_AUTHOR_EMAIL": "team@example.com",
           "GIT_COMMITTER_NAME": "Print Shop Team", "GIT_COMMITTER_EMAIL": "team@example.com"}
    if date:
        who |= {"GIT_AUTHOR_DATE": f"{date}T10:00:00+0700", "GIT_COMMITTER_DATE": f"{date}T10:00:00+0700"}
    subprocess.run(["git", "-c", "core.hooksPath=/dev/null", "-c", "commit.gpgsign=false", *args], cwd=folder, check=True,
                   env=os.environ | who, capture_output=True)


def write(folder, path, content):
    target = folder / path
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(content, encoding="utf-8")


def build(folder):
    git(folder, "init", "-q", "-b", "main")
    ink = OLD_INK[1]
    for step, date, message in HISTORY:
        ink = OLD_INK.get(step, ink) if step < 10 else ("0.045", "0.20")
        prices = text("src/prices.py").replace("INK_BLACK = 0.045", f"INK_BLACK = {ink[0]}").replace("INK_COLOUR = 0.20", f"INK_COLOUR = {ink[1]}")
        write(folder, "src/prices.py", prices)
        write(folder, "src/quote.py", quote_at(step))
        if step == 1:
            write(folder, "src/__init__.py", "")
            for name in (".gitignore",):
                write(folder, name, text(name))
        if step == 3:
            write(folder, "src/price_list.py", text("src/price_list.py"))
        if step == 5:
            write(folder, "src/receipt.py", text("src/receipt.py"))
        compile(quote_at(step), f"quote.py at commit {step}", "exec")
        git(folder, "add", "-A")
        git(folder, "commit", "-q", "-m", message, date=date)
    for path in ("tests/test_quote.py", "tests/test_shop.py", "tools/hotspots.py", "pyproject.toml", "uv.lock", "README.md",
                 "deliverables/hotspot.md", "deliverables/refactor_spec.md", "deliverables/verification_log.md"):
        write(folder, path, text(path))
    write(folder, "TUTORIAL.md", (ROOT / "tutorial/TUTORIAL.md").read_text(encoding="utf-8"))
    git(folder, "add", "-A")
    git(folder, "commit", "-q", "-m", "Add tests and Tutorial 10 files", date="2026-12-01")
    git(folder, "tag", "start")


def main():
    with tempfile.TemporaryDirectory() as temporary:
        project = Path(temporary) / "tutorial10-starter"
        project.mkdir()
        build(project)
        shutil.rmtree(project / ".git" / "hooks", ignore_errors=True)
        plain = ROOT / "tutorial" / "starter"
        plain.mkdir(parents=True, exist_ok=True)
        shutil.copytree(project, plain, dirs_exist_ok=True, ignore=shutil.ignore_patterns(".git", "TUTORIAL.md"))
        target = ROOT / "tutorial" / "starter.zip"
        with zipfile.ZipFile(target, "w", zipfile.ZIP_DEFLATED) as archive:
            for path in sorted(project.rglob("*")):
                if path.is_file():
                    archive.write(path, path.relative_to(project.parent))
    print(f"Built {target.relative_to(ROOT)} ({target.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main()
