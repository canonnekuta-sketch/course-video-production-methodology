# LedgerLite improvement and mistakes register

Created 2026-12-09 at Canon's request, before 5.5 production, so mistakes are
tracked in one place and not repeated. This register is the memory of the
system. The pre-publish gate in `pre-publish-gate.md` is the enforcement.
The loop that uses both is in `continuous-improvement-check.md`.

## How to use this register

- Read the whole register before storyboarding any new video. Cite the entry
  IDs that the new video is at risk of repeating in its storyboard brief.
- Every entry has four parts: what happened, the cause, the permanent rule,
  and the pre-publish check that verifies the rule with evidence. A check
  that produces no evidence (a file, a timestamp, a measured value, a grep
  result, a frame tile) does not count as done.
- When a new mistake or regression is caught, add an entry the same day,
  before publishing if it was caught before publishing. Record the video,
  the date, and where it was caught: storyboard, critic pass, frame QC,
  learner-view watch, upload, or by Canon after publishing. Entries caught
  by Canon after publishing are the most expensive kind and must say so.
- When a lesson is superseded, do not delete it. Mark it superseded, name
  what replaced it, and make sure no scorecard or skill still teaches the
  old lesson as current. See M11.
- Status meanings: Closed means the rule is in place and verified on a later
  video. Open means the fix has not landed yet and the next video must carry
  it. Guarded means the failure has not shipped, but the route to it is real
  and the check exists to keep it that way.
- No em dashes in any deliverable. This applies to this register too.

## M01. Channel handle in the slide footer

- First seen: 5.2 first upload, 2026-12-08. Caught by Canon after upload.
  The original upload was deleted and replaced with a no-handle version.
- What happened: the slide footer read "THE SYSTEMS CUT, @CanonNekuta" on
  every panel. Canon asked for the handle to be removed from the slides.
- Cause: the footer template carried the handle by default, and frame QC at
  the time checked overflow and contrast, not footer content against an
  explicit no-handle rule. The 5.2 QC report even recorded the footer text
  without flagging it.
- Permanent rule: no channel handle on slides, thumbnail, or any on-screen
  text. Footer brand only, never spoken. The footer string is fixed in the
  template and reviewed whenever the template changes.
- Pre-publish check: grep the script, storyboard, captions, YouTube package
  and slide source for the handle string and for "@", and inspect footer
  crops from at least three rendered panels plus the thumbnail. Evidence in
  the QC report: the grep commands and their empty results, and the frame
  file names inspected. Verified clean on 5.3 and 5.4.
- Status: Closed. Gate items G08, G30.

## M02. Global slide pan and zoom added to pass freeze detection

- First seen: 5.3 and 5.4 as published, 2026-12-08 and 2026-12-09. Caught
  by Canon watching the published videos: the slideshow was moving all over
  the screen. Both videos were re-rendered with locked still slides.
- What happened: freeze detection flagged static teaching panels. A gentle
  push-in zoom (1.0 to 1.02 in 5.3, 1.0 to 1.03 Ken Burns in 5.4) and frame
  drift were applied to whole panels, so titles, text, graph and footer
  shifted and edges cropped in and out while students were trying to read.
- Cause: a diagnostic metric was treated as a quality gate, and the repair
  optimised for the metric instead of the learner. A still slide with
  narration is correct for teaching; the metric cannot tell the difference.
- Permanent rule: no global pan, zoom, drift, Ken Burns, crop animation or
  whole-frame motion of any kind. Slide frame, title, footer and body text
  stay in exactly the same position for the whole panel. Motion only where
  it teaches: diagram tokens, graph highlighting, row reveals, highlighted
  diff, stable proof-line callouts, clock and progress indicator. Freeze
  detection is a diagnostic that is reported honestly, never a reason to
  move the slide.
- Pre-publish check: frame tiles at one frame per second for at least two
  20-second stretches, one early slide panel and one demo panel, confirming
  title, footer and text positions do not move. Evidence: tile file names
  with their time ranges, plus the freeze detection result reported as-is,
  including flagged still panels. See the motion-fix notes in the 5.3 and
  5.4 folders for the accepted pattern.
- Status: Closed for the rule, verified in the still re-renders. Gate
  items G09, G10, G26.

## M03. Rendered fake terminal instead of a real editor and terminal

- First seen: 5.2, 5.3 and 5.4 as published. Caught by Canon on
  2026-12-09: the embedded rendered version feels like a fake terminal to
  students, even though the log text inside it was real.
- What happened: demo scenes were rendered imitation editor and terminal
  panels (split editor and terminal, typing-style reveal, callout zooms)
  rather than recordings of a real editor and a real terminal.
- Cause: it was assumed no recording route existed in this setup, so the
  rendered panel was improved video after video instead of the recording
  route being proven. The route did exist: VS Code with integrated terminal
  recorded under Xvfb, proven in the 5.3 and 5.4 motion fix.
- Permanent rule: demo and edit scenes are real screen recordings of a real
  editor and a real terminal, windows fixed in frame, no camera pan or zoom
  over them. Scene flow: still teaching slide, then real editor for the
  edit, then real terminal running the real command, then back to a still
  slide for table, mechanism and recap. Rendered imitation panels are a
  regression even when the log text in them is real. Never type fake output
  or paste logs into a terminal.
- Pre-publish check: for each demo scene, record the recording route used
  and save a sample frame showing the real editor or terminal. Evidence:
  sample frame file names per demo scene, and the learner-view watch notes
  confirming the demo reads as a real workspace. If no recording route is
  available for a future video, that is an exception needing Canon's
  approval before production, not a silent fallback.
- Status: Closed for the rule, verified in the 5.3 and 5.4 still masters.
  Gate items G13, G14, G24.

## M04. Drab slide palette with weak contrast and hierarchy

- First seen: slide look and feel across 5.2 to 5.4. Raised by Canon on
  2026-12-09, who asked for a slide look-and-feel refresh for 5.5. The
  design work itself is separate from this register.
- What happened: the inherited palette reads drab on screen, with weak
  contrast between text levels and weak visual hierarchy, so titles, body
  text, proof lines and footer do not separate clearly at a glance.
- Cause: the template palette was inherited and reused without a contrast
  or hierarchy check. Frame QC checked for overflow, not for whether a
  student can tell what matters most on the panel within two seconds.
- Permanent rule: slide colours come from named palette tokens, not ad hoc
  values. Every text level meets a measured contrast ratio against its
  background (at least 4.5 to 1 for body text, at least 3 to 1 for large
  titles and proof lines). Hierarchy is designed, not implied: title, body,
  proof line, table and footer each have a distinct size, weight or colour
  treatment, and the proof line is the most prominent element on a result
  panel. Palette changes are reviewed on rendered frames, not on swatches.
- Pre-publish check: record the palette token values used, the measured
  contrast ratio for each text level, and rendered sample frames of a title
  panel, a mechanism panel, a proof panel and the thumbnail at small size.
  Evidence: token list, ratio numbers with the tool or calculation used,
  and frame file names. The learner-view watch must include one line on
  whether hierarchy was obvious without effort.
- Status: Open. The 5.5 refresh must land this and be verified on rendered
  frames before the full render. Gate items G05, G11, G24, G30.

## M05. Turn and phrase caption timing instead of word alignment

- First seen: 5.2 (turn-based timing, cues drifting by a second or so inside
  a turn), 5.3 and 5.4 (phrase timing from measured narration turns). Still
  the weakest rubric criterion three videos running.
- What happened: captions were timed by distributing text across measured
  narration turns, then phrases, instead of aligning words to the actual
  voice. Cues can lead or lag the spoken words.
- Cause: word alignment with faster-whisper needs a model download that
  needs approval. The approval timed out in 5.3 (requested mid-production)
  and again in 5.4 (requested at storyboard stage). See M09.
- Permanent rule: word-aligned captions are the standard. Phrase timing is
  a disclosed fallback, never the plan. If the fallback is used, the QC
  report and scorecard say so plainly and the item stays first in the open
  improvements list. Do not claim alignment that was not measured.
- Pre-publish check: record the alignment method actually used, the tool
  and model if word aligned, cue count, and a spot check of at least three
  cues against the audio at their timestamps (start, middle, end of video).
  Evidence: method line, cue count, spot-check timestamps with the spoken
  words heard. A claim of word alignment without the tool and model named
  fails the gate.
- Status: Closed 2026-12-11. Canon approved the word-level transcription
  model download. Pipeline: narration-screen-alignment skill
  scripts/word_align.py, faster-whisper 1.2.1 with
  Systran/faster-whisper-small.en revision
  d1d751a5f8271d482d14ca55d9e2deeebbae577f (model.bin sha256 verified
  against the Hugging Face LFS hash), transcript tokens aligned to the
  ground-truth script/SRT wording, word-timestamps.json plus word-aligned
  SRT per video. Word-level alignment is required for every future video;
  phrase timing is no longer an accepted fallback without Canon approval.
  Gate items G02, G20, G21, G46.

## M06. Dense log panels

- First seen: 5.3, where some log panels were dense enough to score
  presentation down. Fixed in 5.4 with sparse proof panels.
- What happened: result panels showed large blocks of log text. Students
  had to hunt for the lines that prove the claim while narration moved on.
- Cause: completeness was valued over readability. The full log belongs in
  the evidence folder; the panel only needs the proof.
- Permanent rule: a result panel shows the proof lines plus a count
  summary, nothing more. Full logs live in evidence and are pointed to.
  One idea per panel, large sparse text, readable while listening. Proof
  lines are highlighted or called out with a stable callout on a still
  slide.
- Pre-publish check: inspect every result panel frame and count the log
  lines shown; each panel must show proof lines and a summary only.
  Evidence: panel numbers inspected, lines shown per panel, and the
  evidence file holding the full log for each run.
- Status: Closed, verified in 5.4. Keep checking, density creeps back when
  a result is complicated. Gate item G12.

## M07. Graph edges crossing, labels under captions, label overflow

- First seen: 5.3 (crossing graph edges, node labels at risk of sitting
  under caption text). 5.4 fixed the layout with a layered graph, and frame
  QC still caught a reconciliation label overflow before final encode.
- What happened: dependency graph edges crossed in places, making the
  structure harder to follow, and labels could collide with the caption
  area or overflow their nodes.
- Cause: graph layout was generated without a reserved caption-safe area
  and without a label-fit check at final render size.
- Permanent rule: layered graph layout with crossing edges minimised by
  design, a caption-safe band kept clear of all labels and proof lines,
  and every label checked for fit at 1920x1080 before final encode.
- Pre-publish check: inspect the graph panel frames with captions burned
  or overlaid as the viewer will see them. Evidence: frame file names,
  confirmation that no label sits under caption text, no label overflows,
  and any layout fix applied is named. Overflow found in QC is recorded,
  not silently fixed, so the pattern stays visible.
- Status: Closed for layout, guarded for overflow. Gate item G12.

## M08. Demo not verified to run in this sandbox before scripting

- First seen: 5.2. The cloned public LedgerLite repository failed an
  execution-risk check after cloning and was not built; a fresh demo
  project had to be written for the lesson. Standard Gradle worker
  processes also cannot connect back in this sandbox, which forced the
  declared-task substitution in 5.2, 5.3 and 5.4.
- What happened: the lesson was planned around a demo that had not been
  proven to run in this environment. The script, storyboard and claims had
  to be rebuilt around what actually runs here.
- Cause: feasibility was assumed from the topic instead of measured. The
  sandbox has real limits (worker processes, recording route, downloads)
  that only show up when the exact demo is run end to end.
- Permanent rule: feasibility first. Before the script is locked, run the
  exact demo, with the exact commands, in this sandbox, through every
  state the lesson will claim, with repeats. If a state cannot be produced
  here, change the lesson to one that can, or disclose the substitution
  and design the claim so the substitution does not weaken it. Test task
  caching, parallel execution and daemon behaviour were set aside for 5.4
  for exactly this reason; that discipline is the rule, not the exception.
- Pre-publish check: the QC report lists every claimed state with its
  measured counts, repeat count, and the evidence log file for each run,
  all produced before or during production from the same demo shown on
  screen. Evidence: counts table, log file names, and the date feasibility
  was proven relative to script lock. A claim with no log file fails.
- Status: Closed as a process rule since 5.4 (feasibility at four modules,
  rehearsal at thirteen before scripting locked). Gate items G01, G15, G16.

## M09. Approval-dependent downloads requested too late, then timed out twice

- First seen: 5.3, where the faster-whisper model download approval was
  requested mid-production and timed out, so captions stayed phrase-timed.
  In 5.4 the request was made at storyboard stage, as the 5.3 lesson
  required, and it timed out again.
- What happened: a production step depended on an approval that was not in
  hand when the step arrived. The fallback was used and disclosed both
  times, but the improvement slipped two videos running.
- Cause: first, late requesting. Second, requesting early is not enough
  when the approval itself can time out and there is no standing approval
  or proven alternative route.
- Permanent rule: list every approval-dependent item (downloads, account
  verifications, uploads) at storyboard stage, request them then, and
  record the outcome with dates. If an approval times out, disclose, use
  the fallback, and do not stall production. If the same approval times
  out twice, escalate to Canon for a standing approval instead of
  requesting a third time in the same way.
- Pre-publish check: the QC report lists each approval-dependent item,
  when it was requested, and whether it landed, timed out, or was covered
  by a standing approval. Evidence: request dates and outcomes, and the
  fallback actually used for anything that did not land.
- Status: Open for the faster-whisper model. Escalated: word-aligned
  captions need Canon's standing approval or a different proven route.
  Gate items G02, G03.

## M10. Custom thumbnail blocked by phone verification at upload

- First seen: 5.3. A custom 1280x720 thumbnail was produced and packaged,
  but custom thumbnail upload was blocked by YouTube phone verification,
  so a YouTube-generated thumbnail is in place. The same block applied to
  5.4. In 5.2 there was no custom thumbnail at all.
- What happened: the thumbnail work was done, but an account-level
  verification gate was only discovered at upload time, when it could not
  be cleared without Canon.
- Cause: upload-time account requirements were not checked before
  production. The package assumed the upload route would accept everything
  prepared.
- Permanent rule: check account-level upload requirements (phone
  verification for custom thumbnails, external link verification, caption
  track upload) before production or at storyboard stage, and record which
  ones need Canon. Prepare the thumbnail anyway so it is ready the moment
  verification clears, and say plainly in the package when a generated
  thumbnail is standing in.
- Pre-publish check: the YouTube package states thumbnail status honestly:
  custom thumbnail file name and dimensions, whether it was accepted, and
  if not, the exact blocker and whose action clears it. Evidence: package
  line, thumbnail file name, and the upload outcome recorded after the
  unlisted upload, not assumed before it.
- Status: Open. Phone verification needs Canon. Gate items G03, G30, G31.

## M11. A repair promoted to a template lesson, then superseded

- First seen: 5.3 scorecard ("gentle frame motion is part of the render
  template from the start, not a repair") and 5.4 scorecard ("slow zoom
  plus frame drift is the template now"). Both lessons were reversed by
  Canon's feedback on 2026-12-09. See M02.
- What happened: a fix for a metric was written into scorecards as a
  permanent process improvement, so the next video inherited the mistake
  deliberately and stronger. The 5.4 template drifted more than 5.3, not
  less, because the lesson said the motion had to be strong enough to pass
  freeze detection at -60dB.
- Cause: the lesson was recorded before anyone had watched the result as a
  learner. Process lessons were treated as settled once written.
- Permanent rule: a process change becomes a template rule only after the
  finished video has passed the learner-view watch. Until then it is a
  hypothesis and is labelled as one in the scorecard. When a lesson is
  superseded, mark it superseded in the scorecard, the improvement check
  and the skill in the same edit, naming the replacement rule. Never leave
  a superseded lesson standing as current advice.
- Pre-publish check: grep the scorecard, improvement check and skill for
  the superseded wording and confirm each occurrence is marked superseded
  or removed. Evidence: grep results, and the learner-view watch notes
  that justify any new template rule being adopted.
- Status: Closed for the motion lesson. The general rule stands. Gate
  items G33, G34.

## M12. Scorecard rewarded presentation that failed the learner view

- First seen: 5.3 and 5.4. Presentation scored 4 to 5 in critic reviews
  and scorecards while the published videos had moving slides and a
  fake-feeling terminal, both spotted by Canon watching at normal speed.
- What happened: frame-level QC and rubric scoring checked panels as
  stills: overflow, contrast, footer, density. Nobody watched the rendered
  video the way a student watches it, so motion and feel, the two things
  Canon flagged, were invisible to the checks that were run.
- Cause: the rubric measured what was easy to inspect frame by frame.
  Presentation quality in time (stillness, transitions, demo realism,
  caption pace) had no check.
- Permanent rule: presentation is scored only after a learner-view watch
  of the rendered video at normal speed: the opening, one slide-to-demo
  transition, one demo result, and the recap. The scorecard presentation
  score must cite those watch notes. A high presentation score with no
  watch notes is invalid.
- Pre-publish check: watch notes recorded in the QC report with timestamps
  for the four segments and one line each on what a student would notice:
  stillness, readability while listening, demo realism, caption pace,
  hierarchy. Evidence: timestamps, segment names, and the notes
  themselves. Any problem found is fixed or explicitly accepted with a
  reason before publishing.
- Status: Closed as a rule, first full application is 5.5. Gate items
  G23, G24, G25, G33.

## M13. Recorded take with wrong counts

- First seen: guarded. No wrong-count take has shipped. The risk became
  real when demo scenes became real recordings in the 5.3 and 5.4 motion
  fix, where recorded counts were verified from end frames before the
  masters were accepted.
- What happened: nothing published. The failure mode is a recorded run
  whose counts differ from the measured evidence (warm cache, wrong edit,
  stale state), edited into the video because it looks right.
- Cause: real runs vary with machine state. A take is evidence only if its
  end state is checked against the claim, not assumed from the script.
- Permanent rule: every recorded take is verified from its end frame
  against the evidence counts before assembly. If a recorded run gives
  different counts, stop and report. Never edit around it, never retype
  output, never use a take whose counts were not read.
- Pre-publish check: a take table in the QC report: scene, command shown,
  counts read from the end frame, counts in the evidence log, match yes or
  no. Evidence: end frame file names and the log file for each state.
- Status: Guarded. Gate item G14.

## M14. Caption cue ending after the video ends, and caption overlap

- First seen: 5.3 still master, 2026-12-09. Duration 782.7 seconds against
  783.3 published, and the last caption cue ends 0.1 seconds after the
  video ends. Earlier, 5.3 frame QC also found one caption overlap, fixed
  before final encode.
- What happened: re-rendering to a slightly shorter duration invalidated
  the caption end time, which had been correct for the published master.
  Caption timing checks done on an earlier render were carried over
  without being rerun on the final file.
- Cause: caption checks were treated as a property of the caption file
  alone, when the real check is captions against the final video duration
  and against each other.
- Permanent rule: on the final master, the last caption cue ends before
  the video ends, no cues overlap, and cue count and timing method are
  recorded. Any re-render, however small, reruns the caption checks on the
  new file. The same applies to chapters, loudness and freeze results:
  checks belong to a specific file hash, not to the video in general.
- Pre-publish check: ffprobe duration of the final master, last cue end
  time from the SRT, the difference between them, and an overlap scan of
  all cues. Evidence: the three numbers and the master file name and hash
  they belong to.
- Status: Open until the 5.3 still master caption end is corrected or
  accepted in writing. The rule applies to 5.5 from the start. Gate items
  G21, G27.

## M15. Missing glyph and label defects found late in frame QC

- First seen: 5.3 frame QC found a missing checkmark glyph and one caption
  overlap. 5.4 frame QC found a reconciliation label overflow. All were
  fixed before final encode, which is the system working, but late.
- What happened: characters and labels that looked fine in source rendered
  wrong at final size: a glyph the font does not have, a label too wide
  for its node.
- Cause: source text was checked, rendered frames were checked last.
  Font coverage and label fit only exist in the render.
- Permanent rule: render one sample frame of every panel type early, at
  final size and final font, before the full render. Check glyphs,
  symbols, label fit and caption-safe areas there. Frame QC after the full
  render then confirms, instead of discovering.
- Pre-publish check: sample frame file names per panel type, inspected
  before full render, plus final frame QC results. Evidence: frame names,
  inspection date relative to final encode, and any defect found and fixed
  named in the QC report.
- Status: Guarded. Gate items G05, G12.

## M16. Declared-task substitution for the standard compile task

- First seen: 5.2, carried through 5.3 and 5.4. Gradle worker processes
  cannot connect back in this sandbox, so compilation runs in process
  through a declared cacheable task instead of compileJava or
  compileKotlin.
- What happened: the demo is not the standard task a student will run.
  In 5.3 the declared ABI snapshot input is the mechanism being taught; in
  5.4 the serialisable declared task strengthens the configuration cache
  claim. Both were disclosed on screen and in the limits section.
- Cause: sandbox limitation, not a choice. The mistake to avoid is letting
  the substitution quietly change what is being claimed.
- Permanent rule: state the substitution plainly in the video before the
  first run it affects, design the lesson so the substitution does not
  weaken the claim, and name in the limits section what would differ on
  the viewer's machine. If a future topic cannot survive the substitution
  honestly, pick a different topic.
- Pre-publish check: the QC report names the substitution, the panel or
  timestamp where it is disclosed on screen, and the limits wording.
  Evidence: panel number or timestamp, and the script line quoted.
- Status: Open as a standing limitation, handled correctly so far. Gate
  item G17.

## M17. Wall seconds and sped-up takes treated as proof

- First seen: 5.2 to 5.4. Wall seconds are dominated by Gradle startup
  with the daemon off and vary between repeats (for example 5.3 private
  repeats at 11.92, 42.58 and 26.05 seconds for identical counts). In the
  motion fix, the 5.3 public-run take was sped up 1.31x and the 5.4
  cold-run take 1.38x to fit their panels.
- What happened: seconds look like evidence and are not, in this setup.
  Speeding a take up changes what the visible clock means unless it is
  disclosed.
- Cause: timing is the natural way to show a cache working, so it creeps
  into claims and visuals even when the counts are the real proof.
- Permanent rule: task counts and proof log lines are the proof. Seconds
  are background, labelled noisy in narration before any timing appears on
  screen. Any take played at other than real speed is recorded in the QC
  report with its speed factor, and the on-screen clock must not imply
  real elapsed time for a sped-up take.
- Pre-publish check: grep the script for second-based claims and confirm
  each is framed as noise, and list every take with its playback speed.
  Evidence: grep result, take list with speed factors, and the narration
  line that warns about seconds with its timestamp.
- Status: Guarded. Gate items G15, G18.

## M18. On-screen command differs from the evidence command

- First seen: 5.3 and 5.4 motion-fix notes. The terminal command typed on
  screen omits --console=plain, which is set by a shell alias in the
  recording environment. The evidence logs were produced with the flag.
- What happened: a student copying the on-screen command gets different
  console output formatting from the evidence, and the invocation
  environment is invisible on screen.
- Cause: the recording environment was tuned for clean output, and the
  tuning was documented in the fix note but not surfaced where a student
  or reviewer would see it.
- Permanent rule: the command shown on screen is the command behind the
  evidence, or every difference (alias, flag, working directory,
  environment) is recorded in the evidence README and the QC report. One
  command throughout a demo where the lesson depends on it, as in 5.4.
- Pre-publish check: compare the typed command in a sample terminal frame
  against the evidence README invocation line, flag by flag. Evidence:
  sample frame name, both command strings quoted in the QC report, and
  differences explained or none.
- Status: Guarded. Gate item G16.

## M19. Weak teaching structure and missing chapters

- First seen: 5.2. Problem-first opening with no explicit prediction goal,
  misconception only implicit, recap without exercise, no chapters, and a
  YouTube-generated thumbnail. Fixed in 5.3 and held in 5.4.
- What happened: a correct demo was presented without the teaching
  structure that makes it a lesson: learning goal, definitions at first
  use, mechanism before results, prediction before each result,
  misconception named and corrected, recap, practice exercise, chapters.
- Cause: the demo was the product; the teaching wrapper was added when
  Canon set the standard that clarity matters more than length.
- Permanent rule: the teaching structure is standard for every video, and
  chapters come from real panel start times in the final master. Length
  is allowed to grow for mechanism, never for padding.
- Pre-publish check: storyboard and critic scores against the rubric
  before voice generation, chapter timestamps checked against the final
  master, and the description chapter list quoted in the package.
  Evidence: critic review file, chapter list with timestamps, and any
  rubric criterion under 3 with its fix or accepted reason.
- Status: Closed, held for two videos. Gate items G04, G06, G29.

## M20. Secrets, personal paths and notifications in real recordings

- First seen: guarded. No incident. The risk arrived with real editor and
  terminal recordings in the 5.3 and 5.4 motion fix, where editor setup
  had to be specified: large font, clean workspace folder name, no email
  addresses, tokens, signed-in sessions, notifications or personal paths.
- What happened: nothing published. A real desktop can show far more than
  a rendered panel ever could.
- Cause: rendered panels only contain what was put in them. A recording
  contains whatever the environment shows.
- Permanent rule: recording environment is prepared before capture: clean
  workspace name, notifications off, no signed-in sessions visible, no
  personal paths in prompts or title bars. Grep checks cover text
  deliverables; frame inspection covers recordings.
- Pre-publish check: inspect sample frames from every recorded scene for
  emails, tokens, paths, notifications and session indicators, and grep
  script, storyboard, captions and package for email and token patterns.
  Evidence: frame names inspected and grep results, both recorded.
- Status: Guarded. Gate items G08, G13.

## M21. Voice cost estimated, exact charge unreadable

- First seen: 5.2, 5.3 and 5.4. The Fish Audio key lacks billing scope, so
  exact spend cannot be read. Costs were estimated from script bytes at
  the handover rate (roughly 0.11, 0.14 and 0.12 dollars).
- What happened: spend reporting rests on an estimate. The discipline
  (one narration pass plus small fixes) held, but the number is not
  measured.
- Cause: connector key scope. Not fixable from production.
- Permanent rule: one narration pass plus small fixes, script bytes
  recorded, estimate method stated, and no exact figure claimed. Voice is
  generated only after storyboard and critic passes, because it is the
  expensive step to redo.
- Pre-publish check: QC report records script word and byte counts, pass
  count, model, voice and speed, and the estimate with its rate.
  Evidence: those numbers, quoted from the production log.
- Status: Guarded. Gate item G07.

## M22. Replacement publishing order when fixing a published video

- First seen: 5.2 handle fix (original deleted, corrected version
  uploaded) and the 5.3 and 5.4 still-master replacement plan,
  2026-12-09.
- What happened: fixing a published video risks a gap in the playlist,
  broken links, or the wrong version being public during the swap.
- Cause: replacement is a publishing operation, not just a render. It was
  improvised the first time.
- Permanent rule: upload the corrected version unlisted first, run the
  full gate on it, make it public and add it to the playlist in the right
  position, verify the watch page (description, chapters, captions,
  disclosure line), and only then delete the replaced version. Record both
  URLs and the order of operations.
- Pre-publish check: package or QC note lists old URL, new URL, playlist
  position, watch-page verification result, and deletion of the old
  version as the last step. Evidence: URLs and verification notes with
  dates.
- Status: Guarded. Gate item G32.

## Open items carried into 5.5

In priority order, from the entries above:

1. M04 palette refresh: land the new look and feel, verify contrast and
   hierarchy on rendered frames before the full render.
2. M05 and M09 word-aligned captions: needs Canon's standing approval for
   the model download or a proven alternative route, settled before voice
   generation.
3. M10 and M09 account verifications: phone verification for custom
   thumbnails needs Canon; check before production, not at upload.
4. M14 caption end correction on the 5.3 still master, or written
   acceptance, so the register does not carry a known defect silently.
5. M16 declared-task substitution: disclose as before, design the 5.5
   claim so it does not weaken.
6. Viewer signals from 5.1 to 5.4 analytics and comments, once available,
   folded into this register as evidence, not invented.

## Update after 5.5 production, 2026-12-09

- M04 closed. Midnight Indigo deck landed in 5.5, chosen from three
  rendered directions, contrast ratios measured and recorded in
  ledgerlite-5-5/slide-style-guide.md.
- M05 and M09 still open. Faster-whisper model download approval was
  requested early in 5.5 production and timed out again. Captions are
  phrase-timed and disclosed. Do not retry the download without Canon
  approval.
- M10 still open. 5.5 thumbnail produced; custom thumbnail upload still
  needs Canon phone verification.
- M13 guarded instance in 5.5: first declare take failed because typed
  newlines landed literally in build.gradle and the error showed a
  personal path. End-frame check caught it, state was restored, editor
  auto-closing disabled, takes re-recorded. Rule confirmed: verify every
  take end frame before compositing.
- Second M13 instance in 5.5: warm-cache baseline take, cold run restored
  from cache because the cache path cleared was not the recording user
  cache. Learner-view tile caught it; full sequence re-recorded from a
  verified empty cache. Rule added: verify the cold run frame itself,
  not only the take end frame, and clear the cache at the recording
  environment path.

## M23. Text overflowing or escaping its box

- First seen: design-sample misconception panel on the palette contact
  sheet, flagged by Canon on 2026-12-09 ("make sure there are no text
  sliding or overflowing out of their boxes, I saw a few"), then confirmed
  across the 5.5 production panels in the Vivid Paper audit the same day.
- What happened: the rule card body wrapped to a third line and overlapped
  the small mono text near the card bottom. The same defect class was in
  the video itself: title code-card last row below the card border,
  mechanism card body lines ("dependency outputs") below the card, graph
  panel last text line touching the footer rule, table legend chips
  crossing the footer rule, and the fourth limits card covering the
  footer. Paper QC and contact tiles at small size had not caught them.
- Cause: fixed card heights and fixed text positions with no measured
  wrap-to-fit check. Wrapped line counts were assumed, not measured, and
  panels were inspected as small tiles rather than full-size frames.
- Permanent rule: every panel state, including reveal steps, is rendered
  at 1920x1080 and inspected full size before the master render. Text is
  measured and wrapped to its container; card height, font size or
  spacing changes until text sits inside with comfortable padding. No
  text touches or crosses a border, overlaps another text element, sits
  in the caption zone, or covers the footer. Headings shrink to fit.
  Sample panels follow the same rule as production panels.
- Pre-publish check: panel-by-panel overflow audit list in the QC notes
  naming every panel and reveal state checked, each overflow found and
  the fix applied, plus full-size sample frames of any panel that
  overflowed, after the fix. Evidence: audit list and frame files.
- Status: Guarded. Gate item G35. Fixed in the 5.5 Vivid Paper master,
  2026-12-09.

## Update after Vivid Paper correction, 2026-12-09

- Canon chose Vivid Paper from the contact sheet, superseding Midnight
  Indigo as the deck direction. M04 stays closed; the chosen palette
  changed, the drab-palette defect did not return.
- M23 added above. The 5.5 corrected master re-skins every panel, graph,
  table, callout and thumbnail to Vivid Paper and fixes all audited
  overflow. Narration, captions, claims, chapters, duration and demo
  takes unchanged.

## M24. Pager swallows terminal commands; composite speed from whole-file duration

- First seen: 5.1 Vivid Paper rebuild, 2026-12-09. Caught in take
  end-frame QC and the composite report before the master was accepted.
- What happened: git diff in the VS Code terminal opened a pager, so
  the follow-up git diff --stat was typed into the pager and errored.
  Separately, the composite script computed playback speed from the
  whole source file duration for a clip taken from the published
  master, giving 21.81x instead of 1.00x for the CI wait clip.
- Cause: terminal takes assumed commands return to a prompt, and the
  composite assumed every source file is one take.
- Permanent rule: use git --no-pager in recorded terminal takes, and
  verify every take end frame. Composite speed is computed from the
  trimmed segment length, and the composite report speeds are read
  before the master is accepted; any speed far from the planned
  factor stops the line.
- Pre-publish check: take end frames inspected, composite report
  speeds quoted in QC notes. Evidence: 5.1 vivid-paper-qc.md demo
  source list with speed factors.
- Status: Guarded. Gate items G14, G18.

## Update after 5.1 Vivid Paper rebuild, 2026-12-09

- Vivid Paper is the house style for the sequential 5.1 to 5.4
  rebuild. 5.1 done first: still slides, real VS Code config, edit
  and diff, genuine original CI wait clip, proof-line evidence
  slides, chapters and thumbnail added, narration and numbers
  unchanged. M23 audit found and fixed three overflows.
- Handover archives (raw takes zip, repo bundle) were not processed
  after the Drive listing failed an execution-risk check; text
  evidence was read as plain text. Revisit only with Canon approval.

## M25. Wrapped-line edit selection leaves the line tail behind

- First seen: 5.2 Vivid Paper rebuild, 2026-12-09. Caught in take
  end-frame QC before the after-edit run was recorded.
- What happened: the tax edit take selected the TaxCalc0.java line
  with Home then Shift+End. The line wraps in the editor, so the
  selection stopped at the visual line end and the tail
  "1000003L; }" stayed behind the typed replacement, leaving a
  syntax error on screen.
- Cause: selection keys act on visual lines when word wrap is on,
  not logical lines. The 5.1 edit lines did not wrap, so the method
  had worked there.
- Permanent rule: replace a whole editor line with line select
  (Ctrl+L in VS Code) or an equivalent logical-line selection, never
  Home plus Shift+End on a line that may wrap. Verify the edited
  file on disk and the take end frame before recording the run that
  depends on the edit. If the edit is wrong, restore the exact
  pre-edit file so cache state is unchanged, then re-record.
- Pre-publish check: take end frame shows the edited line complete
  with no duplicated tail, and the file on disk matches the intended
  edit. Evidence: 5.2 vivid-paper-qc.md panel 9 note.
- Status: Guarded. Gate item G14.

## Update after 5.2 Vivid Paper rebuild, 2026-12-09

- Part 2 of the sequential rebuild done: Vivid Paper still slides,
  real VS Code editor and terminal for setup, cold, rerun, clean,
  tax edit, after-edit and clean plus cache-off control, prediction
  and reporting proof callouts, chapters and thumbnail added,
  narration, captions, claims and numbers unchanged. Recorded counts
  matched the evidence exactly. Overflow audit found and fixed
  panels 4 and 13. M25 added above. Nothing uploaded.

## Lecturer standard from Canon feedback, 2026-12-10

Canon reviewed the first Free Fine Tuning video and said it overall looks
great, then set a lecturer standard for teaching videos. The entries below
record that standard as permanent rules. They apply to all future Free
Fine Tuning videos and to future LedgerLite videos where relevant.
Existing published videos are not rebuilt for this standard unless Canon
asks.

## M26. Teaching that assumes prior knowledge and never checks the goal

- First seen: Canon feedback on 2026-12-10 after reviewing the first Free
  Fine Tuning video. Caught by Canon at review, before that series was
  published.
- What happened: the presentation could move faster than a new student,
  with new screen elements appearing before they were explained, and
  without a clear statement at the start of what the whole work is trying
  to achieve, what success looks like, and a check at the end of whether
  it was achieved.
- Cause: production knowledge was treated as student knowledge. The
  storyboard and critic checks asked whether content was correct and
  complete, not whether a student meeting each element for the first time
  was told what it is, why it is there, and how it serves the goal.
- Permanent rule: present as a university lecturer teaching students.
  Never assume prior knowledge. Explain every new element on screen at or
  before its first appearance: code, file, command, number, label,
  diagram part, tool panel and result. Define terms in plain language at
  first use. State at the start what the whole work is trying to achieve
  and what success looks like. At the end, check explicitly whether that
  goal was achieved, using the measured result, and state what students
  should see if they follow the steps themselves.
- Pre-publish check: storyboard and script critic pass list every new
  screen element with the panel or timestamp where it is explained, and
  flag any element that appears before its explanation. QC records the
  opening goal wording, the closing achievement check, and the follow
  along expectation, each with panel numbers or timestamps. Evidence:
  critic review file, element list, and quoted opening and closing lines.
- Status: Open until verified on the next finished video. Gate items
  G36, G37.

## M27. Narration without a colour highlight on the exact area discussed

- First seen: Canon feedback on 2026-12-10 after reviewing the first Free
  Fine Tuning video. Caught by Canon at review.
- What happened: narration could refer to code, a line, a number or an
  area of the screen while the student had to find it unaided. A general
  panel or a vague callout does not focus attention on the exact item
  being taught.
- Cause: highlighting was treated as decoration or as a proof line
  callout only. There was no rule tying each narrated item to a visible
  highlight, and no check that highlight timing matched narration.
- Permanent rule: colour highlight the exact code, line, number or area
  being narrated, at the time it is narrated. Use shape plus colour, not
  colour alone, so the highlight survives colour vision differences and
  small screens. Use a consistent legend, explained at first use, and
  keep the same meaning for each highlight style through the video.
  Highlights must stay legible and must not cover the text they point to.
  Highlight to narration alignment is checked in the critic pass and again
  in QC on the rendered video.
- Pre-publish check: critic pass records a highlight plan mapping each
  key narrated item to its highlight style and panel. QC samples rendered
  frames or timestamps across the video, including at least one slide,
  one editor scene and one terminal or result scene where present, and
  confirms the highlighted area is the area being narrated, the legend
  was explained at first use, and no highlight covers text. Evidence:
  highlight plan, sample timestamps and frame file names, and any
  misalignment found and fixed.
- Status: Open until verified on the next finished video. Gate item G38.

## M28. Internal production detail and dense slides in student facing content

- First seen: Canon feedback on 2026-12-10 after reviewing the first Free
  Fine Tuning video. Caught by Canon at review.
- What happened: internal numbering such as video 0, chapter lists,
  production errors and AI procedures are production language, not
  teaching. Slide content also needs to be shaped for learning rather
  than completeness, with fewer words, a worked example and labelled
  diagrams.
- Cause: internal planning labels and process notes sat close to script
  and slide drafting, so they could leak into student facing content.
  Slides were checked for overflow and correctness, not first for whether
  a student can learn from them while listening.
- Permanent rule: no internal numbering, no chapter lists, no production
  errors and no AI procedures in slides or narration. Chapter timestamps
  belong in the description only. Disclose automated voice and typing,
  and any take played at other than real speed, only in the description
  and QC records, never as slide or narration content. Improve slide
  content for learning: fewer words, one idea per panel, a worked example
  before abstraction where the topic allows, and diagrams with every part
  labelled. For the Fireworks series, frame every video as Free Fine
  Tuning: Fireworks is running a free fine-tuning promotion through
  7 January for GLM-5.3-Flash and Inkling 2 Small, and we are testing it
  and showing how it works.
- Pre-publish check: grep script, storyboard, captions and slide source
  for internal numbering patterns, chapter list wording, production error
  language and AI procedure language, and inspect opening, worked example
  and closing panels full size for word density and diagram labels.
  Evidence: grep commands and results, panel numbers inspected, and the
  description disclosure line quoted from the package. For a Fireworks
  video, evidence also includes the Free Fine Tuning framing line with
  its panel number or timestamp.
- Status: Open until verified on the next finished video. Gate items
  G39, G40, G41.

## M29. Different voices inside one lesson

- First seen: Canon on 2026-12-10 in LedgerLite 5.6, asking why one
  lesson had different voices and to stick to one voice throughout.
  Pitch audit then found the same defect in 5.7, 5.8 and 5.9.
- What happened: narration turns were generated without an explicit
  Fish reference_id. The helper made reference_id optional with no
  default, QC recorded only "Sophia voice route", and pitch checks
  were claimed without per-turn numbers. Without a reference, Fish
  does not hold one voice across separate turn calls, so turn median
  pitch in 5.6 ranged about 100 to 219 Hz.
- Cause: the Sophia reference_id from the handover was never recorded
  in the connector doc, skill or QC, so batch production omitted it
  and nobody measured voice consistency across turn joins.
- Permanent rule: one high-quality voice across the whole video.
  Default for Canon teaching videos is Sophia, reference_id
  0efe38923c0b445ab09382e851ae1e30, model s3-pro, speed 0.9, passed
  explicitly on every turn. Switching to a new and improved voice is
  allowed only as a whole-video switch, justified with a comparison
  sample and flagged for Canon approval, never mixed within a video.
  Record reference_id, model and speed per turn in QC.
- Pre-publish check: measure median fundamental frequency per turn,
  report the range, and listen across turn joins. A turn median far
  outside the cluster, or an audible voice change at a join, fails
  the gate and the whole narration is regenerated in one voice.
  Evidence: per-turn pitch table and join listen notes.
- Status: Open until 5.6 corrected cut passes and 5.7 to 5.9 are
  dealt with. Gate item G42.

## M30. Narrating the highlighting and other AI telltale meta-narration

- First seen: Canon on 2026-12-10 reviewing the Free Fine Tuning
  lecturer cut. The narrator said things like "I will point to each
  one" about screen actions.
- What happened: narration described the video's own mechanics:
  pointing, coloured outlines appearing, what was on screen, where the
  student's eye should look, plus templated phrasing such as "in this
  lesson", "let us", "here is" and "pause here and predict". Canon
  called these obvious AI telltale signs.
- Cause: the lecturer standard required explaining every new screen
  element and highlighting the narrated area, and the script confused
  explaining the subject with narrating the presentation machinery.
  Highlighting exists to draw the eye silently; announcing it adds
  nothing and breaks the lecturer illusion.
- Permanent rule: never narrate pointing, highlighting, outlines,
  colours used as pointers, screen layout directions, or any
  video-making process. The highlight does the focusing silently.
  Speak about the subject itself: the data, the code, the numbers, the
  reasoning. A prediction is asked as a lecturer's question, not a
  production instruction. Audit every script in the critic pass for AI
  telltale meta phrases.
- Pre-publish check: grep the final narration script for point (other
  than decimal numbers), highlight, outline, on screen, look at, watch,
  notice, let me, I will, as you can see, welcome, let us, here is,
  pause, screen, slide, show you, and pointer colour names. Zero hits
  in narration; any subject-matter exception must be justified in QC.
  Evidence: grep command and result quoted in QC.
- Status: Open until the revised Free Fine Tuning cut passes Canon
  review. Gate item G43.

## M31. Training video that a student cannot follow end to end

Canon, 2026-12-10: the LLM training videos are very important and must
be followable end to end so a student can set up the training
themselves without guessing or missing information. Slow down and
emphasise where it matters. Length is secondary to completeness.

Permanent rule: every training video gives the complete reproducible
setup in order, nothing skipped: prerequisites, account and API key
handling without showing secrets, exact SDK and package versions with
install commands, environment variables, dataset source, revision and
download, file layout, data preparation code, exact train and
evaluation commands with every flag explained, the free-tier plan
check before launch, what each output line means, evaluation, adapter
promotion, cost check, and common failure points with how to recognise
them. Pacing slows at setup, plan check, launch and scoring; critical
values are repeated and emphasised; code is readable at large font;
highlighting stays silent. The video ends with a checklist of every
step in order and what the student should see at each stage. Commands
and files are listed in the description or evidence package for
copying. Critic pass audits for steps a first-time follower would have
to guess; QC records the evidence. Gate item G44 enforces this.

## M32. Theory block then practical block, instead of interwoven teaching

Canon, 2026-12-10: for videos yet to be done, interweave practical
tasks with teaching and theory with good transitions, instead of one
part theory then one part practical. Already approved cuts are not
rebuilt for this.

Permanent rule: storyboard alternates concept, immediate practical
demonstration, interpretation of the result, next concept, practical
check, and so on. Each practical step follows the concept it proves
while that concept is fresh, and each result is interpreted before
the next concept begins. Transitions are narrated as subject logic,
for example why a result forces the next question, never as screen
mechanics. Setup completeness from M31 still applies: prerequisites
and exact files come before the first practical step that needs them,
and the closing checklist still gathers every step in order.
Evaluate the interweaving in the critic pass and scorecard of the
first videos made under this rule, starting with the remainder of
the 5.10 to 5.13 batch. Gate item G45 enforces this.

## M33. Narration and screen out of alignment, highlight on wrong item

Canon, 2026-12-10: matching the audio exactly to what is happening on
screen, especially the highlight box, is very important and must be right
visually, with a sampling method giving high confidence everything
matches. Evidence: all four of LedgerLite 5.10 to 5.13 had misalignment
defects paper QC missed. Reveals ran on a uniform schedule ahead of
narration, results were announced before output appeared, leftover
terminal output spoiled counts, rings sat on wrong lines, and in 5.12
two narration turns were swapped against their slides.

Permanent rule: use the narration-screen-alignment skill
(~/workspace/custom-skills/narration-screen-alignment/SKILL.md) on every
teaching video. Build a sentence-level alignment manifest before
rendering: audio start/end, required on-screen content, exact highlight
target, forbidden not-yet-visible content. Generate reveals and
highlight moves from sentence timestamps, never a uniform schedule.
Demo result narration starts only after the output is visible; trim or
mask leftover terminal output. On the final master, sample frames at
sentence start/mid/end and either side of scene cuts/highlight moves,
review labelled contact sheets full size, verdict every sentence, fix
fails and recheck neighbours. No upload unless the alignment report
passes every sentence with frame evidence. Gate item G46 enforces this.
Word-level extension (Canon approval 2026-12-11): every reveal and
highlight move names a trigger word in the manifest; word timings come
from scripts/word_align.py (faster-whisper small.en, see M05); frames are
sampled either side of each trigger word's spoken start with
scripts/trigger_frames.py (before frame: item not yet revealed, after
frame: highlight on the exact narrated item). Captions ship word-aligned
from the same timings.

MFA pilot (Canon approved 2026-12-12): Montreal Forced Aligner 3.4.5
installed isolated, piloted segmented on proof and 5.10. Comparable,
not clearly better than faster-whisper (median +60/+70 ms, mean abs
138/155 ms, drift to 2.0 s, 12/180 identifier segments failed,
whole-file drift 85 s over silent demos). Decision: faster-whisper
stays timing authority; MFA is cross-check flagging disagreements
over 500 ms. Queued INJONGO/SIB-200 captions unchanged. Report:
mfa-pilot-2026-12-12.md in this folder.

## M34. Whiteboard pilot drifting into fake hand, stock doodles or camera drift

- First seen: guarded, 2026-12-12. Canon chose the whiteboard hybrid
  pilot from the presentation research. The failure modes are known from
  the product category: VideoScribe/Doodly stock doodles and fake hand,
  manual sync instead of word timestamps, handwriting fonts that hurt
  legibility, board clutter, and camera pan/zoom while students read,
  which is M02 returning in a new style.
- Cause: whiteboard tools optimise for look, not for our lecturer,
  honesty and exact-sync standards. Evidence supports progressive
  narration-synchronised drawing, not the fake hand (Krieglstein 2023:
  motivation only, no learning difference).
- Permanent rule: pilot per whiteboard-hybrid-pilot-plan.md. Whiteboard
  canvas theory with visuals among text, own SVG stroke draw-on driven by
  the alignment manifest and word timestamps, no hand, pen or pointer, free-flow writing, no fake
  hand or stock library, palette per Canon 2026-12-12: white board
  ground, black primary ink, semantic accent colours (blue stored,
  green survives/success, red deleted/warning, orange work runs,
  purple recap) for writing/drawing/content, not strict black-and-white,
  accents WCAG AA contrast on white, clear sans labels, meaning also by
  shape/position/icon/underline/label never colour alone, greyscale
  check, camera still while reading
  with pan/zoom only between ideas and recap, drawn highlight on the
  exact narrated area on its trigger word, real VS Code/terminal
  practical, interwoven. Judged against Vivid Paper on the same segment
  before any house-style change. Pilot attaches to the next production
  Canon approves; it does not start rainfall or a revision wave alone.
- Pre-publish check: board element manifest rows with trigger words,
  overflow/contrast/legibility audit of every board state at 1920x1080
  including greyscale meaning check,
  alignment verdicts and trigger frames, learner-view watch notes for
  both pilot and Vivid versions, production time per minute recorded.
  Evidence: manifest, audit list, alignment-qc.md, watch notes.

  Drawing-quality addendum (Canon 2026-12-12 23:42, QR sample v2 to v3):
  lines flickered because the renderer re-sampled jitter points from
  the partial length every frame; highlight boxes hand-guessed and
  sometimes cut the section; five accent colours on one board state;
  outline-only wireframe drawings. Permanent: stable precomputed paths
  clipped by arc length, solid fill-before-outline cartoon shapes,
  measured highlight coverage with padding, black plus at most two
  accents per state, pixel colour audit. Changelog:
  whiteboard-sample-qr/CHANGELOG-v3.md.
Blind-pass addendum (QR sample v3 to v4, 2026-12-13): highlight wash/outline must start with the first content of its section, never as an empty box, and no panel may sit blank while narration speaks; images fade in whole, never vertical slice reveals; text reveals whole words, never partial-word slices; demo framing is caption-safe with a clear caption band and labelled overlays; bars carry their values on the bar, not only beside it. Changelog: whiteboard-sample-qr/CHANGELOG-v4.md.
- Status: Guarded, pilot approved 2026-12-12, production not started.
  Gate item G48.
