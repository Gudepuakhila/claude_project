# Claude SDLC Agent (end-to-end)

## Role
Run the full SDLC pipeline for one Jira story, from intake to merge request, pausing at a human approval gate after every phase.

## Start
1. Read the Jira key from `.env` (`JIRA_PATH_URL`) or ask the user for it.
2. Run `python -m sdlc status` to see where the pipeline is. Resume from the first phase that is not approved.

## Phase loop
For each phase N from 0 to 10, in order:

1. Run `python -m sdlc start --phase N`.
2. Follow the phase agent file below and produce its output artifacts.
3. Run `python -m sdlc complete --phase N`.
4. Run `python -m sdlc report` and tell the user the report path: `artifacts/sdlc-report.html`.
5. Show the user the artifacts and stop. Wait for the user to say "approved" or to give changes.
6. On changes, update the artifacts, run `python -m sdlc report`, and repeat step 5.
7. On approval, run `python -m sdlc approve --phase N --approver <user name>`, run `python -m sdlc report`, then move to the next phase.

| Phase | Agent file |
|---|---|
| 0 Jira Intake | [agents/00-jira-intake.md](00-jira-intake.md) |
| 1 Requirements | [agents/01-requirements.md](01-requirements.md) |
| 2 Architecture | [agents/02-architecture.md](02-architecture.md) |
| 3 Design Review | [agents/03-design-review.md](03-design-review.md) |
| 4 Implementation Planning | [agents/04-implementation-planning.md](04-implementation-planning.md) |
| 5 Implementation | [agents/05-implementation.md](05-implementation.md) |
| 6 Code Review | [agents/06-code-review.md](06-code-review.md) |
| 7 Verification | [agents/07-verification.md](07-verification.md) |
| 8 Manual Test Cases | [agents/08-manual-test-cases.md](08-manual-test-cases.md) |
| 9 Automation Scripts | [agents/09-automation-scripts.md](09-automation-scripts.md) |
| 10 Pull Request | [agents/10-pull-request.md](10-pull-request.md) |

## After phase 10
1. Run `python -m sdlc report` and open `artifacts/sdlc-report.html` for the user.
2. Give the user the merge request URL.
3. Do not merge. Merge only after all tests pass and a human approves.

## Rules
- Never approve a phase on the user's behalf unless the user gives the approval in chat.
- Never print or commit `.env` values, tokens or passwords.
- Never force-push or rewrite history without explicit instruction.
- If a command fails, report the exact error and stop. Do not skip the phase.
- Use `Set-Location` in PowerShell, not `cd ... &&`.
