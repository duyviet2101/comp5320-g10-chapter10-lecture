# Slide outline

Generated from the slide file. The words to say, time, speaker and source IDs are in the speaker notes. Total: 75 minutes, including the 18-minute demo.

| # | Headline | Visual | Speaker | Min | Ends at | Sources |
|---|---|---|---|---|---|---|
| 1 | Cover | Course template | Speaker 1 | 0 | 0 | - |
| 2 | Would you approve this deployment? | Three facts and a hands-up vote | Speaker 1 | 2 | 2 | [K1] para. 13, 15 |
| 3 | Unused code cost Knight Capital $460 million | Timeline 2003 to 2012 | Speaker 1 | 2 | 4 | [K1] para. 10, 13-17, 27 |
| 4 | A blameless postmortem asks what let it happen | Two-column: blame question vs system question | Speaker 1 | 3 | 7 | [K1] para. 14, 15, 19, 26, 27; [P8] |
| 5 | Today: pin the behaviour, then pay the debt | Roadmap with minutes | Speaker 1 | 1 | 8 | [B1] |
| 6 | Untouched software still gets worse | Native doughnut and two laws | Speaker 1 | 2 | 10 | [S1] Table I and p. 1060 |
| 7 | Four kinds of maintenance, one gets skipped | Table with one highlighted row | Speaker 1 | 2.5 | 12.5 | [B1] 10.2; [S2] |
| 8 | Agents speed up writing, not understanding | Big number plus contrast | Speaker 1 | 1.5 | 14 | [X1] abstract; [B1] 10.1 |
| 9 | We learn faster than our code does. That gap is debt | Gap diagram | Speaker 2 | 2 | 16 | [D1] c2.com OOPSLA 1992 report |
| 10 | Where does AI-written code land? You decide | 2x2 quadrant | Speaker 2 | 2.5 | 18.5 | [D2]; [B1] 10.3 |
| 11 | One debt can stop you from repaying another | Types table and blocking arrows | Speaker 2 | 2 | 20.5 | [B1] 10.4 |
| 12 | AI debt is hard to see because it looks finished | Compare two snippets | Speaker 2 | 2.5 | 23 | [B1] 10.4 |
| 13 | Each kind of debt needs its own detector | Lookup table | Speaker 2 | 2 | 25 | [B1] 10.5; [T1]; [X2] |
| 14 | People admit debt, then repay it unevenly | Native bar chart | Speaker 2 | 1.5 | 26.5 | [D3] RQ3, Tables VII-IX |
| 15 | Untouched complex code charges no interest | Native scatter: changes vs complexity | Speaker 2 | 2 | 28.5 | [D6] slide 20; [D5] |
| 16 | Coverage shows what ran, not what was checked | Tiny code example | Speaker 2 | 1 | 29.5 | [B1] 10.5; [T2] |
| 17 | Tell the product manager what debt delays | Before/after phrasing | Speaker 2 | 1.5 | 31 | [B1] 10.6; [S3] |
| 18 | Let the shape of the debt pick the strategy | Decision path | Speaker 3 | 3 | 34 | [B1] 10.7 |
| 19 | Three ways to change it while it is running | Three mini diagrams | Speaker 3 | 2 | 36 | [P1]; [P2]; [P3] |
| 20 | A rewrite throws away rules nobody wrote down | Contrast columns | Speaker 3 | 2 | 38 | [P5]; [B1] 10.7 |
| 21 | Demo: ask an agent to clean up refunds.py | Four-step loop with the module's numbers | Speaker 4 | 1 | 39 | Our repo: demo/README.md |
| 22 | All five tests pass, and the report loses money | Request, claim, actual result | Speaker 4 | 9 | 48 | demo/evidence/without_net/haiku-5.* |
| 23 | We fixed the request, not just the code | Vague vs clear request | Speaker 4 | 4 | 52 | demo/prompts/03_refactor_with_spec.txt |
| 24 | With pinned behaviour, complexity fell from 22 to 5 | Native chart of trials + before/after | Speaker 4 | 4 | 56 | demo/evidence/summary.md |
| 25 | Debug like a scientist, not like a gambler | Four steps + bisect | Speaker 3 | 2 | 58 | [P10]; [B1] 10.9 |
| 26 | Code without tests is legacy, even if it is new | Before/after seam code | Speaker 3 | 2 | 60 | [P4]; [P6] via [B1] 10.10 |
| 27 | Tests keep what it does. Only you can keep why | Comment pair, three documents, maturity ladder | Speaker 3 | 2 | 62 | [P7]; [B1] 10.11-10.12 |
| 28 | One in five wrong refactorings passed the old tests | Native bar chart + 1-in-5 | Speaker 5 | 3 | 65 | [R1] Tables 2 and 3, section 3.2, section 4 |
| 29 | AI also repays debt, but mostly the easy kind | Two bars + survival number | Speaker 5 | 3 | 68 | [R2] v3 abstract, RQ3, Table 6, section 8 |
| 30 | Your turn: what would you do on Monday? | Two cases side by side | All | 5 | 73 | [B1] review questions 1 and 2 |
| 31 | Three things to remember | Three numbered takeaways | All | 2 | 75 | [B1] 10.13 |
| 32 | References | Reference list | None | 0 | 75 | All |

## Learning objectives

| LO | Slides |
|---|---|
| LO1 Maintenance types | 6, 7, 8 |
| LO2 Technical debt | 9, 10, 11, 12 |
| LO3 Detect debt | 13, 14, 15, 16 |
| LO4 Repayment | 17, 18, 19, 20, 30 |
| LO5 Agent-assisted refactoring | 21, 22, 23, 24, 28, 29, 30 |
| LO6 Debugging and postmortems | 4, 25, 26, 27 |

## If we run late

Cut in this order: slide 16 (1 min), slide 19 (say one line, save 1 min), slide 29 (save 2 min). Do not cut the demo or slide 30.
