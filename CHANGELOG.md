# Changelog

## 2026-12-16: first import
- Created the repository from the studio sources as they stood after Mobile QE lessons 4 to 9 were produced
  and uploaded to Drive.
- Added AGENT_START.md, README.md, methodology docs (house style, narration rules, storyboard gate, QC gates,
  privacy, emulator capture, packaging), skills, tools, templates, and lesson 09 as the worked example.
- Tools were parameterised (LESSON_DIR, LESSON_SLUG, command arguments) and the Fish key loader was replaced by an
  environment-variable template.
- Privacy edits: PC and machine names replaced by placeholders; private user names removed from scanner patterns
  and replaced by the PRIVACY_NAMES setting; host names in the v6 skill replaced by "recording host".
- Added tools/sync_from_studio.sh and SYNC.md.

## 2026-12-16: superseded-rules notices on the copied skills
- Owner decision: keep the older rules in the repository, but mark them clearly as superseded by the playbook.
- Added a "Superseded rules notice" after the YAML frontmatter of each copied SKILL.md: faceless-course-video,
  storyboard-gate, instructor-narration, doodle-hand-whiteboard and technical-tutorial-production. Each notice
  names the superseded rules, what replaces them, and says that methodology/playbook wins.
- Stated the precedence plainly in README.md, AGENT_START.md and skills/README.md.
- Added tools/apply_skill_notices.py and tools/skill-notices/. tools/sync_from_studio.sh now re-adds the notices
  to the incoming skills before the diff, so a sync or --apply does not remove them. SYNC.md documents this.
