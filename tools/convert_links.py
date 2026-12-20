#!/usr/bin/env python3
"""Convert Obsidian wikilinks to Markdown links. Dry run by default; --write applies.
Run from the repository root. Code blocks and inline code are left untouched."""
import os, re, sys
from urllib.parse import quote

index = {}
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    for f in files:
        key = f[:-3] if f.endswith(".md") else f
        index.setdefault(key.lower(), []).append(os.path.join(root, f))

CODE = re.compile(r"(```.*?```|~~~.*?~~~|`[^`\n]*`)", re.S)
LINK = re.compile(r"(!?)\[\[([^\]|#\n]*)(#[^\]|\n]*)?(?:\|([^\]\n]*))?\]\]")

def convert(text, note):
    def repl(m):
        bang, name, anchor, alias = m.groups()
        hits = index.get(os.path.basename(name.strip()).lower(), [])
        # Skip same-note anchors, missing or ambiguous targets, and note embeds
        if len(hits) != 1 or (bang and hits[0].endswith(".md")) or (anchor and "^" in anchor):
            print(f"  review: {note}: {m.group(0)}")
            return m.group(0)
        url = quote(os.path.relpath(hits[0], os.path.dirname(note)).replace(os.sep, "/"))
        if anchor:
            url += "#" + quote(anchor[1:].lower().replace(" ", "-"))
        label = alias or name
        if bang and (not alias or alias.isdigit()):
            label = os.path.splitext(os.path.basename(name))[0]
        return f"{bang}[{label}]({url})"
    parts = CODE.split(text)
    parts[::2] = [LINK.sub(repl, p) for p in parts[::2]]
    return "".join(parts)

for paths in list(index.values()):
    for p in paths:
        if not p.endswith(".md"):
            continue
        with open(p, encoding="utf-8", newline="") as f:
            old = f.read()
        new = convert(old, p)
        if new != old:
            print("changed:", p)
            if "--write" in sys.argv:
                with open(p, "w", encoding="utf-8", newline="") as f:
                    f.write(new)
