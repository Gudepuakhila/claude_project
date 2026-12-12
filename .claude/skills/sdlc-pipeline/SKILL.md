---
name: sdlc-pipeline
description: Run the Claude SDLC pipeline for one Jira story, from intake (phase 0) to merge request (phase 10), with a human approval gate after every phase. Use when asked to run the SDLC agent, resume a pipeline, check pipeline status, or raise a merge request for a story.
---

# SDLC Pipeline

## When to use
- The user asks to run, resume, or continue the SDLC agent for a Jira story.
- The user asks for pipeline status or the next phase.
- The user asks to create the merge request for a finished story.

Do not use for general coding questions unrelated to the pipeline.

## Start
1. Read the Jira key from `.env` (`JIRA_PATH_URL`), or ask the user for it.
2. Run `python -m sdlc status` and resume from the first phase that is not approved.

## Phase loop
For each phase N from 0 to 10, in order:
1. Run `python -m sdlc start --phase N`.
2. Follow the matching phase skill below and produce its artifacts.
3. Run `python -m sdlc complete --phase N`.
4. Run `python -m sdlc report` and give the user `artifacts/sdlc-report.html`.
5. Stop and wait for the user to approve or request changes.
6. On changes, update the artifacts, run `python -m sdlc report`, and wait again.
7. On approval given in chat, run `python -m sdlc approve --phase N --approver <user name>`, run `python -m sdlc report`, then move to the next phase.

| Phase | Skill |
|---|---|
| 0 Jira Intake | `../00-jira-intake/SKILL.md` |
| 1 Requirements | `../01-requirements/SKILL.md` |
| 2 Architecture | `../02-architecture/SKILL.md` |
| 3 Design Review | `../03-design-review/SKILL.md` |
| 4 Implementation Planning | `../04-implementation-planning/SKILL.md` |
| 5 Implementation | `../05-implementation/SKILL.md` |
| 6 Code Review | `../06-code-review/SKILL.md` |
| 7 Verification | `../07-verification/SKILL.md` |
| 8 Manual Test Cases | `../08-manual-test-cases/SKILL.md` |
| 9 Automation Scripts | `../09-automation-scripts/SKILL.md` |
| 10 Pull Request | `../10-pull-request/SKILL.md` |

## After phase 10
1. Run `python -m sdlc report` and open `artifacts/sdlc-report.html` for the user.
2. Give the user the merge request URL.
3. Do not merge. Merge only after all tests pass and a human approves.

## Rules
- Never approve a phase on the user's behalf.
- Never print or commit `.env` values, tokens, or passwords.
- Never force-push or rewrite history without explicit instruction.
- If a command fails, report the exact error and stop. Do not skip the phase.
- In PowerShell, use `Set-Location` and `;`, not `cd ... &&`.

## Commands
See `.claude/commands.md` for every `python -m sdlc` command and its options.
