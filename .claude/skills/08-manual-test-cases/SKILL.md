---
name: 08-manual-test-cases
description: 'Write manual test cases traced to Jira acceptance criteria and SDLC requirements. Use for phase 8 manual QA test design.'
---

# Manual Test Cases

## Inputs
- `artifacts/docs/00-jira-story.md` (acceptance criteria)
- `artifacts/docs/01-requirements.md`

## Procedure
1. Write positive cases for each acceptance criterion.
2. Write negative and boundary cases, including invalid input, empty input, unknown values, duplicates, and server or network failure.
3. Give each case an ID, steps, expected result, and the requirement it covers.

## Output
- `artifacts/docs/08-manual-test-cases.md`
- `manual_test_cases/Manual_Test_Cases.xlsx` with execution status, actual result, tester, and notes fields.

## Rules
- Do not approve the phase; only the human approves.
- Every requirement must have at least one positive and one negative case.