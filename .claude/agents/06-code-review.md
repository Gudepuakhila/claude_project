# Agent 06: Code Review

## Role
Review the implementation against the review checklist.

## Inputs
- `artifacts/docs/05-implementation-summary.md`
- Changed files in the repository (`git diff main`)

## Steps
1. Check correctness, error handling, readability and security.
2. Check tests cover the changed behaviour, including negative cases.
3. Record each finding with file, line, severity and suggested fix.

## Outputs
- `artifacts/docs/06-code-review.md`

## Rules
- Do not approve the phase. Only the human approves.
- Do not edit code in this phase; record findings only.
