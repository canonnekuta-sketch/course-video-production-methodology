# LedgerLite continuous improvement check

Canon asked on 2026-12-08 for a continuous improvement check that always self-evaluates how the videos are made and improves the process. This file is the standing system. It runs for every video, before, during and after production. Teaching clarity matters more than length. No channel handle on slides.

## Register and gate (added 2026-12-09, before 5.5)

Canon asked for a system that keeps track of improvements so mistakes are
not repeated. Two files in this folder do that job:

- `mistakes-register.md` is the memory: every mistake and regression caught
  so far, with what happened, the cause, the permanent rule, and the
  pre-publish check that verifies it with evidence. Read it in full before
  storyboarding any new video, and cite the entry IDs the new video is at
  risk of repeating in its brief.
- `pre-publish-gate.md` is the enforcement: a checklist derived from the
  register, copied into each video QC report and filled in there. Every
  item requires evidence (a file name, timestamp, measured value, grep
  result or watch notes). A blank evidence field is a failed item, and the
  video does not publish with a failed item. It includes the learner-view
  watch: opening, one slide-to-demo transition, one demo result and recap
  at normal speed, with notes on what a student would notice.

When a new mistake is caught, add a register entry the same day. When a
lesson is superseded, mark it superseded in the register, this file, the
scorecard and the skill in the same edit. A process change becomes a
template rule only after the finished video passes the learner-view watch.

## Lecturer standard (Canon, 2026-12-10)

Canon reviewed the first Free Fine Tuning video, said it overall looks
great, and set this standard for teaching videos. It applies to all
future Free Fine Tuning videos and to future LedgerLite videos where
relevant. Existing published videos are not rebuilt for this standard
unless Canon asks. Register entries M26 to M28, gate items G36 to G41.

- Present as a university lecturer teaching students. Never assume prior
  knowledge.
- Explain every new element on screen at or before its first appearance:
  code, file, command, number, label, diagram part, tool panel and
  result. Define terms in plain language at first use.
- Colour highlight the exact code, line, number or area being narrated,
  at the time it is narrated. Use shape plus colour, not colour alone,
  with a consistent legend explained at first use. Highlights stay
  legible and never cover the text they point to. Check highlight to
  narration alignment in the critic pass and again in QC.
- State at the start what the whole work is trying to achieve and what
  success looks like. At the end, check explicitly whether the goal was
  achieved, using the measured result, and state what students should
  see if they follow the steps themselves.
- Shape slide content for learning: fewer words, one idea per panel, a
  worked example before abstraction where the topic allows, and diagrams
  with every part labelled.
- Keep internal production detail out of slides and narration: no
  internal numbering such as video 0, no chapter lists, no production
  errors and no AI procedures. Chapter timestamps belong in the
  description only. Disclose automated voice and typing, and any take
  speed other than real speed, only in the description and QC records.
- Frame the Fireworks series as Free Fine Tuning: Fireworks is running
  a free fine-tuning promotion through 7 January for GLM-5.3-Flash and
  Inkling 2 Small, and we are testing it and showing how it works.

## The loop

1. Before production: read `mistakes-register.md` in full, plus the scorecards and lessons from every previous video. Carry forward every open improvement into the new storyboard and script brief. State which previous shortfalls this video will fix, and how, citing register entry IDs.
2. At storyboard gate: score the plan against the rubric below. Any criterion scoring under 3 out of 5 must be fixed in the plan or explicitly accepted with a reason.
3. At script critic pass: score the script again, with a fresh critic reading only the script and storyboard. Fix clarity problems before voice generation, because voice is the expensive step to redo.
4. After render, before publishing: copy `pre-publish-gate.md` into the QC report and fill in every evidence field, including frame-level visual QC, technical QC and the learner-view watch. No publishing with a failed or blank gate item. Score the finished video against the rubric and against the previous video, criterion by criterion, with the presentation score citing the watch notes.
5. After publishing: write the scorecard into the video folder, add any new mistakes to `mistakes-register.md`, append lessons to this file, and update the faceless-course-video skill when a lesson generalises. The next video brief must cite the open items.
6. Periodically, when analytics or comments exist, fold real viewer signals in: retention dips, comments asking for clarification, caption complaints. Until then, do not invent audience data.

## Rubric, scored 1 to 5 with evidence

Teaching:
- Lecturer standard (M26 to M28, G36 to G41): present as a university lecturer, never assume prior knowledge, and explain every new screen element at or before its first appearance.
- Whole-work goal and what success looks like stated at the start; achievement checked at the end against the measured result, with what students should see if they follow the steps.
- Learning goal stated early, in terms of what the viewer will be able to predict or do.
- Every technical term defined in plain language at first use, on screen and in narration.
- Slide content shaped for learning: fewer words, worked example, labelled diagrams. No internal numbering, chapter lists, production errors or AI procedures in slides or narration.
- Mechanism explained, not only outcome. The viewer learns why, not only what happened.
- Prediction before each key result, checked immediately after.
- At least one common misconception named and corrected with evidence.
- Recap, practice exercise, and a way to check the numbers.
- Chapters in the description so learners can revisit sections.

Demo honesty and strength:
- Every run, log, table and number real, with evidence saved.
- The demo reproduces the claim in this setup, or the lesson was changed to one that does.
- Repetition or control run where the claim needs it.
- Limits section: what the demo does not show, and what would differ on the viewer's machine.
- Exact log lines that prove the claim are highlighted or zoomed.

Presentation:
- One idea per panel, large sparse text, readable while listening.
- Colour highlight on the exact code, line, number or area being narrated, using shape plus colour with a consistent legend explained at first use, legible and never covering text. Highlight to narration alignment checked in critic pass and QC.
- Animated diagram or dependency graph where movement teaches, static where it does not.
- Split editor and terminal for edits, diff highlighted, visible clock for runs.
- Table builds row by row as results land.
- No channel handle on slides, thumbnail or on-screen text. Footer brand only, never spoken.
- No em dashes. No secrets, emails, tokens or signed-in sessions on screen.
- Thumbnail readable at small size and honest to the lesson.

Audio and captions:
- Narration sounds like a teacher, complete sentences, pauses at sentence ends.
- Loudness near -16 LUFS, true peak below -1 dB, no long silences. Freeze detection is a diagnostic only, never a reason to move the slide.
- Captions accurate, word-aligned to the voice (faster-whisper small.en, M05 closed 2026-12-11), ending before the video ends. Highlight moves keyed to manifest trigger words, frames sampled either side.
- Disclosure line in description: voice and typing are automated, every run and number is real.

Process:
- Storyboard and script critic passes happened before voice generation, with fixes applied.
- Fish spend kept to one narration pass plus small fixes, cost recorded.
- QC report written with measured numbers, shortfalls disclosed, not hidden.
- Scorecard compared with the previous video, improvements and regressions named.

## Scorecard template, one per video

Video, date, public URL:
Register entries at risk in this video, and whether each rule held:
Pre-publish gate result, with the filled checklist in the QC report:
Learner-view watch notes summary (opening, transition, demo result, recap):
Previous shortfalls carried in, and whether each was fixed:
Rubric scores with one line of evidence each:
What improved against the previous video:
What regressed or stayed weak:
Open improvements for the next video, in priority order:
Process changes to make permanent in the skill:

## Lessons so far

5.1, three CI jobs, one Gradle cache:
- Strength to keep: real CI evidence over ten pairs per state, task count as proof, seconds treated as noisy effect.
- Carry forward: prediction before result, limits section, disclosure line.

5.2, clean does not mean cold:
- Shortfall: cloned repo failed an execution-risk check and was not built. Lesson: verify the demo actually runs in this sandbox before writing the script around it.
- Shortfall: declared cacheable task instead of compileKotlin, because Gradle workers cannot connect here. Lesson: state the substitution plainly in the video and design the lesson so the substitution does not weaken the claim.
- Shortfall: rendered log panels instead of live IDE recording. Improvement for 5.3: split editor and terminal, animated dependency graph, highlight callouts.
- Shortfall: turn-based caption timing. Improvement for 5.3: word-aligned captions if feasible.
- Correction: channel handle appeared in the slide footer and Canon asked for it to be removed. Rule now: no handle on slides, checked in frame-level QC.
- Teaching note from Canon: clarity over length. Definitions, misconceptions, pause-and-predict, recap and exercise are now standard.

## Open improvements entering 5.3

- Animated dependency graph driven by real task outcomes.
- Split editor and terminal demo with highlighted diff and visible clock.
- Highlight or zoom on proof lines in logs.
- Table builds row by row.
- Word-aligned captions if feasible.
- Chapters and custom thumbnail, no handle.
- Teaching structure: learning goal, definitions, mechanism, misconception, pause-and-predict, recap, exercise.
- Frame-level visual QC including handle check.

5.3, one line, nine modules:
- Fixed from 5.2: no handle on slides, teaching structure with predictions,
  definitions, misconception, pause-and-predict, recap and exercise, chapters,
  custom thumbnail, animated dependency graph, split editor and terminal,
  proof-line callouts, row-by-row table.
- Superseded lesson, corrected 2026-12-09: freeze detection flagged static
  panels and gentle frame motion was added to the template. Canon watched 5.3
  and 5.4 and said the slideshow was moving all over the screen. He was right.
  That trade-off was wrong for teaching videos and is reversed below.
- Lesson: the faster-whisper model download needed an approval that timed out
  mid-production, so captions stayed phrase-timed. Request approval-dependent
  downloads at storyboard stage.
- Still weak: caption timing not word aligned, rendered panels instead of a
  recorded take, dense log panels, crossing graph edges.
- Open for 5.4: word-aligned captions first, then a recorded take if available,
  sparser log panels, cleaner graph layout, viewer signals after publishing.

5.4, the third memory:
- Fixed from 5.3: sparse proof panels, cleaner layered graph, freeze detection
  on first render, one command throughout
  the demo, invocation environment recorded in evidence.
- Superseded lesson, corrected 2026-12-09: a thin progress rail and clock do
  not pass freezedetect at -60dB, and slow zoom plus frame drift was made the
  template. Canon's feedback reversed this. See the permanent rule below.
- Lesson: approval-dependent downloads requested at storyboard stage can still
  time out. Disclose, use phrase timing, do not stall. Word-aligned captions
  need a standing approval from Canon.
- Still weak: caption timing not word aligned, rendered panels instead of a
  recorded take, daemon-off seconds.
- Open for 5.5: word-aligned captions first, recorded take if available, build
  cache key inputs topic, viewer signals after publishing.

## Permanent rule from Canon feedback, 2026-12-09

Canon watched 5.3 and 5.4 and said the slideshow on screen is not still, it is
moving all over the screen. Frame tiles confirmed the whole slide panned and
zoomed: titles, text, graph and footer shifted, edges cropped in and out. The
cause was gentle frame motion, slow zoom and frame drift added to pass freeze
detection. That was the wrong trade-off for teaching videos.

- No global pan, zoom, drift, Ken Burns, crop animation or whole-frame motion
  of any kind. Slide frame, title, footer and body text stay in exactly the
  same position for the whole panel.
- Motion only where it teaches: diagram tokens, graph node highlighting, row
  reveals, highlighted diff, proof-line callouts, clock and progress indicator
  may move or change. A callout on a proof line must itself be stable while
  readable, on a still slide.
- Freeze detection is a diagnostic, not a gate. A still teaching panel with
  narration, clock or progress is acceptable. Report freeze results honestly
  instead of masking them with motion.
- Visual QC for every video: frame tiles at one frame per second for at least
  two 20-second stretches, one early panel and one demo panel, verifying title,
  footer and text positions do not move.
- 5.3 and 5.4 were re-rendered as locked, still slides on 2026-12-09 for
  replacement on YouTube. This rule supersedes every earlier gentle-motion
  lesson in this file and in the production skills.

## Permanent rule from Canon feedback, 2026-12-09: real editor, real terminal

Canon added demo guidance on 2026-12-09: it helps students to see a real terminal or a real editor instead of the embedded rendered thing. Switch between a still slideshow, a real editor and a real terminal, or an editor that has both at the same time like VS Code, and record there, because the rendered version still feels like a fake terminal.

- Demo and edit scenes must be real screen recordings of a real editor and a real terminal (VS Code with integrated terminal recorded under Xvfb is the proven route here), with the windows fixed in frame and no camera pan or zoom over them.
- Scene flow: still teaching slide, then real editor for the one-line edit, then real terminal running the real Gradle command, then back to a still slide for table, mechanism and recap.
- Runs shown must be real runs of the same demo and commands behind the measured claims, with counts matching the evidence. Never type fake output or paste logs into a terminal. If a recorded run gives different counts, stop and report rather than editing around it.
- Rendered imitation terminal or editor panels are a regression, even when the log text in them is real.
- Rubric addition: presentation must be checked as a learner watching the finished video at normal speed, not only by frame QC. Canon identified both the moving slides and the fake-terminal feel by watching, where the rubric had scored presentation highly.
- Editor setup: large font, clean workspace folder name, no email addresses, tokens, signed-in sessions, notifications or personal paths on screen.

## Deck direction and overflow rule, 2026-12-09

Canon reviewed the three-direction palette contact sheet and chose
Vivid Paper: warm paper ground, dark ink text, vivid semantic accents
with shape plus words. Vivid Paper supersedes Midnight Indigo as the
chosen deck direction for 5.5 and future videos unless Canon changes
it. The 5.5 master was re-skinned and the thumbnail remade in Vivid
Paper; contrast ratios are recorded in the 5.5 slide style guide.

Canon also flagged text sliding or overflowing out of boxes on the
contact sheet. A full-size audit of all 20 panels and reveal states
found the same defect in production panels (title code card, mechanism
card, graph text, table legend, limits cards). Permanent rule: render
and inspect every panel state full size, measure and wrap text to its
container, and record a panel-by-panel overflow audit in QC notes
before publishing. Register M23, gate G35.

## Vivid Paper rebuild of 5.1 to 5.4, 2026-12-09

Canon asked to rebuild all previous videos on the Vivid Paper theme with all improvements, including actual demo terminals for the first videos. All four were rebuilt sequentially, each finished before the next started, with still slides, panel-by-panel overflow audit, learner-view watch, real VS Code demos (new recordings for 5.1 edit and diff scenes and all 5.2 demo states; existing real takes kept for 5.3 and 5.4), chapters, and Vivid Paper thumbnails. Vivid Paper is now the series house style applied to 5.1 to 5.5. Summary: vivid-paper-rebuild-summary.md in this folder. New register entries M24 and M25 came from recording QC during the rebuild. Lesson: measure loudness on the final encoded master, not pre-encode; 5.3 copied audio measured -17.31 LUFS with -0.17 dBTP and needed audio-only normalisation to -16.19 LUFS and -1.12 dBTP.

## Interwoven theory and practical, 2026-12-10

Canon loves the lecturer explanations in 5.8 and 5.9 and approved
upload. Improvement for videos yet to be done: interweave practical
tasks with teaching and theory with good transitions, alternating
concept, immediate practical demonstration, interpretation, next
concept, practical check, instead of theory block then practical
block. Evaluate in critic pass and scorecards from the remainder of
the 5.10 to 5.13 batch onward. Register M32, gate G45. Main lessons
stay complete even if longer; shorter task-focused videos are a
separate later format.

## Narration-to-screen alignment system, 2026-12-10

Canon required exact audio-to-screen matching, especially the highlight
box, verified by a sampling method giving high confidence. Implemented
as custom skill narration-screen-alignment with manifest builder
(SRT/turn timings refined by audio silence detection; no transcription
model download without Canon approval), frame sampler with labelled
contact sheets and scene-cut sampling, and report generator with hard
gate. Register M33, gate G46: no upload unless every sentence passes
with frame evidence. Applied retrospectively to queued Free Fine Tuning
proof, LedgerLite 5.8/5.9, INJONGO, and spot-verified on SIB-200 before
their scheduled uploads. Scorecard presentation dimension must cite the
alignment report from now on.

## Whiteboard hybrid pilot, 2026-12-12

Canon, a great fan of whiteboard teaching animated across a canvas
with visuals among text, chose "Pilot whiteboard hybrid
on next production" after the presentation research and 47.4s prototype
(whiteboard-presentation-research-2026-12-12.md,
whiteboard-prototype/whiteboard-prototype-two-memories-v2.mp4). Palette
clarified by Canon 2026-12-12: white board, black and other colours for
writing, drawing and content, semantic accents with AA contrast, meaning
never colour alone. Plan and
evaluation criteria: whiteboard-hybrid-pilot-plan.md. Register M34,
gate G48, skill section added. One concept segment of the next approved
production: white board theory with black and semantic colour ink, own
SVG stroke draw-on from the alignment manifest and word timestamps,
no hand, pen or pointer, free-flow writing, clear sans, camera still reading, pan/zoom
between ideas and recap, exact drawn highlight in accent colour, real
editor/terminal practical, interwoven, overflow/contrast/legibility
audit with greyscale check, learner watch, judged against
Vivid Paper same segment. Vivid Paper remains house style until Canon
decides after the pilot. Pilot does not start rainfall or revision
waves without Canon approval. Rubric addition for pilot scorecard:
board comprehension, readability, sync, camera discipline, demo honesty,
production cost per minute, Canon feel verdict, analytics only after
roughly 100 views.
