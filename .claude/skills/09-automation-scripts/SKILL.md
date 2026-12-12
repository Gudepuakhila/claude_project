---
name: 09-automation-scripts
description: 'Automate manual SDLC test cases with Playwright and pytest. Use for phase 9 browser test implementation and results reporting.'
---

# Automation Scripts

## Inputs
- `artifacts/docs/08-manual-test-cases.md`
- Running application in `app/`

## Procedure
1. Write one pytest function per manual test case, named with its ID (for example, `test_tc01_...` or `test_neg01_...`).
2. Keep positive and negative scenarios in the same test file.
3. Run `python -m pytest` and record results per test ID.
4. Map each automated test to its manual case in the report.

## Outputs
- Automation test files under `tests/automation_scripts/`
- `artifacts/docs/09-automation-report.md`

## Rules
- Do not approve the phase; only the human approves.
- Do not hide failures. Report any test that fails and why.