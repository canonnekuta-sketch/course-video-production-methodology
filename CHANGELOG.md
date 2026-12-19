# Changelog

## 2026-12-16: methodology improvements merge
- Ceiling-and-refusal gate M37/G49 for training videos: base probe,
  redesign or reframe at about 85 percent, prediction locked after
  probe, refusal training where traps are shown.
- Dataset licence gate: triangulate card, paper and upstream, confirm
  at direct source, strictest reading, stop on unresolved conflict.
- Rainfall lessons: withheld target field, recomputed target, rule
  baseline honesty, sampler resume, restart disclosure.
- MFA segmented cross-check, caption re-wrap identity verification,
  G47 validators, blind-pass addendum, verify platform state before
  reporting upload failure.
- Register rows M35 and M36 added so M37 is contiguous.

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

## 2026-12-19: additive visual flow patterns
- Added methodology/visual-flow-patterns.md: eight optional animation and layout flow patterns (persistent 3-zone
  canvas, syntax-synced visual causality, recurring roadmap transitions, terminal and log pop-out callouts, state and
  path vocabulary, same-input two-outcome splits, a recurring failure case, and an end-of-lesson stress-test replay
  with a 3-column cheat sheet), with a when to use / when to skip table. Additive only: no house rule, playbook stage
  or QC gate was replaced.
- Owner rule recorded there and in house-style.md and storyboard-gate.md: split screen and multi-zone layouts are
  situational, never a default; real demos run full screen on their own; split screen only where side by side teaches
  causality or contrast; return to the board after a full-screen demo.
- Reconciled methodology/house-style.md with playbook 01 and 04: frames are still while read, and selective motion is
  allowed only where it teaches, with camera moves only between ideas and in the final zoom-out recap.
- Added optional, backward-compatible fields to templates/board.schema.json and an optional
  `visual_flow_patterns` note to templates/world-state.schema.json. Added optional helpers in
  templates/white-canvas/visual_flow_helpers.py.
- Linked the new guide from README.md, AGENT_START.md, methodology/house-style.md and methodology/storyboard-gate.md.
- Updated the same sentence in tools/skill-notices/doodle-hand-whiteboard.md and re-applied it to
  skills/doodle-hand-whiteboard/SKILL.md, so a sync keeps the reconciled wording.
- Files copied by tools/sync_from_studio.sh (playbook, series docs, skills) were not otherwise changed.
