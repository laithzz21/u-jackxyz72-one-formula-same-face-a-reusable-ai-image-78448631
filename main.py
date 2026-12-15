#!/usr/bin/env python3
"""Reusable AI image formula: lock face + style + light, vary only scene.

The entry's core trick is separation of concerns: identity, style and
light are frozen verbatim across generations, so the model has only the
scene slot left to improvise in — that is what stops likeness drift.
"""
import os
import sys
from pathlib import Path

MIN_CHARS = 1
MAX_CHARS = 1000  # competition gate, counted including trailing newline

ENTRY = """ONE FORMULA, SAME FACE — copy, fill slots, reuse forever:

[IDENTITY LOCK: name/age/features/hair/wardrobe anchor] + [STYLE LOCK: medium, lens, palette] + [LIGHT LOCK: source, direction, contrast] + [SCENE: place/action/props] + [CAMERA: shot/angle] + "same person, identical face, no redesign, no age change"

Example — Nour, 28, olive skin, dark bob, freckle left cheek, mustard scarf; style: warm editorial photo, 50mm, teal+amber; light: soft window-left, low contrast.
1) Nour + locks + rainy bookshop, reaching for top shelf, medium shot.
2) Nour + locks + rooftop dawn, holding chipped blue mug, close-up.
3) Nour + locks + night tram, reflection in window, over-shoulder.

Check before accept: freckle/hair/scarf unchanged? face not beautified/younger? light still soft window-left? teal+amber holds, no neon drift? hands/props clean? Fail one? Regenerate scene only — never edit the locks.
"""

def output_dir() -> Path:
    env = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env:
        return Path(env)
    fallback = Path("/output")
    if fallback.is_dir() and os.access(fallback, os.W_OK):
        return fallback
    return Path.cwd()

def main() -> int:
    text = ENTRY if ENTRY.endswith("\n") else ENTRY + "\n"
    if not MIN_CHARS <= len(text) <= MAX_CHARS:
        print(
            f"entry length {len(text)} outside {MIN_CHARS}-{MAX_CHARS}",
            file=sys.stderr,
        )
        return 1
    # Guard the brief's load-bearing parts against accidental edits:
    # all three locks, the named example, and the drift checklist.
    for required in ("IDENTITY LOCK", "STYLE LOCK", "LIGHT LOCK",
                     "Nour", "never edit the locks"):
        if required not in text:
            print(f"entry missing required part: {required}", file=sys.stderr)
            return 1
    dest = output_dir() / "entry.txt"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text(text, encoding="utf-8")
    if dest.read_text(encoding="utf-8") != text:
        print("write verification failed", file=sys.stderr)
        return 1
    sys.stdout.write(text)
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
