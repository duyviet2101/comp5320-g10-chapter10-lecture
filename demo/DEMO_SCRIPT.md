# Demo script

**Duration:** 18 min · **Presenter:** Speaker 4 (TODO: name) · **Agent and model:** Claude Code, Haiku 5.5
**Backup recording:** TODO: record and add the link

## What the demo shows

A clean-up can look better, pass the old tests, and still change what the program does. Pinned behaviour and a clearer request catch and prevent it.

We use the smaller model on purpose: it changed behaviour in 4 of 5 recorded runs. The larger models did not in 10 runs. Say this to the class.

## Setup (before class)

- [ ] Fresh clone; `uv sync` and `uv run pytest -q` show 5 passed
- [ ] `tools/new_workspace.sh start ../../live-1` and `tools/new_workspace.sh pinned ../../live-2`
- [ ] `tools/new_workspace.sh mistake ../../replay-1` and `tools/new_workspace.sh fallback ../../replay-2`
- [ ] Agent signed in; `claude --model haiku` opens in `../../live-1`
- [ ] Agent is allowed to run `uv run` and `git`, so no permission prompt stops it
- [ ] Terminal font at 18 pt or more; notifications off
- [ ] `team-only/demo_answer_key.md` closed
- [ ] One person watches the Teams chat

## Steps

| # | Stage | What we do | What the class sees | Min |
|---|---|---|---|---|
| 1 | Measure | In `demo/`: `uv run radon cc src -s`, then the change count below. Show slide 21 | Complexity 22; `refunds.py` changed most | 2 |
| 2 | Generate | In `../../live-1`: `claude --model haiku`, paste `prompts/01_cleanup_no_net.txt`. While it works, read the old code aloud and ask for predictions | Tidy code, 5 old tests pass | 4 |
| 3 | Verify | In `demo/`: `tools/check.sh ../../live-1`. Show slide 22 | Pinned tests fail; the report says 1.25 instead of 2.50 | 4 |
| 4 | Refine | Show slide 23. Compare the two requests. In `../../live-2`: `claude --model haiku`, paste `prompts/03_refactor_with_spec.txt` | What was missing from our request | 3 |
| 5 | Generate, verify | Watch the small commits: `git log --oneline`. Then `tools/check.sh ../../live-2` | All green, highest complexity about 5 | 4 |
| 6 | Close | Slide 24 | Before and after, and the limits | 1 |

Change count:

```bash
git log start --name-only --pretty=format: -- :/src | grep . | sort | uniq -c | sort -rn
```

A recorded run took 48 to 89 seconds. Give a live run 3 minutes at most, then switch to the replay.

## The agent mistake

- **What it gets wrong:** `if voucher: back = back - voucher` becomes `back -= voucher`. With `voucher=None` this crashes. The nightly report skips crashed bookings, so money disappears from the total without an error.
- **How we catch it:** two of the 76 pinned tests fail. The old tests do not. They are `changes14` and `changes15`: voucher `None` and voucher `""`.
- **What the agent told us:** in the recorded run, its first line says the comparison "shows no change in output". Its last lines say `voucher=None` now raises an error and that no caller does this. Read the whole answer, not just the top. In the three other runs that broke it, the agent did not mention it at all.
- **How we fix the specification:** we say what must stay the same, give a complexity goal, ask for one step per commit, and ask the agent to keep and report rules that look alike but differ.

## If something fails live

| Problem | What to do |
|---|---|
| The agent makes no mistake | Say so. That is a real result too. Then run `tools/check.sh ../../replay-1` and say it is a recorded run from 22 December 2026 |
| The agent is slow or offline at stage 2 | Use `../../replay-1` |
| The agent is slow or offline at stage 5 | Use `../../replay-2` |
| The terminal fails | Slides 22 and 24 show the same results; then the backup video |
| A different test fails | Read its name aloud and find the rule in `team-only/demo_answer_key.md` |
