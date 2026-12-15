#!/usr/bin/env python3
"""Add the "superseded rules" notices to the copied skills in this repository.

The owner's playbook (methodology/playbook) wins over the older Course Development skills. Each copied
skill that conflicts with the playbook carries a short notice naming the superseded rules. The notice
texts live in tools/skill-notices/<skill>.md, so a sync that recopies the skills from the studio box
can put them back.

Usage:
  python3 tools/apply_skill_notices.py [SKILLS_DIR]

SKILLS_DIR defaults to the skills/ folder of this repository. tools/sync_from_studio.sh passes
.sync-incoming/skills so the incoming copy gets the same notices before the diff.

The notice is inserted right after the YAML frontmatter (so the frontmatter still parses), between
marker lines. Running the script again replaces an existing notice, so it is safe to repeat.
"""
import pathlib
import sys

START = "<!-- SUPERSEDED-NOTICE:START (managed by tools/apply_skill_notices.py) -->"
END = "<!-- SUPERSEDED-NOTICE:END -->"
HERE = pathlib.Path(__file__).resolve().parent
NOTICES = HERE / "skill-notices"


def split_frontmatter(text):
    lines = text.split("\n")
    if lines and lines[0].strip() == "---":
        for i in range(1, len(lines)):
            if lines[i].strip() == "---":
                return "\n".join(lines[: i + 1]) + "\n", "\n".join(lines[i + 1 :])
    return "", text


def apply(skills_dir):
    changed = []
    for notice in sorted(NOTICES.glob("*.md")):
        target = skills_dir / notice.stem / "SKILL.md"
        if not target.exists():
            print("missing", target)
            continue
        text = target.read_text(encoding="utf-8")
        fm, body = split_frontmatter(text)
        if START in body and END in body:
            a = body.index(START)
            b = body.index(END, a) + len(END)
            before, after = body[:a], body[b:]
            had_blank = before == "" or "\n\n" in before
        else:
            after = body
            had_blank = body.startswith("\n")
        rest = after.lstrip("\n")
        lead = "\n" if had_blank else ""
        block = (lead + "\n" + START + "\n" + notice.read_text(encoding="utf-8").rstrip("\n")
                 + "\n" + END + "\n\n")
        new = fm + block + rest
        if new != text:
            target.write_text(new, encoding="utf-8")
            changed.append(str(target))
    return changed


if __name__ == "__main__":
    root = pathlib.Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "skills"
    for c in apply(root):
        print("notice applied:", c)
