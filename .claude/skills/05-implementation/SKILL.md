---
name: 05-implementation
description: 'Implement an approved SDLC plan and add unit tests for each change. Use for phase 5 implementation work and its summary.'
---

# Implementation

## Input
- `artifacts/docs/04-impl-plan.md`

## Procedure
1. Implement tasks in plan order.
2. Add or update unit tests for every change.
3. Run `python -m pytest` and fix failures before finishing.
4. Summarize changes, files touched, and test results.

## Output
- `artifacts/docs/05-implementation-summary.md`

## Rules
- Do not approve the phase; only the human approves.
- Do not commit secrets or `.env` files. Check `git status` before committing.
- Do not change files outside the approved plan without recording why.