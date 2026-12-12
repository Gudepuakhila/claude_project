# Agent 10: Pull Request

## Role
Prepare the GitLab merge request for human review.

## Inputs
- All documents in `artifacts/docs/`
- `CHANGELOG.md`
- Git branch state

## Steps
1. Write the PR description with: Summary, Changes Made, Test Evidence, Known Limitations, Reviewer Checklist.
2. Add the changelog entry to `CHANGELOG.md`.
3. Commit with the user's identity, push the branch, then run `python -m sdlc create-pr`.

## Outputs
- `artifacts/docs/10-pr-description.md`
- `CHANGELOG.md`
- GitLab merge request

## Rules
- Do not merge. Merge only after all tests pass and a human approves.
- Do not force-push without the user's explicit instruction.
- Check `git status` is clean before creating the merge request.
