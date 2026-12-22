# Chapter 10 content map

Source: [B1] https://book.agentic-swe.dev/chapter_10.html, read in full on 2026-12-22.
Status: approved by the team lead on 2026-12-22. The minutes below are the first plan; `slides/outline.md` has the final times.

- Key ideas are paraphrased, 25 words at most.
- "Cites" lists what the book cites. It does not mean we have opened those sources; that is step 2.
- Examples are ours and are not in the book. They use an invented campus shuttle-booking app, so never present them as real cases.
- V1-V12 point to the "To verify" list below.

| Section | Key idea (our words) | LO | Cites | Our example (invented) |
|---|---|---|---|---|
| 10.1 Why maintenance dominates | Most software cost arrives after release. Environments shift, so untouched systems still decay, and agents speed up writing without speeding up understanding. | LO1 | Lientz & Swanson 1980 [S4]; Sommerville 2016 (no link); Lehman 1980 [S1]. See V1, V2 | Nobody edits the shuttle app for a year, yet login breaks because the university changed its sign-on provider. |
| 10.2 Four types of maintenance | Classify work by its trigger: fault, changed environment, desired improvement, or future risk. Prevention loses funding because its success is invisible. | LO1 | ISO/IEC 14764:2006, now see [S2]; Boehm 1981 [S5]; Jones 2013 [S6]. See V3, V4 | Corrective: fix double bookings. Adaptive: support the new map API. Perfective: simplify the seat-picker code. Preventive: test the timetable parser before exam season. |
| 10.3 What technical debt means | Debt is the distance between current understanding and existing code. Classify it by two questions: was it chosen, and was it sensible? | LO2 | Cunningham 1992 [D1]; Fowler 2009 [D2]. See V5 | Prudent and deliberate: hard-code two routes for the pilot, with a ticket to remove them. Reckless and inadvertent: an agent queries the database from a UI handler because nobody told it the layering rule. |
| 10.4 Taxonomy of debt | Debt comes in kinds that block each other's repayment. Agent-written debt is harder to spot because it looks competent. | LO3, LO2 | No external source; the AI-debt list is the author's claim. Support it with [R2], [R5], [R6] | The booking module needs refactoring (code debt), but has no tests (test debt), so tests must come first. |
| 10.5 Detecting debt | Match the detector to the debt: comment search, complexity, churn times complexity, dependency audits, and mutation testing for weak tests. | LO3 | Potdar & Shihab 2014 [D3]; McCabe 1976 [D4]; Tornhill 2018 [D5]. See V6, V7, V8 | A tangled fare-import script unchanged for two years ranks below a moderately complex booking file edited every week. |
| 10.6 Quantifying and communicating | Debt estimates show direction, not precise truth. Give stakeholders consequences they own: slower delivery, more defects, longer recovery. | LO4 (supports) | Letouzey 2012 [D7]; Forsgren et al. 2018 [S7]. See V9 | Instead of "the booking file has complexity 30", say "each new route now takes a week, and most of that is retesting bookings". |
| 10.7 Repayment strategies | Let the debt's shape choose the strategy: how spread out, how often touched, how structural, and who depends on it. Avoid full rewrites. | LO4 | Spolsky 2000 [P5]; Feathers (named, not linked here) [P6]. Our additions: [P1], [P2], [P3]. See V10 | Renaming a field in the public timetable API: serve old and new names together, move clients over, then remove the old one (parallel change). |
| 10.8 AI-assisted maintenance | Use agents to explain code and draft tests first. Refactor only once current behaviour is pinned, then compare variants against those tests. | LO5 | Feathers 2004 [P6]. Challenge or support with [R1] | An agent tidies `if seats is None` into `if not seats`. A full bus (0 seats) is now treated as "capacity unknown". |
| 10.9 Debugging as maintenance | Debug like an experimenter: reproduce, narrow by bisection, and use production evidence. Then study the system's failure, not a culprit. | LO6 | Kernighan & Pike 1999 [P10]; Majors et al. 2022 [P9]; Beyer et al. 2016 [P8] | Bookings vanish only around midnight. A test with a fixed clock reproduces it, then bisect finds the time-zone commit. |
| 10.10 Working with legacy code | Missing tests, not age, make code legacy. Find seams where behaviour can be substituted, and read history for lost intent. | LO5 | Feathers (named, not linked here) [P6]; our addition: [P4] | `send_reminder()` calls the clock directly. Passing the clock as a parameter creates a seam, so a test can set the time. |
| 10.11 Knowledge debt and documentation | Tests can protect behaviour, but nothing automatically protects reasons. Record decisions, odd constraints and recovery steps near the code. | LO3 | Nygard 2011 [P7] | A comment says the ten-minute booking hold matches the payment provider's timeout, so nobody "simplifies" it to five. |
| 10.12 Maintenance maturity model | Teams range from pure firefighting to repaying debt within everyday changes. Agents can help a team climb if someone directs them. | LO1, LO3 (supports) | No external source. See V11 | The team moves from fixing outages (L1) to a fixed monthly dependency-update day (L3). |
| 10.13 Key takeaways | Maintenance is the main job: detect debt with the right tool, pin behaviour, repay by shape, and write down why. | LO1-LO6 | No new sources | Closing question: "Which file in your team project changes most, and what would catch a wrong clean-up of it?" |

## Learning objective coverage

| LO | Main sections | Planned lecture part |
|---|---|---|
| LO1 Four types, underfunded prevention | 10.1, 10.2 | 5-13 min |
| LO2 Debt quadrant and AI code | 10.3, 10.4 | 13-23 min |
| LO3 Debt types and detection | 10.4, 10.5, 10.11 | 13-32 min |
| LO4 Choosing a repayment strategy | 10.7, 10.6 | 23-40 min |
| LO5 Safe refactoring with AI | 10.8, 10.10 | 40-63 min |
| LO6 Debugging and postmortems | 10.9 | 58-63 min |

**LO6 coverage:** solved in the final outline. Knight Capital is now a 3-minute postmortem exercise (slide 4), and debugging has its own slide (25).

## Questions we checked

Answers are in `verification/fact_check.md`. Still open: V3 (we have not read the 2022 ISO text). V1, V2, V4 and V11 have no source we could confirm, so they are not on the slides.

| ID | Book section | What to check |
|---|---|---|
| V1 | 10.1 | Maintenance as 60-80% of cost, credited to Lientz & Swanson. Does the 1980 survey say this, and is it cost or effort? |
| V2 | 10.1 | The 1:10 writing-to-reading ratio has no citation. Find a source or drop the number. |
| V3 | 10.2 | The four categories come from the withdrawn 2006 edition. Check the categories and definitions in the 2022 edition. |
| V4 | 10.2 | The 1:5:10:50 cost progression (Boehm) and the 30-100x factor (Jones). Avoid both unless we open the originals. |
| V5 | 10.3 | The book says AI code lands in reckless-inadvertent by default, without a source. Present it as an argument for the class to challenge. |
| V6 | 10.5 | "Most TODOs are never repaid" and a FIXME lifetime of years, credited to Potdar & Shihab. Check what the paper measured. |
| V7 | 10.5 | Complexity limits of 15 and 30 have no source. Compare with McCabe's own limit and radon's grades [T1]. |
| V8 | 10.5 | The mutmut command uses `--paths-to-mutate`. Test it on the version we install. |
| V9 | 10.6 | The book lists four DORA metrics; dora.dev may list five [S3]. The cycle-time and hotspot figures in this section are illustrative, not data. |
| V10 | 10.7 | Netscape: check what Spolsky wrote about the three years, and treat "killed the company" as opinion. |
| V11 | 10.12 | "Most organisations sit between L1 and L2" has no source. Do not show it as a fact. |
| V12 | Opening | Knight Capital: loss (440 or 460 million USD), age of the dead code, number of executions and stocks, and the comparison with market value. Use [K1]. |
