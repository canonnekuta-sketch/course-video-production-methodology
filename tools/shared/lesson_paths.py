"""Locate the lesson folder a tool works on.

Resolution order:
  1. the LESSON_DIR environment variable;
  2. the nearest parent of the current working directory that contains teaching/ or production/.
The lesson slug is the folder name (for example 09-risk-based-testing-automate-first), unless LESSON_SLUG is set.
"""
import os
from pathlib import Path


def lesson_dir() -> str:
    env = os.environ.get("LESSON_DIR")
    if env:
        p = Path(env).expanduser().resolve()
        if not p.is_dir():
            raise SystemExit(f"LESSON_DIR is not a folder: {p}")
        return str(p)
    cur = Path.cwd().resolve()
    for cand in [cur, *cur.parents]:
        if (cand / "teaching").is_dir() or (cand / "production").is_dir():
            return str(cand)
        if cand.name in ("production", "storyboard") and cand.parent.is_dir():
            return str(cand.parent)
    raise SystemExit("Set LESSON_DIR to the lesson folder (the one holding teaching/, storyboard/, production/).")


def lesson_slug() -> str:
    return os.environ.get("LESSON_SLUG") or Path(lesson_dir()).name
