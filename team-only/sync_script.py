"""Copy the words in the script files into the PowerPoint speaker notes, and check the timing.

Edit SCRIPT_LECTURE.md or SCRIPT_TUTORIAL.md, close PowerPoint, then run from the repo root:

    uv run --no-project --with python-pptx python team-only/sync_script.py

Add --check to see the timing without changing the slides.
"""
import re
import sys
from pathlib import Path

from pptx import Presentation

ROOT = Path(__file__).resolve().parent.parent
PAIRS = [
    ("SCRIPT_LECTURE.md", "slides/COMP5320_G10_Chapter10.pptx"),
    ("SCRIPT_TUTORIAL.md", "tutorial/COMP5320_G10_Tutorial10.pptx"),
]
WORDS_PER_MINUTE = 120


def read_script(path):
    """Return {slide number: words to say}, without the time line and Markdown stars."""
    text = path.read_text(encoding="utf-8")
    blocks = re.findall(r"^### Slide (\d+):[^\n]*\n(.*?)(?=^##|\Z)", text, re.S | re.M)
    script = {}
    for number, body in blocks:
        body = re.sub(r"\A\*(Minute|Before)[^\n]*\*\n", "", body.strip())
        script[int(number)] = re.sub(r"\*(\[[^\]]*\])\*", r"\1", body).strip()
    return script


def seconds_needed(words):
    """Speaking time, plus every '[Wait N seconds]' or '[Take N seconds]'."""
    waiting = 0
    for action in re.findall(r"\[[^\]]*\]", words):
        waiting += sum(int(n) for n in re.findall(r"(?:wait|take) (\d+) seconds", action, re.I))
    spoken = re.sub(r"\[[^\]]*\]", "", words)
    return len(spoken.split()) * 60 / WORDS_PER_MINUTE + waiting


def main():
    check_only = "--check" in sys.argv
    for script_name, deck_name in PAIRS:
        script = read_script(ROOT / "team-only" / script_name)
        deck = Presentation(ROOT / deck_name)
        print(f"\n{script_name}\nslide  planned  script")
        total_planned = total_needed = 0
        for number, slide in enumerate(deck.slides, 1):
            if number not in script:
                continue
            notes = slide.notes_slide.notes_text_frame
            header = notes.text.partition("\n\n")[0]
            minutes = re.search(r"Time: ([\d.]+) min", header)
            planned = float(minutes.group(1)) * 60 if minutes else 0
            needed = seconds_needed(script[number])
            if planned:
                total_planned += planned
                total_needed += needed
            print(f"{number:>5}  {planned / 60:>6.1f}m  {needed / 60:>5.1f}m")
            notes.text = header + "\n\n" + script[number]
        print(f"total  {total_planned / 60:>6.1f}m  {total_needed / 60:>5.1f}m")
        if not check_only:
            deck.save(ROOT / deck_name)
            print(f"Speaker notes updated in {deck_name}")


if __name__ == "__main__":
    main()
