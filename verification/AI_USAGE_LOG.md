# AI usage log

| Date | Step | Tool and model | Task given | Output | How it was checked | Problems and fixes | Human reviewer |
|---|---|---|---|---|---|---|---|
| 2026-12-22 | 1 | Claude Code, claude-opus-5-6 | Step 1 prompt from the lecture guide: map sections 10.1-10.13 | `presentation/content_map.md` | Script: section count, word limit, LO coverage, phrases shared with the chapter. Cited sources were NOT opened (step 2) | See `verification_log.md` | TODO |
| 2026-12-22 | 2 | Claude Code, claude-opus-5-6 | Check claims against original sources; find recent papers | `fact_check.md`, `research_link.md`, `review_questions.md` | Opened the sources; page or paragraph noted | Several textbook claims differ from their sources; listed in `fact_check.md` | TODO |
| 2026-12-22 | 4 | Claude Code, claude-opus-5-6 | Write the demo app, old tests, checks and prompts | `demo/` | Tests, fresh clone, replay | First version too easy and unfair to test; rebuilt | TODO |
| 2026-12-22 | 4 | Claude Code, claude-sonnet-5-6 | `demo/prompts/02_characterisation_tests.txt` | 76 pinned tests after trimming | Pass on the original code | Pinned behaviour nobody needs; removed | TODO |
| 2026-12-22 | 5 | Claude Code: claude-haiku-5-5, claude-sonnet-5-6, claude-opus-5-6 | `01_cleanup_no_net.txt` (15 runs), `03_refactor_with_spec.txt` (6 runs) | `demo/evidence/` | Pinned tests, input comparison, radon | 4 of 15 changed behaviour; see `demo/evidence/summary.md` | TODO |
| 2026-12-22 | 3, 6 | Claude Code, claude-opus-5-6 | Outline, slides and speaker notes on the course template | `slides/` | Validation, page-by-page look, overlap check with the chapter | Misreported one agent answer; corrected | TODO |
| 2026-12-22 | 8 | Claude Code, claude-opus-5-6 | Sceptical review | `team-only/instructor_review.md` | Compared with recorded evidence | See that file | TODO |
| 2026-12-22 | Tutorial | Claude Code, claude-opus-5-6 | Write the tutorial, starter app, slides and leader's guide | `tutorial/` | Built from scratch, unzipped and tested; slides rendered and looked at | See the verification log | TODO |
| 2026-12-22 | Tutorial | Claude Code: claude-haiku-5-5, claude-sonnet-5-6 | Do the tutorial as a student team would | Notes for the team | Tests, input comparison, radon | One run was blocked from running Python; prompt improved | TODO |
| 2026-12-23 | Lecture script | Claude Code, claude-opus-5-6 | Write longer speaker text for every slide, to fit 75 minutes | `team-only/SCRIPT_LECTURE.md`, speaker notes | Word count per slide; phrases compared with the textbook; wording compared with the rendered slides | Not rehearsed with a clock yet | TODO |
