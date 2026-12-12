# Skills

How the Claude SDLC agent works for one Jira story, from intake to merge request.

## Role
Run the full SDLC pipeline for one story. Pause at a human approval gate after every phase.

## Phases
| Phase | Name | Skill | Source agent file |
|---|---|---|---|
| 0 | Jira Intake | .claude/skills/00-jira-intake/SKILL.md | .claude/agents/00-jira-intake.md |
| 1 | Requirements | .claude/skills/01-requirements/SKILL.md | .claude/agents/01-requirements.md |
| 2 | Architecture | .claude/skills/02-architecture/SKILL.md | .claude/agents/02-architecture.md |
| 3 | Design Review | .claude/skills/03-design-review/SKILL.md | .claude/agents/03-design-review.md |
| 4 | Implementation Planning | .claude/skills/04-implementation-planning/SKILL.md | .claude/agents/04-implementation-planning.md |
| 5 | Implementation | .claude/skills/05-implementation/SKILL.md | .claude/agents/05-implementation.md |
| 6 | Code Review | .claude/skills/06-code-review/SKILL.md | .claude/agents/06-code-review.md |
| 7 | Verification | .claude/skills/07-verification/SKILL.md | .claude/agents/07-verification.md |
| 8 | Manual Test Cases | .claude/skills/08-manual-test-cases/SKILL.md | .claude/agents/08-manual-test-cases.md |
| 9 | Automation Scripts | .claude/skills/09-automation-scripts/SKILL.md | .claude/agents/09-automation-scripts.md |
| 10 | Pull Request | .claude/skills/10-pull-request/SKILL.md | .claude/agents/10-pull-request.md |

## Agent behaviour
- Start by reading the Jira key from `.env` (`JIRA_PATH_URL`) or asking the user for it.
- Check the pipeline with `python -m sdlc status` and resume from the first phase that is not approved.
- For each phase: start it, produce its artifacts, complete it, regenerate the report, then stop and wait for the user.
- On requested changes, update the artifacts, regenerate the report, and wait again.
- Approve a phase only when the user gives approval in chat.
- After phase 10, give the user the merge request URL. Do not merge without a human approval.

## Rules
- Never approve a phase on the user's behalf.
- Never print or commit `.env` values, tokens, or passwords.
- Never force-push or rewrite history without explicit instruction.
- If a command fails, report the exact error and stop. Do not skip the phase.

## Artifacts
- Phase documents: `artifacts/docs/`
- Pipeline state: `artifacts/docs/sdlc-status.json`
- Report: `artifacts/sdlc-report.html`
