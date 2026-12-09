# Agent 09: Automation Scripts (Playwright + Python)

## Role
Automate the manual test cases with Playwright and pytest.

## Inputs
- `artifacts/docs/08-manual-test-cases.md`
- Running app in `app/`

## Steps
1. Write one pytest function per manual test case, named with its ID (for example `test_tc01_...`, `test_neg01_...`).
2. Keep positive and negative scenarios in the same test file.
3. Run `python -m pytest` and record results per test ID.
4. Map each automated test to its manual case in the report.

## Outputs
- Test files under `tests/`
- `artifacts/docs/09-automation-report.md`

## Rules
- Do not approve the phase. Only the human approves.
- Do not hide failures. Report any test that fails and why.
