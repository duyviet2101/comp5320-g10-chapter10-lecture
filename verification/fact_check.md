# Fact check

Checked on 2026-12-22 by opening the source named in each row. Source codes follow the lecture guide; [X1] and [X2] are added here.
Status: **confirmed** (source says it), **differs** (book and source disagree; we use the source), **not opened** (kept off the slides).

## Used on the slides

| Claim we show | Source and location | Status |
|---|---|---|
| Knight lost more than 460 million USD | [K1] SEC order, para. 10 (p. 4) and 17 (p. 6) | **differs**: the book says 440 million and cites this same order |
| About 45 minutes, 4 million executions, 154 stocks, 212 parent orders | [K1] para. 17 | confirmed |
| Power Peg code unused since 2003; part of it moved in 2005 and not retested | [K1] para. 14 | **differs**: the book says eight years old; 2003 to 2012 is nine years unused |
| One of eight servers missed the new code; no second person checked | [K1] para. 15 | confirmed |
| A flag that used to start Power Peg was reused | [K1] para. 13 | confirmed |
| 97 automated e-mails before the market opened, not treated as alerts | [K1] para. 19 | confirmed (not in the book) |
| Removing the new code from the seven good servers made it worse | [K1] para. 27 | confirmed (not in the book) |
| No written deployment procedure for this system | [K1] para. 26 | confirmed |
| Lehman's laws: continuing change, increasing complexity | [S1] Table I, p. 1068 | confirmed |
| "Declining quality" as a 1980 law | [S1] Table I lists five laws; this is not one of them | **differs**: we do not credit it to the 1980 paper |
| Some 70% of 1977 US software spending went on maintenance | [S1] section I.C, p. 1060 | confirmed. We use this instead of the book's 60-80% |
| Developers spend about 58% of their time understanding software (78 professionals, 3,148 hours) | [X1] abstract, p. 951 | confirmed. We use this instead of the book's uncited 1:10 ratio |
| Four debt quadrants | [D2] | confirmed |
| Debt left after several releases: Eclipse about 63%, ArgoUML 34.7%, Apache httpd 25.45% | [D3] RQ3, Tables VII-IX | **differs**: the book says most TODOs are never repaid. In two of three projects most were removed |
| Hotspots are 2-4% of the code and attract 20-70% of development | [D6] slide 20 | confirmed as the speaker's claim; it is a vendor talk, not a peer-reviewed study |
| Complexity limit of 10 proposed by McCabe; up to 15 used with care | [X2] | confirmed. The 1976 paper itself did not open |
| radon grades: C is 11-20, D is 21-30 | [T1] | confirmed |
| Five DORA metrics | [S3], page updated 5 January 2026 | **differs**: the book lists four |
| A rewrite gives competitors "two or three years" | [P5] | confirmed. It is Spolsky's opinion. The article does not say the rewrite killed Netscape |
| 19-35% of LLM refactorings not equivalent; about 21% of those pass existing tests | [R1] abstract; Tables 2 and 3 | confirmed |
| 302.6k AI commits, 6,299 repositories, 22.7% of tracked issues survive | [R2] v3 abstract; Table 6 | confirmed |
| AI commits fixed 439,817 code smells and added 432,748 | [R2] v3, RQ3 net impact | confirmed |

## Kept off the slides

| Claim in the book | Why |
|---|---|
| Maintenance is 60-80% of cost (Lientz & Swanson 1980) | Book not opened; secondary sources disagree on what it measured |
| 1:5:10:50 (Boehm) and 30-100x (Jones) | Originals not opened |
| Knight lost more than its market value | Not in the parts of the SEC order we read |
| "Most organisations sit between L1 and L2" | No source given |
| Complexity above 30 "is a hazard" | No source given |
| Median FIXME lifetime measured in years | Not found in [D3] |

## Needs a human

- **ISO/IEC/IEEE 14764:2022 [S2]:** iso.org blocked our request and the standard is paid. We confirmed the 2022 edition exists and has a "Types of maintenance" clause (8.2), but not its wording. The slide credits the four types to the textbook and mentions the newer edition. Check it in the library if you can.
- **AI code lands in reckless-inadvertent:** this is the author's argument, with no data behind it. The slide asks the class to challenge it.

## Tool checks

| Item | Result |
|---|---|
| Tutorial 10 function, `radon 6.0.1` | D (23), not D (17) as printed |
| `mutmut run --paths-to-mutate=src/`, mutmut 3.10.0 | Fails: no such option. The README uses `source_paths` in the config file |

## Added sources

- [X1] Xia, X., Bao, L., Lo, D., Xing, Z., Hassan, A. E., & Li, S. (2018). Measuring Program Comprehension: A Large-Scale Field Study with Professionals. *IEEE TSE*, 44(10), 951-976. https://xin-xia.github.io/publication/TSE17.pdf
- [X2] Watson, A. H., & McCabe, T. J. (1996). *Structured Testing: A Testing Methodology Using the Cyclomatic Complexity Metric*. NIST SP 500-235. Copy read: https://www.eng.auburn.edu/~kchang/comp6710/readings/Integration.Testing.McCabe.NIST.pdf
