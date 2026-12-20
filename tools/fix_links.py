#!/usr/bin/env python3
"""Rewrite Markdown links/images whose target does not exist relative to the note
into correct relative paths (found by unique file name). Dry run by default; --write applies.
Run from the repository root."""
import os, re, sys
from urllib.parse import quote, unquote

index = {}
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if not d.startswith(".")]
    for f in files:
        index.setdefault(f.lower(), []).append(os.path.join(root, f))

CODE = re.compile(r"(```.*?```|~~~.*?~~~|`[^`\n]*`)", re.S)
LINK = re.compile(r"(!?\[[^\]\n]*\]\()(<[^>\n]+>|[^()\s]*(?:\([^()\s]*\)[^()\s]*)*)((?:\s+\"[^\"\n]*\")?\))")
IMG = re.compile(r'(<img[^>]+src=")([^"]+)(")')
bad = []

def fix(url, note):
    raw = url.strip("<>")
    if re.match(r"^(https?:|mailto:|#|data:)", raw):
        return url
    path, hash_, frag = raw.partition("#")
    path = unquote(path)
    base = os.path.dirname(note)
    if not path or os.path.exists(os.path.normpath(os.path.join(base, path))):
        return url
    hits = index.get(os.path.basename(path).lower(), [])
    if len(hits) != 1:
        bad.append(f"{note}: {raw} ({len(hits)} matches)")
        return url
    new = quote(os.path.relpath(hits[0], base).replace(os.sep, "/"), safe="/()")
    return new + (hash_ + frag if hash_ else "")

def convert(text, note):
    t = LINK.sub(lambda m: m.group(1) + fix(m.group(2), note) + m.group(3), text)
    return IMG.sub(lambda m: m.group(1) + fix(m.group(2), note) + m.group(3), t)

n = 0
for paths in list(index.values()):
    for p in paths:
        if not p.endswith(".md"):
            continue
        old = open(p, encoding="utf-8", newline="").read()
        parts = CODE.split(old)
        parts[::2] = [convert(x, p) for x in parts[::2]]
        new = "".join(parts)
        if new != old:
            n += 1
            if "--write" in sys.argv:
                open(p, "w", encoding="utf-8", newline="").write(new)
print(f"{n} notes {'changed' if '--write' in sys.argv else 'would change'}")
print(f"{len(bad)} links need a manual look:")
print("\n".join(bad))
