# Skills

Copies of the Course Development skills as they stood on the studio box. They are background. Where they conflict
with the owner's playbook or methodology/SERIES-PLAYBOOK.md, the playbook and series decisions win.

**Superseded where they conflict:** the older rules are kept in these copies, but they are superseded by the
playbook. Each SKILL.md has a "Superseded rules notice" right after its YAML frontmatter. The notice names the
rules that no longer apply (for example Ink Stock, the doodle hand, the spoken "welcome" opener and the 160 px
strip) and what replaces them (pure white #FFFFFF boards with no hand, an opening from the problem, a 200 px
bottom-clear area). Where a skill and methodology/playbook disagree, methodology/playbook wins.

| Skill | Note for this series |
|---|---|
| faceless-course-video | Older overview: mentions Ink Stock, doodle-hand, Manim, HyperFrames and burned-in captions. Lessons 4 to 9 used HTML boards rendered with Chrome or Playwright and sidecar captions. |
| storyboard-gate | Board = title + diagram + claim, world-state locks, no render before approval. Its Ink Stock brand block is replaced by the white canvas world-state. |
| instructor-narration | Complete sentences, define terms, teach why before mechanism. Its "Welcome to" opening is replaced: the playbook bans "welcome". |
| doodle-hand-whiteboard | Holds the post-render-v1 checklist of 18 questions. The hand itself is not used (no hand or pointer). |
| technical-tutorial-production | Protocol v6 for screen-recorded technical tutorials: event logs, beats, turns, critic passes, hold and silence limits. |

The notices are managed by tools/apply_skill_notices.py from the texts in tools/skill-notices/.
tools/sync_from_studio.sh runs it on the incoming skills, so a sync keeps the notices.

Changes made to the copies: a superseded-rules notice was added after the frontmatter of each SKILL.md; machine host names were replaced with neutral words such as "recording host", and two
files were renamed to match (references/recording-host-grokbot-recording-adapter.md and
scripts/import_recording_host_recording.py). Skills marked DISABLED on the box were not copied.
The v6 test suite has 2 errors in test_ffmpeg_renderer.py (name '_pick_h264_encoder' is not defined); the same
errors occur in the original skill folder.
