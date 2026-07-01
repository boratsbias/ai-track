#!/usr/bin/env python3
"""Regenerate _data/navigation.yml from scripts/structure.py."""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from structure import MODULES

ROOT = Path(__file__).resolve().parent.parent


def yaml_quote(s: str) -> str:
    if any(c in s for c in ":{}[]&*#?|-<>=!%@\\'\"\\"):
        return f'"{s}"'
    return s


def emit_topic(lines, slug, title, children, indent, url_prefix):
    lines.append(f"{indent}- title: {yaml_quote(title)}")
    lines.append(f"{indent}  url: {url_prefix}{slug}/")
    if children:
        lines.append(f"{indent}  children:")
        for child in children:
            if len(child) == 2:
                cslug, ctitle = child
                cchildren = None
            else:
                cslug, ctitle, cchildren = child
            emit_topic(lines, cslug, ctitle, cchildren, indent + "  ", f"{url_prefix}{slug}/")


def main():
    lines = []
    for module in MODULES:
        mod_title = f"Module {module['num']:02d}: {module['title']}"
        lines.append(f"- title: {yaml_quote(mod_title)}")
        lines.append(f"  url: /{module['slug']}/")
        lines.append("  sections:")
        for section in module["sections"]:
            lines.append(f"  - title: {yaml_quote(section['title'])}")
            lines.append(f"    url: /{module['slug']}/{section['slug']}/")
            lines.append("    topics:")
            for item in section["topics"]:
                if len(item) == 2:
                    slug, title = item
                    children = None
                else:
                    slug, title, children = item
                emit_topic(lines, slug, title, children, "    ", f"/{module['slug']}/{section['slug']}/")

    out = ROOT / "_data" / "navigation.yml"
    out.write_text("\n".join(lines) + "\n")
    print(f"Wrote {out}")


if __name__ == "__main__":
    main()
