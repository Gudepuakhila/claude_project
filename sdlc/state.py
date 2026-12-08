import json
from datetime import datetime, timezone
from pathlib import Path

from .phases import LAST_PHASE_ID, PHASES, ROOT, STATUS_FILE, get_phase
from .report import write_report

NOT_STARTED = "not_started"
IN_PROGRESS = "in_progress"
AWAITING_APPROVAL = "awaiting_approval"
APPROVED = "approved"
CHANGES_REQUESTED = "changes_requested"


class GateError(Exception):
    """Raised when a phase transition violates the human approval gates."""


def _now() -> str:
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def new_state(story_key: str) -> dict:
    now = _now()
    return {
        "pipeline": "Agentic SDLC - Human-in-the-Loop",
        "story": {"key": story_key, "summary": None, "url": None},
        "created_at": now,
        "updated_at": now,
        "overall_status": IN_PROGRESS,
        "current_phase": {"id": 0, "name": PHASES[0].name, "status": NOT_STARTED},
        "phases": [
            {
                "id": p.id,
                "key": p.key,
                "name": p.name,
                "description": p.description,
                "status": NOT_STARTED,
                "started_at": None,
                "completed_at": None,
                "artifacts": [],
                "approval": {
                    "required": True,
                    "status": "not_requested",
                    "approver": None,
                    "decided_at": None,
                    "comments": None,
                },
            }
            for p in PHASES
        ],
        "history": [],
    }


def load_state() -> dict:
    if not STATUS_FILE.exists():
        raise GateError("Pipeline not initialised. Run: python -m sdlc init --story <JIRA-KEY>")
    return json.loads(STATUS_FILE.read_text(encoding="utf-8"))


def save_state(state: dict) -> None:
    state["updated_at"] = _now()
    STATUS_FILE.parent.mkdir(parents=True, exist_ok=True)
    STATUS_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")
    write_report(state)


def _phase_entry(state: dict, phase_id: int) -> dict:
    get_phase(phase_id)
    return state["phases"][phase_id]


def _log(state: dict, phase_id: int, event: str, by: str, details: str | None = None) -> None:
    state["history"].append(
        {"timestamp": _now(), "phase": phase_id, "event": event, "by": by, "details": details}
    )


def _set_current(state: dict, phase_id: int) -> None:
    entry = state["phases"][phase_id]
    state["current_phase"] = {"id": phase_id, "name": entry["name"], "status": entry["status"]}


def start_phase(state: dict, phase_id: int) -> None:
    entry = _phase_entry(state, phase_id)
    if phase_id > 0:
        previous = state["phases"][phase_id - 1]
        if previous["status"] != APPROVED:
            raise GateError(
                f"Phase {phase_id} is blocked: phase {phase_id - 1} ({previous['name']}) "
                f"is '{previous['status']}' and needs human approval first."
            )
    if entry["status"] in (APPROVED, AWAITING_APPROVAL):
        raise GateError(f"Phase {phase_id} is already '{entry['status']}'.")
    entry["status"] = IN_PROGRESS
    entry["started_at"] = entry["started_at"] or _now()
    _set_current(state, phase_id)
    _log(state, phase_id, "started", "agent")


def complete_phase(state: dict, phase_id: int, extra_artifacts: list[str]) -> None:
    entry = _phase_entry(state, phase_id)
    if entry["status"] != IN_PROGRESS:
        raise GateError(f"Phase {phase_id} must be 'in_progress' to complete (is '{entry['status']}').")

    artifacts = list(dict.fromkeys([*get_phase(phase_id).required_artifacts, *extra_artifacts]))
    missing = [a for a in artifacts if not (ROOT / a).exists()]
    if missing:
        raise GateError(f"Phase {phase_id} cannot complete; missing artifacts: {', '.join(missing)}")

    entry["artifacts"] = [Path(a).as_posix() for a in artifacts]
    entry["status"] = AWAITING_APPROVAL
    entry["completed_at"] = _now()
    entry["approval"].update(status="pending", approver=None, decided_at=None, comments=None)
    _set_current(state, phase_id)
    _log(state, phase_id, "completed - awaiting human approval", "agent")


def decide_phase(state: dict, phase_id: int, approved: bool, approver: str, comments: str | None) -> None:
    entry = _phase_entry(state, phase_id)
    if entry["status"] != AWAITING_APPROVAL:
        raise GateError(f"Phase {phase_id} is not awaiting approval (is '{entry['status']}').")
    if not approver.strip():
        raise GateError("Approver name is required.")
    if not approved and not (comments and comments.strip()):
        raise GateError("Comments are required when rejecting a phase.")

    entry["approval"].update(
        status="approved" if approved else "rejected",
        approver=approver.strip(),
        decided_at=_now(),
        comments=comments,
    )
    entry["status"] = APPROVED if approved else CHANGES_REQUESTED
    _log(state, phase_id, "approved" if approved else "rejected", approver.strip(), comments)

    if approved and phase_id == LAST_PHASE_ID:
        state["overall_status"] = "completed"
        _set_current(state, phase_id)
    elif approved:
        _set_current(state, phase_id + 1)
    else:
        _set_current(state, phase_id)


def record_event(state: dict, phase_id: int, event: str, details: str | None = None) -> None:
    _phase_entry(state, phase_id)
    _log(state, phase_id, event, "agent", details)


def require_in_progress(state: dict, phase_id: int) -> None:
    status = _phase_entry(state, phase_id)["status"]
    if status != IN_PROGRESS:
        raise GateError(f"Phase {phase_id} must be 'in_progress' (is '{status}'). Run: python -m sdlc start --phase {phase_id}")
