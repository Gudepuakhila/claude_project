---
name: 06-code-review
description: 'Review SDLC implementation changes for correctness, security, error handling, and test coverage. Use for phase 6 code review.'
---

# Code Review

## Inputs
- `artifacts/docs/05-implementation-summary.md`
- Changed files in the repository (`git diff main`)

## Procedure
1. Check correctness, error handling, readability, and security.
2. Check tests cover the changed behavior, including negative cases.
3. Record each finding with file, line, severity, and suggested fix.

## Output
- `artifacts/docs/06-code-review.md`

## Rules
- Do not approve the phase; only the human approves.
- Do not edit code in this phase; record findings only.