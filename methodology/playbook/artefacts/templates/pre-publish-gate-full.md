# LedgerLite pre-publish gate checklist

Derived from `mistakes-register.md`. Every item maps to a register entry.
Copy this checklist into the video QC report and fill it in there. The
filled copy in the QC report is the gate record.

## Gate rules

- Every item requires evidence recorded in the QC report: a file name, a
  timestamp, a measured value, a grep command and result, or watch notes.
  An assertion such as "checked" or "looks fine" is not evidence and fails
  the item.
- A blank evidence field is a failed item. The video does not publish with
  a failed item.
- An item may be marked "Accepted exception" only with the reason, the
  register entry it relates to, and who accepted it. Exceptions needing
  Canon (account verification, standing approvals, fallback caption timing
  as a plan) are recorded as needing Canon, not accepted locally.
- Checks belong to one exact file. Record the master file name and SHA-256
  below. Any re-render reruns the affected items on the new file.
- If a check finds a new mistake, add it to the mistakes register the same
  day and note the new entry ID here.

Video:
Date:
Master file:
SHA-256:
Duration (ffprobe):
Gate filled in by:
Result: Pass / Fail / Pass with accepted exceptions listed below

## Before scripting and voice

- [ ] G01 (M08) Demo feasibility proven in this sandbox before script lock:
  every claimed state run with the exact demo and commands, with repeats.
  Evidence (counts table, evidence log file names, feasibility date):
- [ ] G02 (M05, M09) Approval-dependent items listed and requested at
  storyboard stage, including the caption alignment route. Outcomes
  recorded with dates; fallback named for anything that timed out.
  Evidence (item list, request dates, outcomes):
- [ ] G03 (M09, M10) Account-level upload requirements checked before
  production: custom thumbnail verification, external links, caption track
  upload. Items needing Canon named.
  Evidence (requirements checked, blockers, owner):
- [ ] G04 (M19) Storyboard gate passed: learning goal, definitions at
  first use, mechanism before results, prediction before each result,
  misconception, recap, exercise. Rubric scores recorded; anything under
  3 fixed or accepted with a reason.
  Evidence (storyboard file, scores, fixes):
- [ ] G05 (M04, M15) Sample frames rendered early at final size and font
  for every panel type, including new palette tokens. Glyphs, label fit
  and caption-safe areas inspected before the full render.
  Evidence (sample frame file names, palette token list, defects found):
- [ ] G06 (M19) Script critic pass done before voice generation by a fresh
  critic reading only script and storyboard. Fixes applied.
  Evidence (critic review file, fixes applied):
- [ ] G07 (M21) Voice generated after G04 and G06: one narration pass plus
  small fixes. Model, voice, speed, script words and bytes recorded; cost
  estimate method stated, no exact figure claimed without billing data.
  Evidence (pass count, script size, estimate and rate):

## Slides and presentation

- [ ] G08 (M01, M20) No channel handle, email, token, password or signed-in
  session in script, storyboard, captions, package, slide source or
  recorded scenes. Footer brand only, never spoken. No em dashes.
  Evidence (grep commands and results, footer frame names):
- [ ] G09 (M02) Slides locked still: frame tiles at one frame per second
  for at least two 20-second stretches, one early slide and one demo
  panel. Title, footer and text positions do not move. No pan, zoom,
  drift or whole-frame motion anywhere.
  Evidence (tile file names with time ranges, result):
- [ ] G10 (M02) Freeze detection run and reported honestly as a diagnostic.
  Flagged still panels are accepted and listed, never masked with motion.
  Evidence (command, settings, freeze starts found):
- [ ] G11 (M04) Palette and hierarchy verified on rendered frames: contrast
  ratio measured for each text level (body at least 4.5 to 1, large titles
  and proof lines at least 3 to 1), hierarchy obvious at a glance, proof
  line most prominent on result panels.
  Evidence (token values, ratio numbers and method, frame names):
- [ ] G12 (M06, M07, M15) Panels sparse and legible: result panels show
  proof lines plus count summary only, full logs in evidence. Graph edges
  do not cross confusingly, no label under caption text, no label overflow,
  no missing glyphs, captions overlaid as the viewer sees them.
  Evidence (panel numbers inspected, log lines per panel, frame names):

## Demo honesty

- [ ] G35 (M23) Panel-by-panel overflow audit: every panel and reveal
  state rendered at 1920x1080 and inspected full size. No text touches
  or crosses a card, pill, table row, graph node or footer border, no
  text overlaps another text element, and no content sits in the caption
  zone. Sample and thumbnail frames checked the same way.
  Evidence (audit list naming each panel checked, overflows found and
  fixes applied, full-size frames of previously overflowing panels):
- [ ] G13 (M03, M20) Demo and edit scenes are real screen recordings of a
  real editor and real terminal, windows fixed in frame. Recording
  environment clean: large font, clean workspace name, no notifications,
  personal paths or sessions visible. No rendered imitation panels.
  Evidence (recording route, sample frame per demo scene):
- [ ] G14 (M13) Every recorded take verified from its end frame against the
  evidence counts. Any wrong-count take stopped the line and was reported,
  not edited around.
  Evidence (take table: scene, counts read, evidence counts, end frames):
- [ ] G15 (M08, M17) Every claim backed by a real run: counts table with
  repeats or control where the claim needs it, evidence log per state.
  Counts and proof lines are the proof; seconds labelled noisy in
  narration before any timing appears.
  Evidence (counts table, log file names, narration warning timestamp):
- [ ] G16 (M18) On-screen command matches the evidence command, flag by
  flag, including aliases, working directory and environment. Differences
  explained in the evidence README and here.
  Evidence (both command strings quoted, sample terminal frame):
- [ ] G17 (M16) Substitutions and limits disclosed: any declared-task or
  sandbox substitution stated on screen before the first affected run,
  limits section names what the demo does not show and what differs on the
  viewer's machine.
  Evidence (panel number or timestamp, disclosure line quoted):
- [ ] G18 (M17) Playback speed honest: every take listed with its speed
  factor; any sped-up take recorded here and the on-screen clock does not
  imply real elapsed time for it.
  Evidence (take list with speed factors):
- [ ] G19 (M06, M19) Proof lines highlighted with stable callouts on still
  slides, table builds row by row as results land, recap checked against
  the opening predictions, exercise and check route present.
  Evidence (panel numbers or timestamps for each):

## Audio and captions

- [ ] G20 (M05) Captions word-aligned (Canon approval 2026-12-11):
  scripts/word_align.py, faster-whisper 1.2.1,
  Systran/faster-whisper-small.en, script wording unchanged, word
  timestamps JSON kept with the deliverables. Phrase timing only with
  explicit Canon approval, disclosed in QC and scorecard.
  Evidence (method, tool and model, matched-word percentage, cue count):
- [ ] G21 (M05, M14) Captions verified against the final master: last cue
  ends before the video ends, no overlapping cues, spot check of at least
  three cues (start, middle, end) against the audio.
  Evidence (duration, last cue end, difference, overlap scan result,
  spot-check timestamps and words heard):
- [ ] G22 (M02) Audio measured: loudness near -16 LUFS, true peak below
  -1 dB, silence detection result recorded. No long silences.
  Evidence (integrated LUFS, true peak, silence command and result):

## Learner-view watch

Watch the rendered video at normal speed, as a student, with captions on.
Do not scrub. Record timestamps and what a student would notice. Any
problem found is fixed and rewatched, or accepted with a reason below.

- [ ] G23 (M12) Opening and one slide-to-demo transition watched at normal
  speed. Notes cover: learning goal clear, slides still, text readable
  while listening, transition not jarring, caption pace.
  Evidence (timestamps watched, watch notes):
- [ ] G24 (M03, M04, M12) One demo result watched at normal speed. Notes
  cover: real editor and terminal feel, proof line findable in time,
  hierarchy and contrast obvious, counts readable before narration moves
  on, nothing moving that should be still.
  Evidence (timestamps watched, watch notes):
- [ ] G25 (M12) Recap watched at normal speed. Notes cover: recap matches
  opening predictions, exercise clear, anything a student would rewind or
  complain about in the segments watched.
  Evidence (timestamps watched, watch notes, fixes made or accepted):

## Final file and upload package

- [ ] G26 (M02, M14) Final master identified and measured: file name,
  SHA-256, size, duration, 1920x1080, frame rate, codecs. All gate checks
  above belong to this hash.
  Evidence (ffprobe values, hash):
- [ ] G27 (M14) Re-render rule honoured: if the master changed after any
  check, the affected items were rerun on the new file and the new values
  recorded. No check carried over from an earlier render unexamined.
  Evidence (renders made, items rerun, or "single final render"):
- [ ] G28 (M19) Description complete: disclosure line (voice and typing
  automated, every run and number real), repository or evidence link,
  previous lessons, no handle, no em dashes.
  Evidence (package file name, disclosure line quoted):
- [ ] G29 (M19) Chapters from real panel start times in the final master,
  checked against the file, listed in the description.
  Evidence (chapter list with timestamps, check method):
- [ ] G30 (M01, M04, M10) Thumbnail ready and honest: 1280x720, no handle,
  readable at small size, checked as a small image. Upload status stated
  honestly, including any verification blocker and its owner.
  Evidence (thumbnail file name, small-size check, upload status):
- [ ] G31 (M10) Unlisted upload verified before going public: watch page
  shows description, chapters as links, caption track present and
  selectable, thumbnail as expected, disclosure line intact.
  Evidence (unlisted URL, verification notes with date):
- [ ] G32 (M22) Publishing order correct: public only after this gate
  passes, added to the playlist in position, watch page verified. For a
  replacement, corrected version public and in playlist before the old
  version is deleted, both URLs recorded.
  Evidence (public URL, playlist position, old URL if replacing):

## Scorecard and register

- [ ] G33 (M12) Scorecard written against the previous video, criterion by
  criterion, with presentation score citing the learner-view watch notes
  (G23 to G25). Improvements, regressions and open items named in priority
  order.
  Evidence (scorecard file name, presentation evidence cited):
- [ ] G34 (M11) Register and lessons updated: new mistakes added to
  `mistakes-register.md`, superseded lessons marked superseded everywhere
  they appear, open items carried into the next video brief, skill updated
  where a lesson generalises.
  Evidence (register entries added or changed, grep for superseded
  wording, skill edit if any):

## Lecturer standard (Canon, 2026-12-10)

Applies to all future Free Fine Tuning videos and to future LedgerLite
videos where relevant. Existing published videos are not rebuilt for this
standard unless Canon asks. Present as a university lecturer teaching
students, and never assume prior knowledge.

- [ ] G36 (M26) Goal stated and checked: the opening states what the
  whole work is trying to achieve and what success looks like. The end
  checks explicitly whether that goal was achieved, using the measured
  result, and states what students should see if they follow the steps.
  Evidence (opening panel or timestamp with goal wording quoted, closing
  panel or timestamp with achievement check and follow along expectation
  quoted):
- [ ] G37 (M26) No assumed knowledge: every new screen element is
  explained at or before its first appearance, including code, files,
  commands, numbers, labels, diagram parts, tool panels and results.
  Terms are defined in plain language at first use.
  Evidence (critic pass element list mapping each new element to the
  panel or timestamp where it is explained, plus any element that
  appeared before its explanation and the fix applied):
- [ ] G38 (M27) Colour highlight follows narration: the exact code, line,
  number or area being narrated is highlighted at the time it is
  narrated, using shape plus colour with a consistent legend explained
  at first use. Highlights are legible and do not cover the text they
  point to. Alignment was checked in the critic pass and again in QC.
  Evidence (highlight plan from the critic pass, legend panel or
  timestamp, QC sample timestamps and frame file names covering at
  least one slide and, where present, one editor scene and one terminal
  or result scene, plus misalignments found and fixed):
- [ ] G39 (M28) Slide content shaped for learning: fewer words, one idea
  per panel, a worked example before abstraction where the topic allows,
  and diagrams with every part labelled. Slides are readable while
  listening.
  Evidence (panel numbers inspected full size, including opening, worked
  example and closing panels, word density or label problems found and
  fixes applied):
- [ ] G40 (M28) No internal production detail in student facing content:
  no internal numbering such as video 0, no chapter lists, no production
  errors and no AI procedures in slides or narration. Chapter timestamps
  appear in the description only. Automated voice and typing, and any
  take speed other than real speed, are disclosed only in the
  description and QC records.
  Evidence (grep commands and results over script, storyboard, captions
  and slide source, plus description disclosure line quoted):
- [ ] G41 (M28) Series framing correct where it applies: a Fireworks
  video is framed as Free Fine Tuning, stating that Fireworks is running
  a free fine-tuning promotion through 7 January for GLM-5.3-Flash and
  Inkling 2 Small, and that we are testing it and showing how it works.
  For a non Fireworks video, mark not applicable with the reason.
  Evidence (framing panel number or timestamp with wording quoted, or
  not applicable reason):

- [ ] G42 (M29) One voice throughout: every narration turn was
  generated with the same explicit Fish reference_id, model and speed,
  recorded per turn in QC. Default is Sophia reference_id
  0efe38923c0b445ab09382e851ae1e30, s3-pro, speed 0.9. A different
  high-quality voice may replace it only for the whole video, with a
  comparison sample and Canon approval flagged. Median pitch measured
  per turn, range reported, joins listened to; no audible voice change.
  Evidence (per-turn reference_id/model/speed table, per-turn median
  pitch table with range, join listen notes):

- [ ] G43 (M30) No meta-narration or AI telltales: narration speaks
  about the subject, never about pointing, highlighting, outlines,
  pointer colours, screen layout or the video-making process. The
  highlight focuses the eye silently. Predictions are lecturer
  questions, not production instructions. Critic pass audited templated
  phrasing (welcome, in this lesson, let us, here is, pause here).
  Evidence (banned-phrase grep over final script with zero hits or
  justified subject-matter exceptions, critic note):

## Accepted exceptions

List each exception with gate item, register entry, reason, and who
accepted it. Write "None" if there are none.

-

- [ ] G44 (M31) Reproducible end to end: prerequisites, account and
  key handling without secrets on screen, exact versions and install
  commands, environment variables, dataset source/revision/download,
  file layout, data preparation code, exact train/eval commands and
  flags, free-tier plan check, meaning of each output line,
  evaluation, promotion, cost check, failure points and recognition,
  slow pacing at setup/plan/launch/scoring, critical values repeated,
  end checklist with expected result per stage, copyable commands in
  description or evidence package, critic audit for guessed steps.
  Evidence (panel list, commands file, critic note):

- [ ] G45 (M32) Theory and practical interwoven: storyboard alternates
  concept, immediate practical demonstration, interpretation, next
  concept, practical check. No long theory block followed by a long
  practical block. Transitions narrated as subject logic, not screen
  mechanics. Setup completeness and closing checklist still present.
  Evidence (panel sequence showing alternation, critic evaluation):

- [ ] G46 (M33) Narration-to-screen alignment verified sentence by
  sentence using the narration-screen-alignment skill: alignment
  manifest with required content, exact highlight target and forbidden
  not-yet-visible content per sentence; reveals/highlight moves
  generated from sentence timestamps, not a uniform schedule; frames
  sampled at sentence start/mid/end and either side of scene cuts on
  the final master; contact sheets reviewed full size; every sentence
  verdicted pass (highlight on narrated item/line, spoken numbers
  visible and matching, no future-result leakage, no leftover terminal
  spoilers, no overflow); defects fixed and neighbours rechecked.
  No upload unless alignment-qc.md gate PASS. Word level (2026-12-11):
  every reveal/highlight move names a manifest trigger word, word timings
  from word_align.py, frames sampled either side of each trigger word
  with trigger_frames.py and verdicted (no spoiler before, highlight on
  exact item after).
  Evidence (alignment-manifest.json, alignment-frames contact sheets,
  word-timestamps.json, trigger-frame sheets, alignment-qc.md with
  per-sentence verdicts, defects/fixes, timing method and limits):

- [ ] G47 Package/audio/thumbnail QC (2026-12-12 research): run
  video-workflow-qc scripts before upload: package_validator (title,
  description <=5000 and no rejected characters, chapters valid,
  SRT monotonic, thumbnail >=1280x720), audio_qc (about -16 LUFS,
  true peak <=-1 dBTP, long silences explained), thumbnail_audit
  (text legible at 168px wide). Retention checklist in skill applied
  at storyboard/critic pass. Prepare 2-3 genuinely different
  title/thumbnail variants for YouTube Test & Compare when advanced
  features and impressions allow; never change mid-test.
  Evidence (script outputs, contact sheet, variant files or reason):

- [ ] G48 (M34) Whiteboard hybrid pilot, where the video is the pilot
  production: whiteboard canvas theory, visuals among text, own SVG
  stroke draw-on driven by alignment manifest and word timestamps, no
  hand, pen or pointer at all (Canon 2026-12-12, supersedes marker-tip
  rule), writing and drawing in free flow aligned to narration, normal
  highlights and colour coding, no fake hand or stock doodles, board
  elements sized with whitespace margins, never zoomed edge to edge
  (audit size/placement/crowding every board state), palette white board ground
  with black primary ink and semantic accent colours for writing, drawing
  and content (not strict black-and-white), accents WCAG AA contrast on
  white, clear sans labels, meaning also by shape/position/icon/underline/
  label never colour alone with greyscale check, camera
  still while reading and pan/zoom only between ideas and recap, drawn
  highlight on exact narrated area on trigger word, real VS Code/terminal
  practical, interwoven, overflow/contrast/legibility audit of every
  board state,
  Drawing quality: stable paths (no per-frame jitter), solid filled
  shapes, highlight covers whole section with padding, black plus at
  most two accents per board state (pixel audit), no flicker on
  learner watch.
Blind-pass addendum (QR sample v3 to v4, 2026-12-13): highlight wash/outline must start with the first content of its section, never as an empty box, and no panel may sit blank while narration speaks; images fade in whole, never vertical slice reveals; text reveals whole words, never partial-word slices; demo framing is caption-safe with a clear caption band and labelled overlays; bars carry their values on the bar, not only beside it. Changelog: whiteboard-sample-qr/CHANGELOG-v4.md.
  learner-view watch, judged against Vivid Paper version of same segment
  on pilot plan criteria. Mark not applicable with reason for non-pilot
  videos.
  Evidence (board manifest rows, audit list, alignment-qc.md, watch
  notes for both versions, production time per minute, Canon verdict):
