#!/usr/bin/env python3
"""Move each image into an img/ folder beside the note that embeds it.
Dry run by default; --write applies. Run from the repo root, BEFORE convert_links.py."""
import os, re, sys
from urllib.parse import unquote

notes, images = [], {}
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    for f in files:
        p = os.path.join(root, f)
        if f.lower().endswith(".md"):
            notes.append(p)
        elif f.lower().endswith((".png", ".jpg", ".jpeg", ".gif", ".svg", ".webp")):
            images[f] = p

users, markdown = {}, set()
for n in notes:
    with open(n, encoding="utf-8") as fh:
        text = fh.read()
    for name in re.findall(r"!\[\[([^\]|#\n]+)", text):
        users.setdefault(os.path.basename(name.strip()), set()).add(os.path.dirname(n))
    for url in re.findall(r"!\[[^\]\n]*\]\(([^)\n]+)\)|<img[^>]+src=\"([^\"]+)\"", text):
        markdown.add(os.path.basename(unquote(url[0] or url[1])))

for name, path in sorted(images.items()):
    folders = users.get(name, set())
    if len(folders) != 1 or name in markdown:
        why = "path link" if name in markdown else "unused" if not folders else "shared"
        print(f"left ({why}): {path}")
        continue
    target = os.path.join(folders.pop(), "img", name)
    if target == path or os.path.exists(target):
        continue
    print(f"{path} -> {target}")
    if "--write" in sys.argv:
        os.makedirs(os.path.dirname(target), exist_ok=True)
        os.rename(path, target)
