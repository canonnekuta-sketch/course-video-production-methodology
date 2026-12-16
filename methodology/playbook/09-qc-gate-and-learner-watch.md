# 09. QC gate and learner watch

Nothing publishes on assertion. The pre-publish gate is copied into each
video QC report and filled in there; the filled copy is the gate record.
This doc summarises gate items G01 to G49, the validators, the overflow
and blind visual passes, the learner-view watch, the re-render rule and
the scorecard. Sources: pre-publish-gate.md, mistakes-register.md,
continuous-improvement-check.md, video-workflow-qc skill.

## Gate rules: evidence, not assertion

- Do record evidence for every item: a file name, a timestamp, a
  measured value, a grep command and its result, a script output, or
  watch notes. Evidence must let another person recheck the item
  without trusting the producer.
- Do treat a blank evidence field as a failed item. The video does not
  publish with a failed item.
- Do record the master file name, SHA-256, duration and date at the top
  of the gate. Every check belongs to that exact file.
- Do mark an item "Accepted exception" only with the reason, the
  register entry it relates to, and who accepted it. Exceptions needing
  Canon, such as account verification or fallback caption timing as a
  plan, are recorded as needing Canon, never accepted locally.
- Do add any new mistake found during QC to the mistakes register the
  same day, with cause, permanent rule and verifying check, and note
  the new entry ID in the gate.
- Do not write "checked", "looks fine" or "verified" as evidence. Those
  are assertions and fail the item.
- Do not carry a pass from a previous video, a previous render or a
  preview file. Each video and each master earns its own gate.

## The gate, grouped

### Before scripting and voice (G01 to G07)

- G01: Demo feasibility proven in this environment before script lock.
  Every claimed state run with the exact demo and commands, with
  repeats. Evidence: counts table, evidence log files, date.
- G02: Approval-dependent items listed and requested at storyboard
  stage, including the caption alignment route. Outcomes and dates
  recorded; fallback named for anything that timed out.
- G03: Account-level upload requirements checked before production:
  custom thumbnail verification, external links, caption track upload.
  Items needing Canon named with an owner.
- G04: Storyboard gate passed: learning goal, definitions at first use,
  mechanism before results, prediction before each result, misconception,
  recap, exercise. Rubric scores recorded; anything under 3 fixed or
  accepted with a reason.
- G05: Sample frames rendered early at final size and font for every
  panel type, including new palette tokens. Glyphs, label fit and
  caption-safe areas inspected before the full render.
- G06: Script critic pass by a fresh critic reading only script and
  storyboard, before voice generation. Fixes applied and listed.
- G07: Voice generated after G04 and G06: one narration pass plus small
  fixes, model, voice, speed, script words and bytes recorded, cost
  estimate method stated (see doc 07).

### Slides and presentation (G08 to G12, G35)

- G08: No channel handle, email, token, password or signed-in session in
  script, storyboard, captions, package, slide source or recorded
  scenes. Footer brand only, never spoken. No em dashes. Evidence: grep
  commands and results, footer frames.
- G09: Slides locked still. Frame tiles at one frame per second for at
  least two 20-second stretches, one early slide and one demo panel.
  Title, footer and text positions do not move. No pan, zoom, drift or
  whole-frame motion.
- G10: Freeze detection run and reported honestly as a diagnostic.
  Flagged still panels are accepted and listed, never masked with
  motion.
- G11: Palette and hierarchy verified on rendered frames. Contrast
  measured per text level: body at least 4.5 to 1, large titles and
  proof lines at least 3 to 1. Hierarchy obvious at a glance, proof
  line most prominent on result panels.
- G12: Panels sparse and legible. Result panels show proof lines plus
  count summary only, full logs in evidence. Graph edges do not cross
  confusingly, no label under caption text, no missing glyphs, captions
  overlaid as the viewer sees them.
- G35: Panel-by-panel overflow audit, detailed below.

### Demo honesty (G13 to G19)

- G13: Demo and edit scenes are real screen recordings of a real editor
  and real terminal, windows fixed in frame, clean environment: large
  font, clean workspace name, no notifications, personal paths or
  sessions. No rendered imitation panels.
- G14: Every recorded take verified from its end frame against the
  evidence counts. A wrong-count take stops the line and is reported,
  never edited around.
- G15: Every claim backed by a real run: counts table with repeats or
  control where the claim needs it, evidence log per state. Seconds
  labelled noisy in narration before any timing appears.
- G16: On-screen command matches the evidence command flag by flag,
  including aliases, working directory and environment. Differences
  explained in the evidence README and the gate.
- G17: Substitutions and limits disclosed on screen before the first
  affected run. Limits section names what the demo does not show and
  what differs on the viewer's machine.
- G18: Playback speed honest. Every take listed with its speed factor;
  the on-screen clock never implies real elapsed time for a sped-up
  take.
- G19: Proof lines highlighted with stable callouts on still slides,
  table builds row by row as results land, recap checked against the
  opening predictions, exercise and check route present.

### Audio and captions (G20 to G22)

- G20: Captions word-aligned with faster-whisper small.en, script
  wording unchanged, word timestamps kept with the deliverables.
  Phrase timing only with explicit Canon approval (see doc 08).
- G21: Captions verified against the final master: last cue ends before
  the video ends, no overlapping cues, at least three cues spot-checked
  against the audio.
- G22: Audio measured on the final master: loudness near -16 LUFS, true
  peak below -1 dBTP, silence detection recorded, no unexplained long
  silences (see doc 07).

### Learner-view watch (G23 to G25)

Detailed below. Opening and transition, one demo result, and recap,
watched at normal speed with captions on, notes filed.

### Final file and upload package (G26 to G32)

- G26: Final master identified and measured: file name, SHA-256, size,
  duration, 1920x1080, frame rate, codecs. All checks belong to this
  hash.
- G27: Re-render rule honoured, detailed below.
- G28: Description complete: disclosure line, repository or evidence
  link, previous lessons, no handle, no em dashes.
- G29: Chapters from real panel start times in the final master,
  checked against the file, listed in the description.
- G30: Thumbnail ready and honest: 1280x720, no handle, readable at
  small size, checked as a small image. Upload status stated honestly,
  including any verification blocker and its owner.
- G31: Unlisted upload verified before going public: description,
  chapters as links, caption track present and selectable, thumbnail as
  expected, disclosure line intact.
- G32: Publishing order correct: public only after the gate passes,
  playlist position correct, watch page verified. For a replacement,
  the corrected version is public and in the playlist before the old
  version is deleted, both URLs recorded.

### Scorecard and register (G33, G34)

- G33: Scorecard written against the previous video, criterion by
  criterion, presentation score citing learner-watch notes.
- G34: Register and lessons updated: new mistakes added, superseded
  lessons marked superseded everywhere they appear, open items carried
  into the next brief, skill updated where a lesson generalises.

### Lecturer standard (G36 to G43)

- G36: Goal stated at the start with what success looks like; checked at
  the end against the measured result, with what students should see if
  they follow the steps. Both quoted with timestamps.
- G37: No assumed knowledge. Every new screen element explained at or
  before first appearance; terms defined in plain language at first
  use. Evidence: critic element list mapping each element to where it
  is explained.
- G38: Colour highlight follows narration on the exact item, shape plus
  colour, legend explained, legible, never covering its target, checked
  in critic pass and QC (see doc 08).
- G39: Slide content shaped for learning: fewer words, one idea per
  panel, worked example before abstraction where the topic allows,
  diagrams fully labelled, readable while listening.
- G40: No internal production detail in student-facing content: no
  internal numbering, chapter lists, production errors or AI procedures
  in slides or narration. Chapters in the description only. Disclosure
  in description and QC only.
- G41: Series framing correct where it applies, or marked not
  applicable with the reason.
- G42: One voice throughout, explicit reference on every turn, pitch
  table and join listening filed (see doc 07).
- G43: No meta-narration or AI telltales. Banned-phrase grep over the
  final script filed with zero hits or justified exceptions.

### Reproducibility, structure, alignment, package QC, whiteboard (G44 to G49)

- G44: Reproducible end to end where the lesson is a follow-along:
  prerequisites, exact versions and commands, data source and revision,
  file layout, preparation code, plan check before any costly launch,
  meaning of each output line, evaluation, cost check, failure points,
  closing checklist with expected result per stage, copyable commands
  in the description or evidence package, critic audit for guessed
  steps.
- G45: Theory and practical interwoven: concept, immediate practical
  demonstration, interpretation, next concept, practical check. No
  long theory block followed by a long practical block, and no segment
  over three minutes without a practical task or interpretation beat.
  Transitions are subject logic, not screen mechanics.
- G46: Narration-to-screen alignment verified sentence by sentence with
  manifest, trigger words and frame evidence (see doc 08). No upload
  unless the alignment report passes every sentence.
- G47: Package, audio, thumbnail and caption validators run, detailed
  below. Retention checklist applied at storyboard and critic pass.
  Two or three genuinely different title and thumbnail variants prepared
  for Test and Compare where the account and impressions allow; never
  change title or thumbnail mid-test.
- G48: Whiteboard hybrid rules where the video is a whiteboard
  production: board theory with visuals among text, own stroke draw-on
  driven by manifest and word timestamps, no hand, pen or pointer,
  writing in free flow aligned to narration, black plus at most two
  accent colours per board state, semantic colour with AA contrast and
  a greyscale check, content sized with whitespace margins and never
  zoomed edge to edge, stable paths with no per-frame jitter, solid
  filled shapes, highlight covering the whole section, camera still
  while reading, real editor and terminal practical, overflow and
  legibility audit of every board state, learner watch, judged against
  the Vivid Paper version of the same segment. Mark not applicable with
  a reason for non-whiteboard videos.

## Validators: run them, file the output

- Do run the package validator before upload. It checks title length,
  description length against the 5000 character limit, chapters starting
  at 00:00 with at least three chapters, monotonic and at least 10
  seconds apart, no characters YouTube rejects in the description,
  disclosure line present, caption file monotonic with no overlaps, and
  thumbnail at least 1280x720 in 16:9.
- Do run the audio QC script on the final master: integrated LUFS, true
  peak, loudness range, silences over 2.5 seconds. It reports; a human
  decides the fix, then re-measures.
- Do run the thumbnail audit: size and aspect, small-size legibility
  contact sheet at 320x180 and 168x94, colour and contrast statistics.
  A human verdict at small size is still required. Thumbnail text must
  read at 168 pixels wide.
- Do run caption QC: reading speed, cue duration, line count and the
  42-character wrap (see doc 08). Split or justify every flag.
- Do file each script output, or its exact summary values, in the QC
  report under G47. "Validators passed" without output is an assertion.
- Do not auto-fix from validator output and skip the re-run. A fix
  changes the file; the validator runs again on the changed file.
- Do not treat Shorts candidates from the extraction script as approved
  Shorts. A Short needs its own hook, vertical reframe, burned captions
  and Canon approval. Never auto-post.

## Overflow audit (G35)

- Do render every panel and every reveal state at 1920x1080 and inspect
  each full size. Sample frames and thumbnail frames get the same
  check. Whiteboard productions audit every board state the same way.
- Do check: no text touches or crosses a card, pill, table row, graph
  node or footer border; no text overlaps another text element; no
  content sits in the caption zone; no label hides under caption text.
- Do file the audit list naming each panel checked, overflows found and
  fixes applied, with full-size frames of any panel that previously
  overflowed.
- Do not audit from thumbnails or contact sheets alone. Overflow hides
  at small size and is obvious full size. Contact sheets are for
  alignment verdicts; overflow verdicts are full-size.

## Blind visual pass

The producer knows what every frame is meant to show, so the producer is
the worst judge of what it actually shows. A blind pass breaks that.

- Do give a fresh reviewer the sampled frames, contact sheets and board
  states without the producer notes, expected verdicts or defect list.
  The reviewer records what a student would see and anything that looks
  wrong, confusing or unfinished, frame by frame.
- Do include the known blind-pass defect list in the review brief:
  highlight wash or outline starting as an empty box before its content;
  a panel sitting blank while narration speaks; images revealed in
  vertical slices instead of fading in whole; text revealed as partial
  words; demo framing without a clear caption band or with unlabelled
  overlays; chart bars whose values sit only beside the bar, not on it;
  flicker, crawling lines or misaligned shapes; highlights covering
  only part of their section.
- Do reconcile blind-pass findings against the manifest verdicts. A
  blind finding on a row marked pass reopens that row.
- Do not brief the reviewer with what to conclude, and do not discard a
  finding because the producer knows the intent. Intent is not visible
  to students.

## Learner-view watch (G23 to G25)

Frame QC cannot catch a lesson that feels wrong at speed. Moving slides
and fake-terminal demos were both caught by watching, after frame checks
had scored presentation highly (M12). The watch is a gate item, not a
courtesy.

- Do watch the rendered master at normal speed, as a student, with
  captions on. Do not scrub. Watch at least: the opening, one
  slide-to-demo transition (G23), one demo result (G24), and the recap
  (G25). Watch more wherever alignment or blind-pass findings cluster.
- Do record timestamps watched and what a student would notice:
  learning goal clear, slides still, text readable while listening,
  transition not jarring, caption pace, real editor and terminal feel,
  proof line findable in time, hierarchy and contrast obvious, counts
  readable before narration moves on, nothing moving that should be
  still, recap matching the opening predictions, exercise clear, and
  anything a student would rewind or complain about.
- Do fix any problem found and rewatch the affected segment at normal
  speed, or accept it with a reason in the gate. A fix verified only by
  frame sampling has not passed the watch.
- Do not watch at double speed, muted, without captions, or only the
  segments already known to be good. The watch simulates the student,
  including the parts the producer is tired of.

## Re-render rule (G27)

- Do rerun every affected gate item on the new file after any re-render,
  re-encode, audio normalisation, caption retime or thumbnail change,
  and record the new values with the new hash.
- Do treat "affected" broadly. New audio affects loudness, silences,
  captions, alignment and joins. New visuals affect overflow, stillness,
  alignment frames and the learner watch. A timing shift anywhere
  affects everything downstream of it.
- Do record renders made and items rerun, or state "single final
  render" when true.
- Do not carry any check over from an earlier render unexamined, and do
  not update the master file after the gate is signed without reopening
  the gate.

## Scorecard and continuous improvement (G33, G34)

- Do score the finished video against the rubric, 1 to 5 per criterion
  with one line of evidence each: teaching, demo honesty and strength,
  presentation, audio and captions, process. Score the plan at
  storyboard gate and the script at critic pass the same way; anything
  under 3 is fixed or explicitly accepted with a reason.
- Do write the scorecard against the previous video, criterion by
  criterion: what improved, what regressed or stayed weak, previous
  shortfalls carried in and whether each was fixed, register entries at
  risk and whether each rule held, gate result, learner-watch summary.
  The presentation score must cite the watch notes and the alignment
  report, never frame QC alone.
- Do list open improvements for the next video in priority order and
  carry them into the next brief, citing register entry IDs. Read the
  register and previous scorecards before storyboarding the next video.
- Do make a lesson permanent in the production skill only after the
  finished video passes the learner-view watch. Mark superseded lessons
  superseded in the register, the improvement check, the scorecard and
  the skill in the same edit.
- Do fold in viewer signals only when analytics or comments exist:
  impressions, click-through rate, average view duration, retention dips
  at chapter boundaries, traffic source, at 7 and 28 days. State the
  sample size and draw no conclusions from tiny samples. Until then, do
  not invent audience data.

## Acceptance criteria

QC passes only when all of the following hold:

- [ ] Gate copied into the QC report with master file name, SHA-256,
      duration and date; every item G01 to G49 evidenced with a file,
      timestamp, measured value, grep result, script output or watch
      notes; no blank fields; no assertion-only evidence.
- [ ] Exceptions listed with gate item, register entry, reason and who
      accepted; Canon-needed exceptions recorded as needing Canon.
- [ ] Package, audio, thumbnail and caption validators run on the final
      files with outputs filed; thumbnail text legible at 168 pixels
      wide by human verdict; every validator flag fixed or justified.
- [ ] Overflow audit filed panel by panel at full size, including reveal
      states, sample frames and thumbnail; zero text crossing borders,
      overlapping or sitting in the caption zone.
- [ ] Blind visual pass completed by a fresh reviewer without producer
      notes; findings reconciled against manifest verdicts; reopened
      rows re-verdicted.
- [ ] Learner-view watch completed at normal speed with captions on,
      opening, transition, demo result and recap at minimum, timestamps
      and student-view notes filed; problems fixed and rewatched or
      accepted with a reason.
- [ ] Re-render rule honoured: affected items rerun on the final hash,
      renders and reruns recorded, no check carried over unexamined.
- [ ] Scorecard written against the previous video with rubric scores
      and evidence, presentation citing watch notes and alignment
      report; register updated same day for any new mistake; open
      improvements carried into the next brief in priority order.
- [ ] Result stated as pass, fail, or pass with accepted exceptions.
      A fail blocks publishing. No exceptions, no blanks, no upload
      until the gate passes.

## G47 validators

- Package validator: title, description at or under 5,000 characters with no rejected characters, chapters valid, disclosure present, SRT monotonic, thumbnail at least 1280x720.
- Audio QC: loudness about -16 LUFS on the final master, true peak at or below -1 dBTP, long silences explained.
- Thumbnail audit: legible at 168 px wide, checked on a small-size contact sheet.
- Caption QC: cue length and reading-speed flags reported; timing correctness and line readability are separate verdicts.
- Retention is diagnostic only after about 100 views. No universal retention target for long lectures, and no format verdict from views alone.

## G49 ceiling-and-refusal gate (M37)

Checked before training on any training video:

- Base-ceiling probe on 30 to 50 development rows held out from training, never the frozen test, exact prompt and temperature 0, with slice, rows, score and date recorded, or a disclosed zero-cost skip.
- Probe at or above about 85 percent: redesign or reframe route recorded before training, or owner approval to train the original design.
- Prediction locked after the probe and unchanged after tuned scores.
- Traps shown means refusal examples in training, counts disclosed, traps separate from headline.
- Interval including zero stated as improvement not conclusive in title, narration, recap and description.
- Mark not applicable with reason for non-training videos and videos published before adoption.

## Blind-pass addendum

A blind visual pass, frames reviewed as a learner without script knowledge, is required before publishing. Known defect list:

- Empty highlight box before its content, or a panel blank while narration speaks.
- Images revealed as a vertical slice instead of fading in whole.
- Partial-word text slices.
- Demo framing where captions cover terminal prompt or output; unlabelled overlays.
- Bars without values on the bar; unlabelled budget or summary bars.
- Highlight boxes not covering the whole narrated section including labels.
- Colour count above black plus two accents in one board state.
- Flickering or misaligned drawn lines.

Reconcile blind-pass findings against manifest verdicts. A blind finding on a row marked pass reopens that row.
