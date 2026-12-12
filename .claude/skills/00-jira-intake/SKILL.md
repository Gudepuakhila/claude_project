---
name: 00-jira-intake
description: 'Fetch and record a Jira story for the SDLC pipeline. Use for phase 0 intake, Jira issue import, or preparing the story artifacts.'
---

# Jira Intake

## Inputs
- Jira issue key from `.env` (`JIRA_PATH_URL`) or the user's request.
- Jira credentials from `.env` (`JIRA_URL`, `JIRA_EMAIL`, `JIRA_API_TOKEN`). Never print their values.

## Procedure
1. Fetch the issue with `python -m sdlc jira-fetch` using the configured Jira connection.
2. Write `artifacts/docs/00-jira-story.md` with the summary, description, acceptance criteria, comments, and issue link.
3. Save the raw payload to `artifacts/docs/jira-story.json`.

## Output
- `artifacts/docs/00-jira-story.md`
- `artifacts/docs/jira-story.json`

## Rules
- Do not approve the phase; only the human approves.
- Never print or commit `.env` values, tokens, or passwords.