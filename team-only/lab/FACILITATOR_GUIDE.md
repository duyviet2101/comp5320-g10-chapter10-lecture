# Leading Tutorial 10

**Lead:** Speaker 5 · **Chat:** Speaker 1 · **Helpers at tables and in breakout rooms:** Speakers 2, 3, 4

## Before class

- [ ] Every member has done the whole tutorial once, on their own computer
- [ ] `starter.zip`, `TUTORIAL.md` and the slides are on Canvas the day before
- [ ] The assignment is on Canvas ([text to send the instructor](canvas_assignment.md))
- [ ] `reveal.py` is ready to post, and nobody has shared it yet
- [ ] One person has tried the starter on Windows

## Minute by minute

| Minute | What we do | Watch for |
|---|---|---|
| 0-5 | Slides 2 and 3. Everyone types "own" or "starter" | Teams still installing uv: a helper joins them |
| 5-30 | Slide 4. Ask one team to explain its choice at minute 25 | Teams that just take the top line. Ask "will you change this file again soon?" |
| 30-55 | Slide 5. At minute 45, ask who has broken a line | Teams that skip breaking lines. This is the main point of Part 2 |
| 55-95 | Slide 6. Reminders at minutes 65 and 75 | Agents that change tests or do everything in one commit |
| 95-105 | Slide 7. **Post `reveal.py` now**, collect scores, two or three teams share | Teams on their own project break three more lines |
| 105-110 | Slide 8 | Remind them: keep `.git`, leave out `.venv` |

If class time is short, use the 45-minute version in `TUTORIAL.md`, and post `reveal.py` in the last 5 minutes.

## Odd rules in `quote.py`

| Rule | Wrong clean-up |
|---|---|
| A4 discount starts at 51 copies, A3 at 50 | Use one limit |
| Students: discount first, then staples. Staff: staples first, then discount | Merge the two branches |
| `rush_hours=0` means due now (+50%), `None` means no rush | `if rush_hours:` |
| Exactly 2 hours costs +20%, less than 2 costs +50% | `<=` |
| The price of one copy is rounded before multiplying | Round once at the end |
| The 0.50 minimum is for black and white only | Apply it to all |
| Unknown paper raises `KeyError`, and `receipt.py` catches exactly that | Change it to `ValueError` |

`reveal.py` tests these with eight wrong versions. The starter's own tests catch none. In our trials, tests written by agents with the prompt in `TUTORIAL.md` caught all eight, twice.

## Questions teams may ask

- **"We found a bug. Can we fix it?"** Write it down. Fix it later, in a separate change. Otherwise nobody can tell a refactor from a change in rules.
- **"Our agent made no mistakes."** Fine. The log must say exactly what they checked.
- **"Our score is already 8 of 8. What now?"** Try to find a wrong clean-up that `reveal.py` does not have and their tests miss.
- **"Our project is in another language."** Use the starter, or `lizard` for complexity and `git log` for changes.

## Files

- `sample/`: sample answers from real agent runs. Release them only if the instructor agrees
- `source/` and `build_starter.py`: the source of the starter. Rebuild with `make starter`
