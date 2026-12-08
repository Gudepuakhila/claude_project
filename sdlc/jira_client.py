import html
import json
import os
import re
import zipfile
from pathlib import Path
from urllib.parse import urlparse

import requests

ISSUE_KEY_PATTERN = re.compile(r"^[A-Z][A-Z0-9_]+-\d+$")
REQUEST_TIMEOUT_SECONDS = 30


class JiraError(Exception):
    pass


def validate_issue_key(key: str) -> str:
    key = key.strip().upper()
    if not ISSUE_KEY_PATTERN.match(key):
        raise JiraError(f"Invalid Jira issue key '{key}'. Expected format like PROJ-123.")
    return key


def _adf_to_text(node) -> str:
    """Flatten Atlassian Document Format (Jira Cloud v3) into readable markdown-ish text."""
    if node is None:
        return ""
    if isinstance(node, str):
        return node
    if isinstance(node, list):
        return "".join(_adf_to_text(n) for n in node)

    node_type = node.get("type")
    children = _adf_to_text(node.get("content", []))
    if node_type == "text":
        return node.get("text", "")
    if node_type == "hardBreak":
        return "\n"
    if node_type == "heading":
        level = node.get("attrs", {}).get("level", 2)
        return f"\n{'#' * level} {children}\n"
    if node_type == "listItem":
        return f"- {children.strip()}\n"
    if node_type in ("paragraph", "bulletList", "orderedList", "codeBlock", "blockquote"):
        return f"{children}\n"
    return children


def _config() -> dict:
    base_url = (os.getenv("JIRA_URL") or os.getenv("JIRA_BASE_URL") or "").rstrip("/")
    if not base_url:
        raise JiraError("JIRA_URL is not set. Copy .env.example to .env and fill in Jira settings.")
    if urlparse(base_url).scheme != "https":
        raise JiraError("JIRA_URL must use https.")
    return {
        "base_url": base_url,
        "email": os.getenv("JIRA_EMAIL"),
        "api_token": os.getenv("JIRA_API_TOKEN"),
        "pat": os.getenv("JIRA_PAT"),
        "ac_field": os.getenv("JIRA_ACCEPTANCE_CRITERIA_FIELD", "").strip(),
    }


def fetch_issue(key: str) -> dict:
    key = validate_issue_key(key)
    cfg = _config()
    session = requests.Session()
    session.headers["Accept"] = "application/json"

    if cfg["email"] and cfg["api_token"]:
        session.auth = (cfg["email"], cfg["api_token"])
    elif cfg["pat"]:
        session.headers["Authorization"] = f"Bearer {cfg['pat']}"
    else:
        raise JiraError("Set JIRA_EMAIL + JIRA_API_TOKEN (Cloud) or JIRA_PAT (Server/DC) in .env.")

    fields = ["summary", "description", "issuetype", "status", "priority", "labels",
              "assignee", "reporter", "components", "fixVersions"]
    if cfg["ac_field"]:
        fields.append(cfg["ac_field"])

    url = f"{cfg['base_url']}/rest/api/2/issue/{key}"
    try:
        response = session.get(url, params={"fields": ",".join(fields)}, timeout=REQUEST_TIMEOUT_SECONDS)
    except requests.RequestException as exc:
        raise JiraError(f"Could not reach Jira: {exc.__class__.__name__}") from exc

    if response.status_code == 401:
        raise JiraError("Jira authentication failed (401). Check credentials in .env.")
    if response.status_code == 403:
        raise JiraError("No permission to view this issue (403).")
    if response.status_code == 404:
        raise JiraError(f"Issue {key} not found (404).")
    if not response.ok:
        raise JiraError(f"Jira returned HTTP {response.status_code}.")

    data = response.json()
    f = data.get("fields", {})

    def name_of(obj):
        return (obj or {}).get("displayName") or (obj or {}).get("name")

    return {
        "key": data.get("key", key),
        "url": f"{cfg['base_url']}/browse/{key}",
        "summary": f.get("summary") or "Not Found",
        "issue_type": name_of(f.get("issuetype")),
        "status": name_of(f.get("status")),
        "priority": name_of(f.get("priority")),
        "labels": f.get("labels") or [],
        "components": [c.get("name") for c in f.get("components") or []],
        "fix_versions": [v.get("name") for v in f.get("fixVersions") or []],
        "assignee": name_of(f.get("assignee")),
        "reporter": name_of(f.get("reporter")),
        "description": _adf_to_text(f.get("description")).strip() or "Not Found",
        "acceptance_criteria": _adf_to_text(f.get(cfg["ac_field"])).strip() if cfg["ac_field"] else "Not Found",
        "source": "jira",
    }


def load_story_from_file(path: Path, key: str) -> dict:
    """Fallback when Jira is unreachable: read the story from .json, .md, .txt or .docx."""
    key = validate_issue_key(key)
    if not path.is_file():
        raise JiraError(f"Story file not found: {path}")

    suffix = path.suffix.lower()
    if suffix == ".json":
        story = json.loads(path.read_text(encoding="utf-8"))
        story.setdefault("key", key)
        story.setdefault("source", f"file:{path.name}")
        return story
    if suffix == ".docx":
        with zipfile.ZipFile(path) as docx:
            xml = docx.read("word/document.xml").decode("utf-8")
        text = html.unescape(re.sub(r"<[^>]+>", "", xml.replace("</w:p>", "\n")))
    elif suffix in (".md", ".txt"):
        text = path.read_text(encoding="utf-8")
    else:
        raise JiraError("Supported story files: .json, .md, .txt, .docx")

    lines = [ln.strip() for ln in text.splitlines() if ln.strip()]
    return {
        "key": key,
        "url": None,
        "summary": lines[0] if lines else "Not Found",
        "description": "\n".join(lines[1:]) or "Not Found",
        "acceptance_criteria": "Not Found",
        "source": f"file:{path.name}",
    }


def story_to_markdown(story: dict) -> str:
    def fmt(value):
        if isinstance(value, list):
            return ", ".join(value) if value else "Not Found"
        return value or "Not Found"

    meta_rows = "\n".join(
        f"| {label} | {fmt(story.get(field))} |"
        for label, field in (
            ("Key", "key"), ("Type", "issue_type"), ("Status", "status"), ("Priority", "priority"),
            ("Assignee", "assignee"), ("Reporter", "reporter"), ("Labels", "labels"),
            ("Components", "components"), ("Fix Versions", "fix_versions"),
            ("Link", "url"), ("Source", "source"),
        )
    )
    return (
        f"# Phase 0 - Jira User Story: {story.get('key')}\n\n"
        f"## Summary\n\n{fmt(story.get('summary'))}\n\n"
        f"## Metadata\n\n| Field | Value |\n|---|---|\n{meta_rows}\n\n"
        f"## Description\n\n{fmt(story.get('description'))}\n\n"
        f"## Acceptance Criteria\n\n{fmt(story.get('acceptance_criteria'))}\n"
    )
