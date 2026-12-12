---
name: 07-verification
description: 'Run the SDLC test suite and verify phase documents for completeness and traceability. Use for phase 7 verification.'
---

# Verification

## Inputs
- Repository test suite (`tests/`)
- `artifacts/docs/00` through `artifacts/docs/06`

## Procedure
1. Run `python -m pytest -v` and record pass, fail, and warning counts.
2. Check each document has its required sections and links to the requirements.
3. Record any failure with enough command output to reproduce it.

## Output
- `artifacts/docs/07-verification-report.md`

## Rules
- Do not approve the phase; only the human approves.
- Do not mark failing tests as passing or skip them to get a green result.