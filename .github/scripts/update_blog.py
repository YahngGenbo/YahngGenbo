#!/usr/bin/env python3
"""Sync the recent-posts block in README.md from the blog's Hexo search index.

The blog currently exposes no RSS/Atom feed, but its generated search.xml has
the title, link, tags and categories of every post. Only the lines between
<!-- BLOG:START --> and <!-- BLOG:END --> are replaced.
"""

from __future__ import annotations

import json
import re
import sys
import urllib.error
import urllib.request
import xml.etree.ElementTree as ET
from pathlib import Path
from urllib.parse import urljoin, urlsplit

ROOT = Path(__file__).resolve().parents[2]
README = ROOT / "README.md"
CONFIG = ROOT / ".github" / "blog.json"
START = "<!-- BLOG:START -->"
END = "<!-- BLOG:END -->"


def clean(text: str | None) -> str:
    return re.sub(r"\s+", " ", text or "").strip()


def escape_link_text(text: str) -> str:
    return re.sub(r"([\\\[\]])", r"\\\1", text)


def fetch(url: str) -> bytes:
    request = urllib.request.Request(
        url,
        headers={
            "User-Agent": "profile-blog-updater",
            "Accept": "application/xml,text/xml,*/*",
            "Cache-Control": "no-cache",
        },
    )
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return response.read()
    except (urllib.error.URLError, TimeoutError) as exc:
        raise SystemExit(f"Failed to fetch {url}: {exc}") from exc


def parse_posts(xml_bytes: bytes, source_url: str) -> list[dict[str, str | int]]:
    try:
        root = ET.fromstring(xml_bytes)
    except ET.ParseError as exc:
        raise SystemExit(f"Invalid XML from {source_url}: {exc}") from exc

    posts: list[dict[str, str | int]] = []
    for order, entry in enumerate(root.findall("entry")):
        title = clean(entry.findtext("title"))
        link_element = entry.find("link")
        href = ""
        if link_element is not None:
            href = clean(link_element.get("href"))
        href = href or clean(entry.findtext("url"))
        if not title or not href:
            continue

        url = urljoin(source_url, href)
        match = re.search(r"/(\d{4})/(\d{2})/(\d{2})(?:/|$)", urlsplit(url).path)
        if not match:
            continue
        date = f"{match.group(1)}-{match.group(2)}-{match.group(3)}"
        tags = [clean(node.text) for node in entry.findall("tags/tag") if clean(node.text)]
        categories = [
            clean(node.text)
            for node in entry.findall("categories/category")
            if clean(node.text)
        ]
        label = categories[0] if categories else (tags[0] if tags else "")
        posts.append(
            {
                "title": title,
                "url": url,
                "date": date,
                "label": label,
                "order": order,
            }
        )

    # Newest first; for posts on the same day keep the blog index order.
    posts.sort(key=lambda post: (post["date"], -int(post["order"])), reverse=True)
    return posts


def main() -> int:
    try:
        config = json.loads(CONFIG.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"Cannot read {CONFIG}: {exc}") from exc

    source = str(config.get("source") or "")
    if urlsplit(source).scheme != "https":
        raise SystemExit("blog.json source must be an https URL")
    try:
        max_posts = int(config.get("max_posts", 4))
    except (TypeError, ValueError) as exc:
        raise SystemExit("blog.json max_posts must be an integer") from exc
    if not 1 <= max_posts <= 10:
        raise SystemExit("blog.json max_posts must be between 1 and 10")

    posts = parse_posts(fetch(source), source)
    if not posts:
        raise SystemExit(f"No dated posts found in {source}")

    generated = [
        START,
        "<!-- 本区块由 GitHub Actions 从博客搜索索引自动同步，请勿手动修改；发布新文章后会自动更新。 -->",
        "",
        f"共 **{len(posts)} 篇**笔记 · 最近更新 **{posts[0]['date']}**",
        "",
    ]
    for post in posts[:max_posts]:
        meta = [f"`{post['date']}`"]
        if post["label"]:
            meta.append(str(post["label"]))
        title = escape_link_text(str(post["title"]))
        generated.append(f"- {' · '.join(meta)} · [{title}]({post['url']})")
    generated.append(END)
    block = "\n".join(generated)

    readme = README.read_text(encoding="utf-8")
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.DOTALL)
    if len(pattern.findall(readme)) != 1:
        raise SystemExit("README.md must contain exactly one BLOG block")
    updated = pattern.sub(lambda _match: block, readme, count=1)
    if updated != readme:
        README.write_text(updated, encoding="utf-8", newline="\n")
        print("Updated the recent-posts block in README.md")
    else:
        print("Recent-posts block is already up to date")
    print(f"  source: {source}")
    print(f"  posts found: {len(posts)}; shown: {min(max_posts, len(posts))}")
    for post in posts[:max_posts]:
        print(f"  - {post['date']} | {post['label']} | {post['title']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
