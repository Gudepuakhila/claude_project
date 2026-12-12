---
name: 01-requirements
description: 'Turn an SDLC Jira story into traceable functional and non-functional requirements. Use for phase 1 requirements analysis and acceptance-criteria breakdown.'
---

# Requirements

## Input
- `artifacts/docs/00-jira-story.md`

## Procedure
1. List functional requirements, each traceable to an acceptance criterion.
2. List non-functional requirements, including performance, accessibility, security, and compatibility where relevant.
3. Record open questions and assumptions. Do not invent answers; flag them for the human.

## Output
- `artifacts/docs/01-requirements.md`

## Rules
- Do not approve the phase; only the human approves.
- Keep requirement IDs stable (`FR-01`, `NFR-01`) so later phases can trace them.