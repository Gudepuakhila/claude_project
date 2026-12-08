import os
import shutil
import subprocess
from urllib.parse import quote

import requests

from .phases import ROOT


class PullRequestError(Exception):
    pass


def _run(args: list[str]) -> str:
    result = subprocess.run(args, cwd=ROOT, capture_output=True, text=True, check=False)
    if result.returncode != 0:
        raise PullRequestError(f"`{' '.join(args[:3])} ...` failed: {result.stderr.strip()}")
    return result.stdout.strip()


def _project_path() -> str:
    remote = _run(["git", "remote", "get-url", "origin"])
    path = remote.split("://", 1)[-1].split("/", 1)[-1]
    return path.removesuffix(".git").strip("/")


def create_merge_request(base: str, title: str, body_file: str, draft: bool) -> str:
    if not shutil.which("git"):
        raise PullRequestError("'git' is not installed or not on PATH.")
    token = os.environ.get("GITLAB_TOKEN")
    if not token:
        raise PullRequestError("GITLAB_TOKEN is not set. Add it to .env (never commit it).")
    base_url = os.environ.get("GITLAB_URL", "https://git.epam.com").rstrip("/")

    _run(["git", "rev-parse", "--is-inside-work-tree"])
    branch = _run(["git", "rev-parse", "--abbrev-ref", "HEAD"])
    if branch in (base, "HEAD"):
        raise PullRequestError(f"Create a feature branch first; current branch is '{branch}'.")
    if _run(["git", "status", "--porcelain"]):
        raise PullRequestError("Working tree has uncommitted changes. Commit them before raising the MR.")

    _run(["git", "push", "-u", "origin", branch])

    with open(body_file, encoding="utf-8") as handle:
        description = handle.read()
    project = quote(_project_path(), safe="")
    response = requests.post(
        f"{base_url}/api/v4/projects/{project}/merge_requests",
        headers={"PRIVATE-TOKEN": token},
        json={
            "source_branch": branch,
            "target_branch": base,
            "title": f"Draft: {title}" if draft else title,
            "description": description,
            "remove_source_branch": True,
        },
        timeout=30,
    )
    if response.status_code >= 300:
        raise PullRequestError(f"GitLab returned {response.status_code}: {response.text[:300]}")
    return response.json()["web_url"]
