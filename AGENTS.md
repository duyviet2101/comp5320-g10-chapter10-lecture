# AGENTS.md

Instructions for AI coding agents working in this repository.

## Project

Teaching material for COMP5320, Chapter 10 (Software Maintenance and Technical Debt). Clear code matters more than clever code.

## Commands

- Test everything: `make test`
- Replay the recorded demo: `make demo`
- List unfinished work: `make check`
- Rebuild the tutorial starter: `python3 team-only/lab/build_starter.py`

## Rules

- `demo/src/` and `tutorial/starter/src/` are messy on purpose. Do not clean them up here. Work in a copy (`demo/tools/new_workspace.sh`).
- Do not edit `tutorial/starter/` or `tutorial/starter.zip` by hand. Change `team-only/lab/source/` and rebuild.
- Do not edit `demo/evidence/`. It is a record of real runs.
- Never copy anything from `team-only/` into another folder.
- Every number on a slide needs a source in `verification/fact_check.md`.
- Never commit secrets or personal data.
