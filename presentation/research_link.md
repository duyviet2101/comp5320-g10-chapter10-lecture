# Research link

Both papers were read from their arXiv PDFs on 2026-12-22. Both are preprints: no publication venue is stated on arXiv. The presenter still needs to read them.

## Main paper [R1]

Dristi & Dwyer (2026), *A Differential Fuzzing-Based Evaluation of Functional Equivalence in LLM-Generated Code Refactorings*, arXiv:2602.15761v1.

- **Question:** When a model refactors code, does the behaviour stay the same, and do existing tests notice when it does not?
- **Method:** Six models refactored Python problems from HumanEval, MBPP and APPS. Old and new versions ran on 1,000-2,000 generated inputs each. After removing timeouts and compile errors, 3,538 refactorings remained (section 3.2).
- **Result:** Per model, 19-35% were not equivalent (Table 2). Of the 933 non-equivalent ones, 202 passed the existing tests (added up from Table 3), about one in five.
- **Limitation:** Small benchmark problems, Python only, prompts without examples, and no agent that can run code and correct itself. The newest models are not included.
- **Link to Chapter 10:** Supports pinning behaviour before refactoring. It goes further: even an existing green suite is not enough evidence. Our own trials used agents that could run code, so compare the two with care.

## Contrast paper [R2]

Liu et al. (2026), *Debt Behind the AI Boom*, arXiv:2603.28592v3.

- **Question:** What debt do AI commits add to real projects, and does it stay?
- **Method:** Static analysis before and after 302.6k AI-authored commits in 6,299 GitHub repositories, then tracking each issue to the latest version.
- **Result:** 22.7% of tracked issues survive (Table 6). AI commits fixed slightly more code smells than they added (439,817 against 432,748), but added more correctness and security issues than they fixed (RQ3).
- **Limitation:** No comparison with human-only commits, so it cannot say AI is worse than people. It sees only commits that disclose AI use, and only what static analysis can detect.
- **Link to Chapter 10:** Complicates the simple story that AI only adds debt. It fits the chapter's last point: the same tools can repay debt when directed.

## Question for the class

R1 says do not trust the refactor. R2 says AI removes slightly more smells than it adds. Can both be true?
*(Yes. Smells are about how code looks; equivalence is about what it does.)*
