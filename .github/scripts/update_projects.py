#!/usr/bin/env python3
"""Regenerate the projects block in README.md from GitHub repository metadata.

Only the lines between <!-- PROJECTS:START --> and <!-- PROJECTS:END --> are
replaced. The project list and display order come from .github/projects.json.
"""

from __future__ import annotations

import json
import os
import re
import sys
import urllib.error
import urllib.request
from datetime import datetime, timedelta, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
CONFIG = ROOT / ".github" / "projects.json"
API = "https://api.github.com"
START = "<!-- PROJECTS:START -->"
END = "<!-- PROJECTS:END -->"
BEIJING = timezone(timedelta(hours=8))


def github_get(path: str):
    headers = {
        "Accept": "application/vnd.github+json",
        "X-GitHub-Api-Version": "2022-11-28",
        "User-Agent": "profile-projects-updater",
    }
    token = os.environ.get("GITHUB_TOKEN")
    if token:
        headers["Authorization"] = f"Bearer {token}"
    request = urllib.request.Request(API + path, headers=headers)
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return json.loads(response.read().decode("utf-8"))
    except urllib.error.HTTPError as exc:
        detail = exc.read().decode("utf-8", "replace")[:300]
        raise RuntimeError(f"GitHub API {path} -> HTTP {exc.code}: {detail}") from exc


def latest_release(owner: str, repo: str) -> str | None:
    try:
        release = github_get(f"/repos/{owner}/{repo}/releases/latest")
        return release.get("tag_name")
    except RuntimeError as exc:
        if "HTTP 404" in str(exc):
            return None
        raise


def format_date(timestamp: str) -> str:
    return (
        datetime.fromisoformat(timestamp.replace("Z", "+00:00"))
        .astimezone(BEIJING)
        .strftime("%Y-%m-%d")
    )


def render_project(owner: str, name: str) -> str:
    repo = github_get(f"/repos/{owner}/{name}")
    description = " ".join((repo.get("description") or "").split()) or "_暂无简介_"
    meta: list[str] = []
    if repo.get("archived"):
        meta.append("已归档")
    if repo.get("language"):
        meta.append(f"`{repo['language']}`")
    stars = repo.get("stargazers_count") or 0
    if stars:
        meta.append(f"⭐ {stars}")
    release = latest_release(owner, name)
    if release:
        meta.append(f"最新发布 `{release}`")
    if repo.get("pushed_at"):
        meta.append(f"最近更新 {format_date(repo['pushed_at'])}")
    lines = [
        f"### [{repo['name']}]({repo['html_url']})",
        "",
        description,
    ]
    if meta:
        lines += ["", " · ".join(meta)]
    return "\n".join(lines)


def main() -> int:
    config = json.loads(CONFIG.read_text(encoding="utf-8"))
    repos = config.get("repos") or []
    if not repos:
        raise SystemExit("No repositories configured in .github/projects.json")
    owner = os.environ.get("GITHUB_REPOSITORY_OWNER") or config.get("owner")
    if not owner:
        raise SystemExit("Missing repository owner")
    for name in repos:
        if not isinstance(name, str) or not re.fullmatch(r"[A-Za-z0-9_.-]+", name):
            raise SystemExit(f"Invalid repository name: {name!r}")

    generated = [
        START,
        "<!-- 本区块由 GitHub Actions 根据仓库信息自动生成，请勿手动修改；调整列表请编辑 .github/projects.json。 -->",
        "",
    ]
    for repo in repos:
        generated.append(render_project(owner, repo))
        generated.append("")
    generated.append(END)
    block = "\n".join(generated)

    readme = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if len(pattern.findall(readme)) != 1:
        raise SystemExit("README.md must contain exactly one PROJECTS block")
    updated = pattern.sub(lambda _match: block, readme, count=1)
    if updated != readme:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("Updated the projects block in README.md")
    else:
        print("Projects block is already up to date")
    for repo in repos:
        print(f"  - {owner}/{repo}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
