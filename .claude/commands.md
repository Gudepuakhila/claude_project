# Commands

CLI commands for the SDLC pipeline. Run from the project root with `python -m sdlc`.

| Command | Purpose |
|---|---|
| `init --story KEY [--force]` | Start a new pipeline for a Jira story (phase 0). `--force` overwrites existing state. |
| `jira-fetch [--from-file PATH]` | Read the Jira user story (phase 0). `--from-file` uses a local .json, .md, .txt, or .docx file. |
| `start --phase N` | Start phase N. The previous phase must be approved. |
| `complete --phase N [--artifact PATH]` | Mark phase N complete and request human approval. `--artifact` is repeatable. |
| `approve --phase N --approver NAME [--comments TEXT]` | HUMAN ONLY. Approve phase N. |
| `reject --phase N --approver NAME [--comments TEXT]` | HUMAN ONLY. Reject phase N and request changes. |
| `status` | Print pipeline status as JSON. |
| `report` | Regenerate `artifacts/sdlc-report.html`. |
| `create-pr --title TITLE [--base main] [--draft]` | Push the branch and raise the GitLab merge request (phase 10). |

## Typical flow
1. `python -m sdlc init --story KEY`
2. `python -m sdlc jira-fetch`
3. `python -m sdlc complete --phase 0`, then `python -m sdlc report`
4. The user approves in chat, and the human runs `python -m sdlc approve --phase 0 --approver NAME`
5. `python -m sdlc start --phase 1`, and repeat for each phase through phase 10
6. `python -m sdlc create-pr --title "..."`

## Notes
- `approve` and `reject` are for human use only.
- `create-pr` requires phase 10 to be in progress and a clean working tree.
- Use `Set-Location` in PowerShell, not `cd ... &&`.
