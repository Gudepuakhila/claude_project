import argparse
import json
import sys
from pathlib import Path

from dotenv import load_dotenv

from . import state as st
from .jira_client import JiraError, fetch_issue, load_story_from_file, story_to_markdown, validate_issue_key
from .phases import DOCS_DIR, LAST_PHASE_ID, PHASES, REPORT_FILE, ROOT, STATUS_FILE
from .pr import PullRequestError, create_merge_request


def cmd_init(args) -> None:
    key = validate_issue_key(args.story)
    if STATUS_FILE.exists() and not args.force:
        raise st.GateError(f"{STATUS_FILE.relative_to(ROOT)} already exists. Use --force to start a new pipeline.")
    state = st.new_state(key)
    st.start_phase(state, 0)
    st.save_state(state)
    print(f"Pipeline initialised for {key}. Phase 0 (Jira Intake) is in progress.")


def cmd_jira_fetch(args) -> None:
    state = st.load_state()
    st.require_in_progress(state, 0)
    key = state["story"]["key"]
    story = load_story_from_file(Path(args.from_file), key) if args.from_file else fetch_issue(key)

    DOCS_DIR.mkdir(parents=True, exist_ok=True)
    (DOCS_DIR / "jira-story.json").write_text(json.dumps(story, indent=2), encoding="utf-8")
    (DOCS_DIR / "00-jira-story.md").write_text(story_to_markdown(story), encoding="utf-8")

    state["story"].update(summary=story.get("summary"), url=story.get("url"))
    st.record_event(state, 0, "user story read", f"source={story.get('source')}")
    st.save_state(state)
    print(json.dumps(story, indent=2))


def cmd_start(args) -> None:
    state = st.load_state()
    st.start_phase(state, args.phase)
    st.save_state(state)
    print(f"Phase {args.phase} ({PHASES[args.phase].name}) started.")


def cmd_complete(args) -> None:
    state = st.load_state()
    st.complete_phase(state, args.phase, args.artifact or [])
    st.save_state(state)
    print(f"Phase {args.phase} ({PHASES[args.phase].name}) completed. Awaiting HUMAN APPROVAL.")
    print(f"Review artifacts and report: {REPORT_FILE.relative_to(ROOT)}")


def cmd_decide(args, approved: bool) -> None:
    state = st.load_state()
    st.decide_phase(state, args.phase, approved, args.approver, args.comments)
    st.save_state(state)
    verdict = "APPROVED" if approved else "REJECTED (changes requested)"
    print(f"Phase {args.phase} ({PHASES[args.phase].name}) {verdict} by {args.approver}.")
    if approved and args.phase < LAST_PHASE_ID:
        print(f"Next: python -m sdlc start --phase {args.phase + 1}")
    elif not approved:
        print(f"Rework then: python -m sdlc start --phase {args.phase}")


def cmd_status(_args) -> None:
    state = st.load_state()
    summary = {
        "story": state["story"],
        "overall_status": state["overall_status"],
        "current_phase": state["current_phase"],
        "phases": [
            {"id": p["id"], "name": p["name"], "status": p["status"], "approval": p["approval"]["status"]}
            for p in state["phases"]
        ],
    }
    print(json.dumps(summary, indent=2))


def cmd_report(_args) -> None:
    st.save_state(st.load_state())
    print(f"Report written to {REPORT_FILE.relative_to(ROOT)}")


def cmd_create_pr(args) -> None:
    state = st.load_state()
    st.require_in_progress(state, LAST_PHASE_ID)
    body = ROOT / "artifacts/docs/10-pr-description.md"
    if not body.is_file():
        raise st.GateError(f"Missing PR description: {body.relative_to(ROOT)}")

    url = create_merge_request(args.base, args.title, str(body), args.draft)
    state["merge_request"] = {"url": url, "base": args.base, "title": args.title}
    st.record_event(state, LAST_PHASE_ID, "merge request created", url)
    st.save_state(state)
    print(f"Merge request created: {url}")


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="python -m sdlc", description="Agentic SDLC pipeline with human approval gates")
    sub = parser.add_subparsers(dest="command", required=True)
    phase_arg = {"type": int, "required": True, "choices": range(0, LAST_PHASE_ID + 1), "metavar": f"0-{LAST_PHASE_ID}"}

    p = sub.add_parser("init", help="Start a new pipeline for a Jira story (Phase 0)")
    p.add_argument("--story", required=True, help="Jira issue key, e.g. PROJ-123")
    p.add_argument("--force", action="store_true", help="Overwrite an existing pipeline state")
    p.set_defaults(func=cmd_init)

    p = sub.add_parser("jira-fetch", help="Read the Jira user story (Phase 0)")
    p.add_argument("--from-file", help="Offline fallback: .json/.md/.txt/.docx story file")
    p.set_defaults(func=cmd_jira_fetch)

    p = sub.add_parser("start", help="Start a phase (requires previous phase approved)")
    p.add_argument("--phase", **phase_arg)
    p.set_defaults(func=cmd_start)

    p = sub.add_parser("complete", help="Mark a phase complete and request human approval")
    p.add_argument("--phase", **phase_arg)
    p.add_argument("--artifact", action="append", help="Additional artifact path (repeatable)")
    p.set_defaults(func=cmd_complete)

    for name, approved in (("approve", True), ("reject", False)):
        p = sub.add_parser(name, help=f"HUMAN ONLY: {name} a phase awaiting approval")
        p.add_argument("--phase", **phase_arg)
        p.add_argument("--approver", required=True)
        p.add_argument("--comments")
        p.set_defaults(func=lambda a, ok=approved: cmd_decide(a, ok))

    sub.add_parser("status", help="Print pipeline status as JSON").set_defaults(func=cmd_status)
    sub.add_parser("report", help="Regenerate the HTML report").set_defaults(func=cmd_report)

    p = sub.add_parser("create-pr", help="Push branch and raise the GitLab merge request (Phase 10)")
    p.add_argument("--base", default="main")
    p.add_argument("--title", required=True)
    p.add_argument("--draft", action="store_true")
    p.set_defaults(func=cmd_create_pr)
    return parser


def main(argv: list[str] | None = None) -> int:
    load_dotenv(ROOT / ".env")
    args = build_parser().parse_args(argv)
    try:
        args.func(args)
    except (st.GateError, JiraError, PullRequestError) as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
