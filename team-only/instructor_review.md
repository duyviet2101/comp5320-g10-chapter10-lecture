# Sceptical review of the slides and demo

Done on 2026-12-22, reading as an instructor would. A person still needs to repeat it.

## Fixed

| Where | Problem | Fix |
|---|---|---|
| Slide 22, demo script, evidence | We wrote that the agent never mentioned the `voucher=None` change. The recorded haiku-5 answer does mention it, in its last lines | Corrected everywhere. The slide now contrasts its first and last lines |
| Demo workspace | The copy given to the agent still had tags for the answer versions | The copy has no tags, other branches or remote |
| Slide 2 | "The new code passed its tests" is not in the SEC order | Removed |
| Slides 6, 9, 10, 12, 26 | Some phrases of six words matched the chapter | Reworded |
| Speakers | Speaker 4 had 24 minutes | Research moved to Speaker 5, who also leads the tutorial |

## Hard questions to prepare for

1. **"You chose the weakest model so that the demo fails."** Yes, and we say so. The two larger models kept behaviour in all 10 runs. The point is that five green tests could not tell us which runs were safe.
2. **"Was it the tests or the better request that helped?"** We cannot say. We changed both at once. A fair test needs all four combinations.
3. **"Who passes `voucher=None`?"** No caller in this small repo does. In a real system the caller may be in another repo. This is the agent's own argument, and it is a fair one.
4. **"You planted those rules."** Yes, on purpose, for teaching. The commit history is made up too. The agent's changes are real.
5. **"Are characterisation tests keeping bugs?"** Yes. They keep behaviour, good or bad. Fix a bug later, in its own change, with a decision by someone.
6. **"Do the papers prove AI makes more debt than people?"** No. [R2] has no human comparison.
7. **"Why $460 million and not $440 million?"** The SEC order says more than 460. The textbook cites that order but says 440.
8. **"The textbook says most TODOs are never repaid."** In the cited paper that holds for one project out of three.

## Weak points still there

- The lecture is exactly 75 minutes, with no spare time. `slides/outline.md` says what to cut first.
- A live run may make no mistake. The script has a recorded replay.
- The second round has six runs, five of them with one model.
- Slides 13 and 32 are dense. Do not read them aloud.
