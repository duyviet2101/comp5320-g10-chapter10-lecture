# Refactor specification

- **Function to refactor:** `quote` in `src/quote.py`
- **Goal (a number we can measure):** no function in `src/quote.py` has complexity above 6 (`uv run radon cc src/quote.py -s`)
- **What must stay the same:** results, error types, rounding, the parameter names, order and defaults
- **What the agent must not touch:** `tests/`, `src/prices.py`, every other file
- **Size of each step:** one technique per commit, with a one-line message
- **What to run after each step:** `uv run pytest -q`
- **What to do if a test fails:** undo the step and explain. Never change a test
- **What to do if two rules look alike but differ:** keep both and list them in your answer

## Changes to this spec

The agent worked on fractions of a copy, such as `copies=2.5`, because the code accepts them. We had not thought about that. New rule: list every input the code accepts today that we did not expect.
