# Print shop: Tutorial 10 starter

A small app for an invented campus print shop. It works, and nobody wants to touch it.

## Setup (before class)

You need Git, an AI coding agent and [uv](https://docs.astral.sh/uv/), which installs Python for you. Unzip, open a terminal in this folder, and run:

```bash
uv sync
uv run pytest -q                     # 8 passed
uv run python tools/hotspots.py      # a table with 5 files
```

Do not run `git init`. The folder already has a Git history, and you need it in Part 1.

## Files

| Path | What it is |
|---|---|
| `TUTORIAL.md` | The steps |
| `src/` | The app |
| `tests/` | The tests it came with |
| `tools/hotspots.py` | Ranks files by changes and complexity. Works on any Python repo |
| `deliverables/` | Templates to fill in |

We made the Git history for this class. It is not real project data.
