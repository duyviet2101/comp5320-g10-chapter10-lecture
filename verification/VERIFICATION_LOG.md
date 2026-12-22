# Verification log

## 2026-12-22, step 1: content map

- **Spec:** step 1 prompt in the lecture guide.
- **Output:** `presentation/content_map.md`
- **Checked by script:** 13 of 13 sections present; every key idea is 25 words or fewer (longest is 23); LO1-LO6 all covered; no run of five or more words shared with the chapter in the key ideas or examples.
- **Not checked:** the sources the book cites have not been opened. Twelve open questions (V1-V12) go to step 2. The script finds copied wording, not close paraphrase.
- **Wrong and fixed:** nothing found by the script. Human review is still pending.
- **Reviewer and date:** TODO

## 2026-12-22, step 2: fact check

- **Output:** `verification/fact_check.md`, `presentation/research_link.md`
- **Checked:** original sources opened where we could. The file marks each claim as confirmed, different or not opened.
- **Wrong and fixed:** Knight loss (460, not 440 million USD); "most TODOs are never repaid"; the old `mutmut` command; four DORA measures, now five.
- **Not checked:** ISO/IEC/IEEE 14764:2022 and the books [P6], [P9], [P10] were not opened. McCabe (1976) was not reachable, so we used NIST SP 500-235.

## 2026-12-22, steps 3 and 6: slides

- **Output:** `slides/`
- **Checked:** file validation passes; every page was rendered and looked at; notes give speaker, time and sources; total is 75 minutes; no copied run of six words from the chapter except standard names, titles, commands and one attributed definition.
- **Wrong and fixed:** chart labels missing on slide 15; see also `team-only/instructor_review.md`.
- **Not checked:** how it looks in PowerPoint (we rendered it with LibreOffice), and real speaking time.

## 2026-12-22, steps 4 and 5: demo

- **Output:** `demo/`
- **Checked:** fresh clone; 5 old tests pass; all four versions replayed with `tools/check.sh` and gave the expected results.
- **Wrong and fixed:** round 1 was unfair (agents could see our tools), so we rebuilt and reran it. Our first comparison script missed `voucher=None`. Our first notes misreported what haiku-5 said.
- **Not checked:** a clone on another person's computer, a live run in front of people, the backup video.

## 2026-12-22, step 8: sceptical review

- **Output:** `team-only/instructor_review.md`
- **Reviewer and date:** TODO (a person must confirm every entry above)

## 2026-12-22, tutorial

- **Output:** `tutorial/`
- **Checked:** the starter zip unpacks and its 8 tests pass; each of the eight wrong versions gives different results from the original; two agents did the tutorial from the zip.
- **Results:** the starter's own tests catch 0 of 8 wrong versions. Tests by claude-sonnet-5-6 (107 new) and claude-haiku-5-5 (74 new) each catch 8 of 8. Refactor by claude-sonnet-5-6: complexity 23 to 6, 0 of 69,120 inputs differ.
- **Wrong and fixed:** ink prices were whole cents, so one "wrong" version gave the same results as the original. The first haiku run could not run Python and wrote no tests; the prompt now says to use `uv run python`.
- **Not checked:** Windows, a team using its own project, and real timing with people.
- **Reviewer and date:** TODO
