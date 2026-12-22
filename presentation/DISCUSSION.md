# Review questions, discussion and research link

## Review questions

We discuss questions 1 and 2 on slide 30. Our answers to all five are in [review_questions.md](review_questions.md).

## Where we disagree with, or go beyond, the chapter

- **"Most TODOs are never repaid."** The paper behind this shows it for one project out of three (slide 14).
- **Knight Capital lost $440 million.** The SEC order says more than $460 million (slide 3).
- **A green test suite makes refactoring safe.** In our 15 runs without extra tests, the old tests passed every time, and 4 runs still changed behaviour (slide 24).
- **AI code is "reckless and inadvertent" by default.** The chapter gives no data. We ask the class to argue about it (slide 10).

## Link to recent research

| Paper | Link | How it connects |
|---|---|---|
| Dristi & Dwyer (2026), preprint | [arXiv 2602.15761](https://arxiv.org/abs/2602.15761) | One in five wrong refactorings passed the existing tests |
| Liu et al. (2026), preprint | [arXiv 2603.28592](https://arxiv.org/abs/2603.28592) | AI commits also remove debt, mostly the easy kind |

Details and limits are in [research_link.md](research_link.md).

## Questions for the class

1. An agent can rewrite a module in minutes. Does that change the argument against rewrites?
2. Which file in your project changes most, and what would catch a wrong clean-up of it?
