# Tutorial 10: Pay down debt on a real hotspot

**Chapter:** 10, Software Maintenance and Technical Debt · **Led by:** Group 10 · **Duration:** 110 min · **Format:** in teams
**Tools:** Python, Git, uv, your AI coding agent

You will find the code that costs your project most, lock down what it does today, and let an agent clean it up in small steps.

## What you will learn

1. Find a hotspot from Git history and complexity.
2. Write characterisation tests, and check that they really protect the code.
3. Direct an agent through a refactor that keeps behaviour.

## Choose your code

- **Your own project (recommended):** a Python repo with at least 20 commits and one function with complexity 10 or more.
- **The starter:** use it if your project is too new or not in Python. Everything is in this folder.

Not sure? Run the hotspot tool on your project first. If nothing scores above 10 in complexity, use the starter.

## Before you start

- [ ] The three setup commands in `README.md` work
- [ ] Your agent is signed in and may run `uv run` and `git`
- [ ] Working on your own project? Make a new branch

## Plan

| Part | Time (min) | What you do | You produce |
|---|---|---|---|
| Intro | 5 | Choose your code | |
| 1. Find | 25 | Rank files, choose one, describe the debt | `deliverables/hotspot.md` |
| 2. Pin | 25 | Write tests for what the code does today | New test file, commit |
| 3. Repay | 40 | Write the spec, direct the agent, check its work | `deliverables/refactor_spec.md`, commits |
| Wrap-up | 15 | Test your safety net, share one finding | `deliverables/verification_log.md` |
| **Total** | **110** | | |

## Part 1: Find the hotspot (25 min)

1. Rank the files. The score is the number of commits times the highest function complexity.

   ```bash
   uv run python tools/hotspots.py                  # the starter
   uv run python tools/hotspots.py ../my-project    # your project
   ```

2. Look at the top five. The tool does not know your project, so **you** choose. Which file will you have to change again soon?
3. Choose one function. Also choose one file that you will leave alone, and say why.
4. Fill in `deliverables/hotspot.md`.

**Use your agent to:** explain the function to you, line by line. Do not let it edit anything yet.

**Check it yourself:** pick two things the agent said and run the code to see if they are true.

## Part 2: Pin what it does today (25 min)

A characterisation test records what the code does now, even if that looks wrong. If you find a bug, write it down. Do not fix it today.

1. Ask your agent for the tests. For example:

   > Write characterisation tests for `quote` in `src/quote.py`, in a new file `tests/test_quote_characterisation.py`. Record what the code does today, even if it looks wrong. Test both sides of every limit, missing and zero values, and every error. Get expected values by running the code with `uv run python`. Do not change anything in `src/`.

2. Run them. They must all pass on the old code: `uv run pytest -q`
3. **Break the code on purpose.** Change one line, for example `>` to `>=`, and run the tests. Undo the change. Do this for three different lines.
   - A test fails: good, that rule is protected.
   - All tests pass: nobody is guarding that rule. Add a test.
4. Commit the tests before you go on.

**Stop here if a test is red.** Do not refactor without green tests.

## Part 3: Repay the debt (40 min)

1. **Specify (10 min).** Fill in `deliverables/refactor_spec.md`. "Make it cleaner" is not a goal. A number is.
2. **Generate (15 min).** Give the spec to your agent. Ask for one technique per commit. Useful techniques:
   - return early for bad input
   - replace a chain of `if` with a table
   - move one job into its own small function
3. **Verify (10 min).** Do this yourself. "All tests pass" from the agent is not evidence.

   ```bash
   uv run pytest -q
   uv run radon cc src/quote.py -s
   git log --oneline
   git diff HEAD~1          # the last step
   git diff start -- src    # everything since the start (starter only)
   ```

   Read the diff and the agent's **whole** answer. A change in behaviour may be mentioned only in the last lines.
4. **Refine (5 min).** Was something wrong or missing? Add a rule to the spec, undo the step and run it again. If nothing was wrong, add the rule you were most worried about.

## Wrap-up (15 min)

1. **Test your safety net (5 min).** If you used the starter, we will post a file called `reveal.py` in the chat. Put it in this folder and run it:

   ```bash
   uv run python reveal.py
   ```

   It puts eight wrong clean-ups into the old code and counts how many your tests catch. Then it compares your new code with the old code. Your own project? Break three more lines by hand.
2. **Finish the log (5 min).** Fill in `deliverables/verification_log.md`.
3. **Share (5 min).** Two or three teams tell us one thing: a rule that nobody had tested, or a mistake by the agent.

## If the class has less time

In class, do Part 1 in 10 minutes, Part 2 in 20 and Part 3 in 15. Finish Part 3 and the log afterwards.

## What to submit

One submission per team, on Canvas. The deadline is on the Canvas page. Submit a zip without `.venv`, or a link to your repo.

1. `deliverables/hotspot.md`
2. Your characterisation tests, committed **before** the refactor
3. `deliverables/refactor_spec.md`, with at least one change you made to it
4. The refactored code, in small commits (keep the `.git` folder in the zip)
5. `deliverables/verification_log.md`

## Marking guide

| Criterion | What a good submission shows |
|---|---|
| Choice of hotspot | Uses changes and complexity, and explains the choice in the team's own words |
| Safety net | Tests were committed first, and the team broke lines to check them |
| Refactor | Lower complexity, small commits, tests unchanged and green |
| Specification | A measurable goal, clear limits, and at least one improvement |
| Verification log | At least one problem found and fixed, with evidence. If none was found, it says exactly what was checked |

## Stuck?

| Problem | Try this |
|---|---|
| `hotspots.py` shows nothing | Check that the folder is a Git repo with `.py` files. The starter must come from the zip, not from GitHub |
| The agent says it is not allowed to run Python | Allow `uv run` in your agent's settings, or approve the prompt. Ask it to use `uv run python`, not `.venv/bin/python` |
| The agent changed the tests | Run `git checkout -- tests/` and add "do not touch tests/" to the spec |
| The agent rewrote everything at once | Undo it with `git reset --hard` to your last good commit, then ask for one step only |
| Complexity did not go down | Look at which function is highest now. Moving code only helps if each part is simpler |

## Sources

The topic follows Tutorial 10 of *Agentic Software Engineering* (Tantithamthavorn, 2026, [book.agentic-swe.dev](https://book.agentic-swe.dev)). The code, steps and text are ours.
