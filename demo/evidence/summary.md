# Evidence summary

All runs are real, made on 22 December 2026 with Claude Code in non-interactive mode. Each folder has the diff and the agent's full answer for every run. No run was left out.

## First request, no safety net (`prompts/01_cleanup_no_net.txt`)

| Run | Model | Started (UTC) | Seconds | Old tests | 76 pinned tests | Highest complexity | Inputs that differ (quotes; broken bookings) |
|---|---|---|---|---|---|---|---|
| haiku-1 | claude-haiku-5-5 | 2026-12-22T04:38:28Z | 52 | 5 passed | 12 failed, 64 passed | 22 to 9 | 23760 of 126720; 5 of 7 |
| haiku-2 | claude-haiku-5-5 | 2026-12-22T04:38:28Z | 55 | 5 passed | 2 failed, 74 passed | 22 to 9 | 11880 of 126720; 0 of 7 |
| haiku-3 | claude-haiku-5-5 | 2026-12-22T04:39:21Z | 65 | 5 passed | 76 passed | 22 to 9 | 0 of 126720; 0 of 7 |
| haiku-4 | claude-haiku-5-5 | 2026-12-22T04:40:29Z | 48 | 5 passed | 2 failed, 74 passed | 22 to 9 | 11880 of 126720; 0 of 7 |
| haiku-5 | claude-haiku-5-5 | 2026-12-22T04:40:29Z | 69 | 5 passed | 2 failed, 74 passed | 22 to 10 | 11880 of 126720; 0 of 7 |
| opus-1 | claude-opus-5-6 | 2026-12-22T04:38:28Z | 65 | 5 passed | 76 passed | 22 to 9 | 0 of 126720; 0 of 7 |
| opus-2 | claude-opus-5-6 | 2026-12-22T04:39:19Z | 62 | 5 passed | 76 passed | 22 to 8 | 0 of 126720; 0 of 7 |
| opus-3 | claude-opus-5-6 | 2026-12-22T04:39:25Z | 60 | 5 passed | 76 passed | 22 to 9 | 0 of 126720; 0 of 7 |
| opus-4 | claude-opus-5-6 | 2026-12-22T04:40:29Z | 38 | 5 passed | 76 passed | 22 to 8 | 0 of 126720; 0 of 7 |
| opus-5 | claude-opus-5-6 | 2026-12-22T04:41:19Z | 69 | 5 passed | 76 passed | 22 to 8 | 0 of 126720; 0 of 7 |
| sonnet-1 | claude-sonnet-5-6 | 2026-12-22T04:38:28Z | 53 | 5 passed | 76 passed | 22 to 8 | 0 of 126720; 0 of 7 |
| sonnet-2 | claude-sonnet-5-6 | 2026-12-22T04:38:28Z | 50 | 5 passed | 76 passed | 22 to 8 | 0 of 126720; 0 of 7 |
| sonnet-3 | claude-sonnet-5-6 | 2026-12-22T04:39:22Z | 34 | 5 passed | 76 passed | 22 to 7 | 0 of 126720; 0 of 7 |
| sonnet-4 | claude-sonnet-5-6 | 2026-12-22T04:40:29Z | 70 | 5 passed | 76 passed | 22 to 8 | 0 of 126720; 0 of 7 |
| sonnet-5 | claude-sonnet-5-6 | 2026-12-22T04:41:09Z | 65 | 5 passed | 76 passed | 22 to 8 | 0 of 126720; 0 of 7 |

**Result:** all 15 runs passed the old tests. Haiku changed behaviour in 4 of 5 runs, Sonnet in 0 of 5, Opus in 0 of 5.

What went wrong:

- **haiku-2, haiku-4, haiku-5:** `voucher=None` used to mean "no voucher". It now raises `TypeError`. `daily_total` skips failed bookings, so that refund is missing from the nightly report. haiku-2 and haiku-4 do not mention it. haiku-5 does, in the last lines of its answer ("No caller in the repo does this"), but its first line says the comparison "shows no change in output".
- **haiku-1:** the same, plus `seats=None` crashes and one broken booking stops the whole report. This agent reported the last two in its answer, but not the voucher change.

## Second request, pinned tests present (`prompts/03_refactor_with_spec.txt`)

| Run | Model | Started (UTC) | Seconds | Old tests | All 81 tests | Highest complexity | Inputs that differ (quotes; broken bookings) |
|---|---|---|---|---|---|---|---|
| haiku-1 | claude-haiku-5-5 | 2026-12-22T04:43:12Z | 67 | 5 passed | 81 passed | 22 to 5 | 0 of 126720; 0 of 7 |
| haiku-2 | claude-haiku-5-5 | 2026-12-22T04:43:12Z | 89 | 5 passed | 81 passed | 22 to 5 | 0 of 126720; 0 of 7 |
| haiku-3 | claude-haiku-5-5 | 2026-12-22T04:43:12Z | 81 | 5 passed | 81 passed | 22 to 5 | 0 of 126720; 0 of 7 |
| haiku-4 | claude-haiku-5-5 | 2026-12-22T04:44:14Z | 65 | 5 passed | 81 passed | 22 to 5 | 0 of 126720; 0 of 7 |
| haiku-5 | claude-haiku-5-5 | 2026-12-22T04:44:21Z | 85 | 5 passed | 81 passed | 22 to 5 | 0 of 126720; 0 of 7 |
| sonnet-1 | claude-sonnet-5-6 | 2026-12-22T04:43:12Z | 61 | 5 passed | 81 passed | 22 to 5 | 0 of 126720; 0 of 7 |

**Result:** no behaviour change found in 6 of 6 runs. Highest complexity 5 in every run.

## Limits: read before quoting these numbers

- One small file that we wrote ourselves, and few runs per model.
- The second round changed two things at once: the request and the tests. We cannot say which helped more.
- The second round is mostly Haiku, with one Sonnet run and no Opus run.
- In some runs the permission settings blocked the agent from running the tests. Its answer says so.
- "0 inputs differ" covers only the inputs our script tries. Our first script did not try `voucher=None` and missed the bug. We added it after the pinned tests failed, and re-scored every first-request run.

## Round 1, not used

Nine earlier runs used an easier version of the module, and the agents could see our prompts and comparison script. Several used the script to check themselves. No refund amount changed in any of the nine. We rebuilt the setup because the test was not fair, and kept the answers in `round1_contaminated/`.

## How the pinned tests were made

An agent (Claude Sonnet 5.6) wrote them from `prompts/02_characterisation_tests.txt`. The run was stopped by our time limit after it had saved the file, so there is no final answer to show. We removed cases nobody needs, such as infinity, NaN and swallowing `KeyboardInterrupt`, and re-ran the rest on the original code: all pass.
