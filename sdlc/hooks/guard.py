"""PreToolUse hook: forces human confirmation for approval/PR commands and protects the status file."""
import json
import re
import sys

HUMAN_GATED = re.compile(
    r"sdlc\s+(approve|reject|create-pr)\b|git\s+push\b|gh\s+pr\s+(create|merge)\b", re.IGNORECASE
)
STATUS_FILE = re.compile(r"sdlc-status\.json", re.IGNORECASE)
EDIT_TOOL_HINTS = ("edit", "create_file", "replace", "write")


def decide(payload: dict) -> dict | None:
    tool_name = str(payload.get("tool_name", "")).lower()
    tool_input = json.dumps(payload.get("tool_input", {}))

    if any(hint in tool_name for hint in EDIT_TOOL_HINTS) and STATUS_FILE.search(tool_input):
        return {
            "permissionDecision": "deny",
            "permissionDecisionReason": "sdlc-status.json is managed by `python -m sdlc`; do not edit it directly.",
        }
    if HUMAN_GATED.search(tool_input):
        return {
            "permissionDecision": "ask",
            "permissionDecisionReason": "Human approval gate: a person must confirm this phase decision / PR action.",
        }
    return None


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except json.JSONDecodeError:
        return 0
    decision = decide(payload)
    if decision:
        print(json.dumps({"hookSpecificOutput": {"hookEventName": "PreToolUse", **decision}}))
    return 0


if __name__ == "__main__":
    sys.exit(main())
