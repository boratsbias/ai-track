#!/usr/bin/env python3
"""Ensure all index.md pages have Jekyll front matter."""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SKIP = {"_site", "_layouts", "_includes", "_data", "scripts", ".git", ".github", "vendor"}


def title_from_content(text: str) -> str:
    for line in text.splitlines():
        if line.startswith("# "):
            return line[2:].strip()
    return "Page"


def main():
    updated = 0
    for md in ROOT.rglob("index.md"):
        if any(part in SKIP for part in md.parts):
            continue
        text = md.read_text()
        if text.startswith("---"):
            continue
        title = title_from_content(text)
        md.write_text(f"---\ntitle: {title}\nlayout: default\n---\n\n{text}")
        updated += 1
    print(f"Prepared {updated} pages with front matter")


if __name__ == "__main__":
    main()
