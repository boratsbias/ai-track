#!/usr/bin/env python3
"""Scaffold module/section/topic folders and index.md pages (non-destructive by default)."""

import argparse
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from structure import MODULES

ROOT = Path(__file__).resolve().parent.parent
PLACEHOLDER = "<!-- Add your notes here -->"

OLD_DIRS = [
    "01-foundations", "02-fine-tuning", "03-multimodal", "04-embeddings",
    "05-rag", "06-langchain", "07-agents", "08-prompt-engineering",
    "09-projects", "10-interview-prep", "11-reference",
]


def rel_url(*parts: str) -> str:
    return "/" + "/".join(parts) + "/"


def yaml_quote(s: str) -> str:
    if any(c in s for c in ':"\'&') or s.startswith("#"):
        return f'"{s.replace(chr(34), chr(92) + chr(34))}"'
    return s


def breadcrumb(module, section=None, topic_title=None) -> str:
    mod_label = f"Module {module['num']:02d}"
    crumbs = [f"[Home](/)", f"[{mod_label}]({rel_url(module['slug'])})"]
    if section:
        crumbs.append(f"[{section['title']}]({rel_url(module['slug'], section['slug'])})")
    if topic_title:
        crumbs.append(f"**{topic_title}**")
    return " · ".join(crumbs)


def topic_page(title: str, crumbs: str, child_links: list[tuple[str, str]] | None = None) -> str:
    children_block = ""
    if child_links:
        lines = "\n".join(f"- [{t}]({u})" for t, u in child_links)
        children_block = f"\n## Subtopics\n\n{lines}\n"
    return f"""---
title: {yaml_quote(title)}
layout: default
---

# {title}

{crumbs}

---

## Overview

{PLACEHOLDER}

## Key Concepts

{PLACEHOLDER}
{children_block}
"""


def section_page(module, section, topic_links: list[tuple[str, str]]) -> str:
    lines = "\n".join(f"- [{t}]({u})" for t, u in topic_links)
    return f"""---
title: {yaml_quote(section['title'])}
layout: default
---

# {section['title']}

{breadcrumb(module, section)}

---

## Topics

{lines}
"""


def module_page(module, section_links: list[tuple[str, str]]) -> str:
    lines = "\n".join(f"- [{t}]({u})" for t, u in section_links)
    header = f"Module {module['num']:02d}: {module['title']}"
    return f"""---
title: {yaml_quote(f"Module {module['num']:02d}: {module['title']}")}
layout: default
---

# {header}

[Home](/) · **Module {module['num']:02d}**

---

## Sections

{lines}
"""


def should_write(path: Path, force: bool) -> bool:
    if not path.exists():
        return True
    if force:
        return True
    content = path.read_text(encoding="utf-8")
    if PLACEHOLDER in content:
        return True
    return False


def write_if_needed(path: Path, content: str, force: bool, stats: dict):
    if should_write(path, force):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(content, encoding="utf-8")
        stats["written"] += 1
    else:
        stats["skipped"] += 1


def _write_topic_tree(module, section, slug, title, children, parent_dir: Path, force: bool, stats: dict):
    topic_dir = parent_dir / slug
    topic_dir.mkdir(parents=True, exist_ok=True)

    child_links = []
    if children:
        for child in children:
            if len(child) == 2:
                cslug, ctitle = child
                cchildren = None
            else:
                cslug, ctitle, cchildren = child
            child_links.append((ctitle, f"./{cslug}/"))
            _write_topic_tree(module, section, cslug, ctitle, cchildren, topic_dir, force, stats)

    write_if_needed(
        topic_dir / "index.md",
        topic_page(title, breadcrumb(module, section, title), child_links or None),
        force,
        stats,
    )


def scaffold(force: bool = False):
    stats = {"written": 0, "skipped": 0}

    if force:
        for old in OLD_DIRS:
            old_path = ROOT / old
            if old_path.exists():
                shutil.rmtree(old_path)

    root_links = []
    for module in MODULES:
        mod_dir = ROOT / module["slug"]
        mod_dir.mkdir(parents=True, exist_ok=True)
        root_links.append((
            f"Module {module['num']:02d}: {module['title']}",
            f"./{module['slug']}/",
        ))

        section_links = []
        for section in module["sections"]:
            sec_dir = mod_dir / section["slug"]
            sec_dir.mkdir(parents=True, exist_ok=True)
            section_links.append((section["title"], f"./{section['slug']}/"))

            topic_links = []
            for item in section["topics"]:
                if len(item) == 2:
                    slug, title = item
                    children = None
                else:
                    slug, title, children = item
                topic_links.append((title, f"./{slug}/"))
                _write_topic_tree(module, section, slug, title, children, sec_dir, force, stats)

            write_if_needed(
                sec_dir / "index.md",
                section_page(module, section, topic_links),
                force,
                stats,
            )

        write_if_needed(
            mod_dir / "index.md",
            module_page(module, section_links),
            force,
            stats,
        )

    print(f"Scaffold complete: {stats['written']} written, {stats['skipped']} skipped (existing content preserved)")
    if stats["skipped"] and not force:
        print("Use --force to overwrite existing pages with content.")


def main():
    parser = argparse.ArgumentParser(description="Scaffold knowledge base pages from structure.py")
    parser.add_argument(
        "--force",
        action="store_true",
        help="Overwrite existing pages (destructive - will replace filled notes with placeholders)",
    )
    args = parser.parse_args()
    if args.force:
        print("WARNING: --force will overwrite existing page content with placeholders.")
    scaffold(force=args.force)


if __name__ == "__main__":
    main()
