# Demo: pin the behaviour before an agent cleans up

Group 10, COMP5320 Advanced Software Engineering, Chapter 10.

A small refund calculator for an invented campus shuttle app. An agent cleans it up twice: first with a vague request and few tests, then with a clear request and pinned behaviour.

## Run it

Run every command from this `demo/` folder. Work copies are created outside the repo.

You need Git, [uv](https://docs.astral.sh/uv/) and Python 3.11 or newer. An agent is needed only for the live part.

```bash
uv sync
uv run pytest -q                                # 5 passed
tools/new_workspace.sh start ../../live-1          # clean copy for the agent
tools/check.sh ../../live-1                        # check it after the agent has finished
```

No agent at hand? Replay the recorded runs:

```bash
tools/new_workspace.sh mistake  ../../replay-1 && tools/check.sh ../../replay-1   # 2 pinned tests fail, report says 1.25
tools/new_workspace.sh fallback ../../replay-2 && tools/check.sh ../../replay-2   # all pass, report says 2.50
```

## What is here

| Path | What it is |
|---|---|
| `src/refunds.py` | The old code the agent cleans up |
| `src/desk.py` | Code that depends on it |
| `tests/test_refunds.py` | The five old tests |
| `prompts/` | The exact requests |
| `tools/pinned_tests.py` | 76 characterisation tests |
| `tools/diff_fuzz.py` | Runs old and new code on the same inputs |
| `evidence/summary.md` | Results of every recorded run, with limits |
| `DEMO_SCRIPT.md` | What we do in class, minute by minute |
| `ANSWER_KEY.md` | The odd rules we planted. Do not show the agent |

| Tag | Version |
|---|---|
| `start` | Old code, five tests |
| `pinned` | Old code plus the 76 tests |
| `mistake` | A recorded clean-up that changed behaviour |
| `fallback` | A recorded refactor that kept behaviour |

The commit history up to `start` was made for teaching, so the change counts are not real project data.
