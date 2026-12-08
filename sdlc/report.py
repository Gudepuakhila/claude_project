import os
from html import escape

from .phases import ARTIFACTS_DIR, LAST_PHASE_ID, REPORT_FILE, ROOT

PREVIEW_SUFFIXES = {".md", ".json", ".txt", ".csv"}
MAX_PREVIEW_BYTES = 200_000

STATUS_COLOURS = {
    "not_started": "#9e9e9e",
    "in_progress": "#1e88e5",
    "awaiting_approval": "#fb8c00",
    "approved": "#43a047",
    "changes_requested": "#e53935",
    "completed": "#43a047",
    "pending": "#fb8c00",
    "rejected": "#e53935",
    "not_requested": "#9e9e9e",
}


def _badge(status: str | None) -> str:
    status = status or "not_requested"
    colour = STATUS_COLOURS.get(status, "#607d8b")
    return f'<span class="badge" style="background:{colour}">{escape(status.replace("_", " "))}</span>'


def _artifact_html(artifact: str) -> str:
    path = ROOT / artifact
    href = escape(os.path.relpath(path, ARTIFACTS_DIR).replace(os.sep, "/"))
    link = f'<a href="{href}">{escape(artifact)}</a>'
    if not path.is_file() or path.suffix.lower() not in PREVIEW_SUFFIXES:
        return f"<li>{link}</li>"
    content = path.read_bytes()[:MAX_PREVIEW_BYTES].decode("utf-8", errors="replace")
    return f"<li>{link}<details><summary>preview</summary><pre>{escape(content)}</pre></details></li>"


def render_report(state: dict) -> str:
    phases = state["phases"]
    approved = sum(1 for p in phases if p["status"] == "approved")
    progress = round(100 * approved / len(phases))
    story = state["story"]
    current = state["current_phase"]

    phase_rows = []
    for p in phases:
        a = p["approval"]
        artifacts = "".join(_artifact_html(x) for x in p["artifacts"]) or "<li>-</li>"
        phase_rows.append(
            "<tr>"
            f"<td>{p['id']}</td>"
            f"<td><strong>{escape(p['name'])}</strong><div class='muted'>{escape(p['description'])}</div></td>"
            f"<td>{_badge(p['status'])}</td>"
            f"<td>{_badge(a['status'])}<div class='muted'>{escape(a['approver'] or '')}"
            f"{' @ ' + escape(a['decided_at']) if a['decided_at'] else ''}</div>"
            f"<div>{escape(a['comments'] or '')}</div></td>"
            f"<td class='muted'>{escape(p['started_at'] or '-')}<br>{escape(p['completed_at'] or '-')}</td>"
            f"<td><ul>{artifacts}</ul></td>"
            "</tr>"
        )

    history_rows = "".join(
        f"<tr><td>{escape(h['timestamp'])}</td><td>{h['phase']}</td><td>{escape(h['event'])}</td>"
        f"<td>{escape(h['by'])}</td><td>{escape(h['details'] or '')}</td></tr>"
        for h in reversed(state["history"])
    )

    story_link = (
        f'<a href="{escape(story["url"])}">{escape(story["key"])}</a>'
        if story.get("url", "") and story["url"].startswith("https://") else escape(story["key"])
    )

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta http-equiv="Content-Security-Policy" content="default-src 'none'; style-src 'unsafe-inline';">
<title>SDLC Report - {escape(story['key'])}</title>
<style>
 body {{ font-family: Segoe UI, Arial, sans-serif; margin: 24px; color: #222; }}
 h1 {{ margin-bottom: 4px; }}
 .muted {{ color: #666; font-size: 12px; }}
 .badge {{ color: #fff; padding: 2px 8px; border-radius: 10px; font-size: 12px; white-space: nowrap; }}
 .cards {{ display: flex; gap: 16px; margin: 16px 0; flex-wrap: wrap; }}
 .card {{ border: 1px solid #ddd; border-radius: 8px; padding: 12px 16px; min-width: 180px; }}
 .bar {{ background: #eee; border-radius: 8px; height: 16px; width: 100%; }}
 .bar > div {{ background: #43a047; height: 16px; border-radius: 8px; width: {progress}%; }}
 table {{ border-collapse: collapse; width: 100%; margin-top: 12px; }}
 th, td {{ border: 1px solid #ddd; padding: 8px; vertical-align: top; text-align: left; }}
 th {{ background: #f5f5f5; }}
 ul {{ margin: 0; padding-left: 16px; }}
 pre {{ white-space: pre-wrap; background: #fafafa; border: 1px solid #eee; padding: 8px; max-height: 400px; overflow: auto; }}
</style>
</head>
<body>
<h1>Agentic SDLC Pipeline Report</h1>
<div class="muted">Story {story_link} - {escape(story.get('summary') or '')}</div>
<div class="cards">
 <div class="card"><div class="muted">Overall status</div>{_badge(state['overall_status'])}</div>
 <div class="card"><div class="muted">Current phase</div><strong>{current['id']} / {LAST_PHASE_ID} - {escape(current['name'])}</strong><br>{_badge(current['status'])}</div>
 <div class="card"><div class="muted">Phases approved</div><strong>{approved} / {len(phases)}</strong></div>
 <div class="card"><div class="muted">Last updated (UTC)</div>{escape(state['updated_at'])}</div>
</div>
<div class="bar"><div></div></div>
<h2>Phases</h2>
<table>
<tr><th>#</th><th>Phase</th><th>Status</th><th>Human approval</th><th>Started / Completed</th><th>Artifacts</th></tr>
{''.join(phase_rows)}
</table>
<h2>Audit trail</h2>
<table>
<tr><th>Timestamp (UTC)</th><th>Phase</th><th>Event</th><th>By</th><th>Details</th></tr>
{history_rows}
</table>
</body>
</html>
"""


def write_report(state: dict) -> None:
    REPORT_FILE.parent.mkdir(parents=True, exist_ok=True)
    REPORT_FILE.write_text(render_report(state), encoding="utf-8")
