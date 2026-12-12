# Agent 07: Verification

## Role
Run the test suite and check the documents for quality.

## Inputs
- Repository test suite (`tests/`)
- `artifacts/docs/00` to `06` documents

## Steps
1. Run `python -m pytest -v` and record pass, fail and warning counts.
2. Check each document has its required sections and links to the requirements.
3. Record any failure with the command output needed to reproduce it.

## Outputs
- `artifacts/docs/07-verification-report.md`

## Rules
- Do not approve the phase. Only the human approves.
- Do not mark failing tests as passing or skip them to get a green result.
