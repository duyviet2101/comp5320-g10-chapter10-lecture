# Verification log (sample, from real runs on 22 December 2026)

## Entry 1: tests, first try

| Field | Record |
|---|---|
| Agent and model | Claude Code, claude-haiku-5-5 |
| What we specified | The Part 2 prompt, without "with `uv run python`" |
| What the agent produced | No test file. It said it was not allowed to run Python |
| How we checked it | `uv run pytest -q` still showed only the 8 old tests; `reveal.py`: 0 of 8 caught |
| What was wrong | It called `.venv/bin/python`, which our settings block. We allow only `uv run` |
| How we improved the specification | Added "Get expected values by running the code with `uv run python`" |

## Entry 2: tests, second try

| Field | Record |
|---|---|
| Agent and model | Claude Code, claude-haiku-5-5 |
| What the agent produced | 74 tests |
| How we checked it | 82 tests pass on the old code; `reveal.py`: 8 of 8 caught |
| What was wrong | Nothing found |

## Entry 3: refactor

| Field | Record |
|---|---|
| Agent and model | Claude Code, claude-sonnet-5-6. It also wrote the 107 tests in this folder |
| What we specified | `refactor_spec.md` |
| What the agent produced | Five commits, one technique each |
| How we checked it | 115 tests pass; `reveal.py`: 8 of 8 caught, 0 of 69,120 inputs differ; radon |
| What was wrong | No change in behaviour found. It made a new branch, which we had not asked for |

## Before and after

| | Before | After |
|---|---|---|
| Highest complexity | 23 | 6 |
| Number of tests | 8 | 115 |
| All tests pass | yes | yes |
