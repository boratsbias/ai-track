#!/usr/bin/env python3
"""Sync titles from structure.py into index.md files and parent Subtopics links."""

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from structure import MODULES

ROOT = Path(__file__).resolve().parent.parent


def yaml_quote(s: str) -> str:
    if any(c in s for c in ':"\'&'):
        return f'"{s}"'
    return s


def walk_topics(topics, base_parts, title_map, parent_links):
    for item in topics:
        if len(item) == 2:
            slug, title = item
            children = None
        else:
            slug, title, children = item
        path = "/".join(base_parts + [slug])
        title_map[path] = title
        if children:
            parent_links[path] = [(c[1] if len(c) == 2 else c[1], c[0]) for c in children]
            walk_topics(children, base_parts + [slug], title_map, parent_links)


def build_maps():
    title_map = {}
    parent_links = {}
    for mod in MODULES:
        for sec in mod["sections"]:
            walk_topics(sec["topics"], [mod["slug"], sec["slug"]], title_map, parent_links)
    return title_map, parent_links


def update_page_title(md_path: Path, new_title: str) -> bool:
    text = md_path.read_text(encoding="utf-8")
    original = text
    text = re.sub(r"^title: .+$", f"title: {yaml_quote(new_title)}", text, count=1, flags=re.M)
    text = re.sub(r"^# .+$", f"# {new_title}", text, count=1, flags=re.M)
    text = re.sub(r"(\[Home\][^\n]*·\s)\*\*[^*]+\*\*", rf"\1**{new_title}**", text, count=1)
    if text != original:
        md_path.write_text(text, encoding="utf-8")
        return True
    return False


def update_parent_subtopics(md_path: Path, children: list[tuple[str, str]]) -> bool:
    text = md_path.read_text(encoding="utf-8")
    if "## Subtopics" not in text:
        return False
    original = text
    lines = []
    for title, slug in children:
        lines.append(f"- [{title}](./{slug}/)")
    new_block = "## Subtopics\n\n" + "\n".join(lines) + "\n"
    text = re.sub(r"## Subtopics\n\n(?:- \[[^\]]+\]\([^)]+\)\n?)+", new_block, text)
    if text != original:
        md_path.write_text(text, encoding="utf-8")
        return True
    return False


def main():
    title_map, parent_links = build_maps()
    title_updates = 0
    link_updates = 0

    for rel_path, title in title_map.items():
        md = ROOT / rel_path / "index.md"
        if md.exists() and update_page_title(md, title):
            title_updates += 1

    for rel_path, children in parent_links.items():
        md = ROOT / rel_path / "index.md"
        if md.exists() and update_parent_subtopics(md, children):
            link_updates += 1

    print(f"Updated {title_updates} page titles, {link_updates} parent Subtopics sections")


if __name__ == "__main__":
    main()
