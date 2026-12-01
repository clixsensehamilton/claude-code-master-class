#!/usr/bin/env python3
"""Validate master class modules. Usage: check_modules.py [repo_root]. Exit 1 on any error."""
import re, sys
from pathlib import Path

FOLDER = re.compile(r"^\d{2}-[a-z0-9]+(-[a-z0-9]+)*$")
STAMP = re.compile(r"Verified against Claude Code \d+\.\d+\.\d+ on \d{4}-\d{2}-\d{2}")
HEADING = re.compile(r"^#{2,3}\s+(.+?)\s*$")
SEE = re.compile(r"<!--\s*see:\s*(.+?)\s*-->")
FENCE = re.compile(r"^\s*(`{3,}|~{3,})")
FENCE_CLOSE = re.compile(r"\s*(`{3,}|~{3,})\s*")
TITLE = re.compile(r"<!--\s*_class:\s*title\s*-->")
EXERCISE = "### Exercise"
FIELDS = ["Goal:", "Setup:", "Do:", "Done when:", "Stretch:", "If stuck:"]
REQUIRED = ["README.md", "exercises.md", "slides.md"]

def fence_scan(text):
    """Return ([(line, inside_fence)], unclosed_line); fence delimiter lines count as inside.
    A fence closes only on a bare run of the same marker character (no info string),
    at least as long as the opener. unclosed_line is the 1-based line of a fence never
    closed, else None.
    """
    pairs, opener, opened_at = [], None, None
    for n, line in enumerate(text.splitlines(), 1):
        if opener is None:
            m = FENCE.match(line)
            if m:
                opener, opened_at = m.group(1), n
            pairs.append((line, opener is not None))
        else:
            m = FENCE_CLOSE.fullmatch(line)
            if m and m.group(1)[0] == opener[0] and len(m.group(1)) >= len(opener):
                opener = None
            pairs.append((line, True))
    return pairs, (opened_at if opener is not None else None)

def lines_with_fence_flag(text):
    return fence_scan(text)[0]

def headings_of(text):
    return {m.group(1) for line, fenced in lines_with_fence_flag(text)
            if not fenced and (m := HEADING.match(line))}

def slides_of(text):
    parts, cur = [], []
    for line, fenced in lines_with_fence_flag(text):
        if not fenced and line.rstrip() == "---":
            parts.append("\n".join(cur))
            cur = []
        else:
            cur.append(line)
    parts.append("\n".join(cur))
    if text.startswith("---"):  # parts[0] is empty, parts[1] is the front matter
        parts = parts[2:]
    return [p for p in parts if p.strip()]

def exercise_blocks(text):
    """Split on unfenced '### Exercise' lines; text before the first one is dropped."""
    blocks, cur = [], None
    for line, fenced in lines_with_fence_flag(text):
        if not fenced and line.startswith(EXERCISE):
            cur = [line]
            blocks.append(cur)
        elif cur is not None:
            cur.append(line)
    return ["\n".join(b) for b in blocks]

def check_module(m):
    errs, name = [], m.name
    if not FOLDER.match(name):
        errs.append(f"{name}: bad folder name (want NN-kebab-slug)")
    missing = [f for f in REQUIRED if not (m / f).is_file()]
    errs += [f"{name}: missing {f}" for f in missing]
    if missing:
        return errs
    texts = {f: (m / f).read_text() for f in REQUIRED}
    for f, body in texts.items():
        unclosed = fence_scan(body)[1]
        if unclosed:
            errs.append(f"{name}: {f}: code fence opened at line {unclosed} is never closed")
    readme = texts["README.md"]
    if not STAMP.search(readme):
        errs.append(f"{name}: README.md has no version stamp 'Verified against Claude Code x.y.z on YYYY-MM-DD'")
    headings = headings_of(readme)
    for i, s in enumerate(slides_of(texts["slides.md"]), 1):
        if TITLE.search(s):
            continue
        see = SEE.search(s)
        if not see:
            errs.append(f"{name}: slide {i} has no '<!-- see: <README heading> -->' note")
        elif see.group(1) not in headings:
            errs.append(f"{name}: slide {i} points to missing README heading '{see.group(1)}' (must match a ## or ### heading exactly)")
    ex = texts["exercises.md"]
    for block in exercise_blocks(ex):
        title = block.splitlines()[0]
        for f in FIELDS:
            if not re.search(rf"^\**{re.escape(f)}", block, re.M):
                errs.append(f"{name}: '{title}' missing field {f}")
    return errs

def check(root):
    modules = Path(root) / "modules"
    if not modules.is_dir():
        return []
    return [e for m in sorted(p for p in modules.iterdir() if p.is_dir()) for e in check_module(m)]

if __name__ == "__main__":
    errors = check(Path(sys.argv[1] if len(sys.argv) > 1 else "."))
    for e in errors:
        print("FAIL", e)
    print("OK" if not errors else f"{len(errors)} error(s)")
    sys.exit(1 if errors else 0)
