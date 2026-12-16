# 06 Real demos and honesty

## The rule in one paragraph

Practical work is shown in a real editor and a real terminal,
recorded live. Every run, log, table and number shown is real. No
fabricated numbers, no staged runs, no typed fake output, no pasted
logs dressed as live output. If a lesson does not reproduce honestly,
change the lesson or say so on the record. Students can tell a fake
terminal, and one fake result poisons every true result around it.

## Real editor, real terminal

- Record in a real editor with an integrated terminal, ideally VS
  Code. Switch between board or slides, editor and terminal as the
  teaching requires.
- Never use a rendered imitation terminal or a drawn editor. Never
  type output by hand, paste a log and present it as a live run, or
  animate a result that did not happen.
- Show real code in the editor. Code on the board or a slide is a
  label or short formula only.
- Keep demo framing caption-safe: editor and terminal occupy the
  upper part of the frame with a clear caption band below, so
  captions never cover the prompt or the output. Use a large font,
  legible at 1080p and small player size.
- Label any overlay placed on the demo frame, for example which
  artefact or condition it shows. An unlabelled overlay is a defect.
- Keep the recording environment clean: no notifications, no personal
  paths, no signed-in sessions, no email, no secrets, no channel
  handle. A stray cursor or clipped line in an honest capture is
  left honest rather than painted over, but anything that leaks
  private detail or spoils a result means retake the capture.

## Feasibility first: repeats and a control

Prove the lesson before scripting it as fact.

- Run the demonstration during feasibility, before the storyboard
  locks the claim. Record the exact commands, versions, inputs and
  outputs in the evidence package.
- Repeat the run. One lucky run is not a lesson. Repeat until the
  result is stable, or until the variation itself is understood well
  enough to teach honestly.
- Include a control: the unchanged, broken or baseline case run the
  same way, so the improvement is measured against something real.
  Majority baselines, base models and before states are controls.
  State the control result with the same prominence as the headline
  result.
- Freeze the test before scoring where a held-out set is used. Use
  identical prompts, inputs and protocol for control and treatment.
- If feasibility shows the effect does not reproduce, is too small to
  teach, or depends on conditions a student will not have, change the
  lesson, narrow the claim or drop the segment. Record the decision
  and the evidence. Never script around a failed feasibility run and
  hope the recording behaves.
- Note failure points a first-time follower will hit, and how to
  recognise them. They belong in the lesson, not only in QC.

## Counts are the proof, seconds are noisy

- Make counts the proof: items passed out of items tested, tasks run
  out of tasks total, rows scored, errors remaining. Counts survive
  a different machine. Seconds usually do not.
- Label timings noisy before any timing appears on screen or in
  narration. Say what varies them: machine load, cache state,
  network, first-run warm-up.
- Never rest a headline claim on a single timing. If time is the
  subject, repeat the measurement, report the spread, and keep the
  count-based evidence beside it.
- Frame small improvements honestly. If an interval includes zero,
  say the improvement is suggestive, not conclusive. If a public
  benchmark may flatter both sides, say so. One run and one epoch is
  one run and one epoch.
- State what the score does not prove, in the lesson, next to the
  score: the language covered, the data source, the decoder or tool
  version, what was generated rather than real.

## The command on screen matches the evidence command

- The on-screen command matches the evidence command flag by flag:
  same binary, same flags, same arguments, same working directory,
  same input files. If the evidence run used a flag, the student sees
  that flag. If the student is shown a flag, the evidence run used
  it.
- Show exact versions, install commands, file layout and environment
  setup a follower needs, with no guessed steps. Slow down at setup
  and at any step a first-time follower could get wrong.
- Put copyable commands in the description, identical to the commands
  shown. Check the description text against the recording, not
  against memory.
- Explain each output line that matters, at or before its first
  appearance. Assume no prior knowledge of the tool's output format.
- Never show a secret while showing setup. Show where a key is
  created and where it is stored, with the value itself never on
  screen, in captions or in the description.

## Substitutions are disclosed

- Disclose every substitution that stands between the student and the
  exact conditions of the recording: a fresh demo project instead of
  the original repository, generated data instead of real records, a
  different tool version, a reduced dataset, a local stand-in for a
  remote service.
- Say why the substitution was made, what it changes and what it does
  not change. A substitution that changes the result changes the
  claim, and the claim is rewritten to match.
- Generated diagrams are teaching aids, never results. Never present
  a generated image, table or log as measured output.
- Keep licence and attribution limits visible where they bind: if the
  data licence conflicts between sources, follow the stricter
  attribution and flag the conflict in the package.

## Speed disclosure

- Any playback speed other than real speed is disclosed in the
  description and in the QC records, segment by segment, with the
  actual factor. Never imply sped-up footage is real elapsed time.
- Disclose automated voice and typing in the description only, with
  the standing line that every run and number shown is real. Keep
  production mechanics out of narration and slides.
- Do not speed up the moment a result lands. The student must be able
  to read the output as it appears, and the result narration waits
  for the visible output (see silent pre-roll below).

## Silent pre-roll: output before narration

- Narrate results only after the output is visible on screen. Use a
  silent pre-roll: the command runs, the output settles in frame,
  then the narration states the result.
- Never speak a verdict, count or failure before the frame shows it.
  Output that appears after the cut back to the board, while the
  narration has already claimed it, is a defect. Retime the demo and
  recheck the exact frame.
- Watch for spoilers in the other direction: leftover terminal output
  from a previous run, the next command already typed, or a file
  explorer badge must not reveal a result before its prediction and
  explanation.
- Ask for a prediction before each key result, as a lecturer
  question, with a real pause, while the screen shows the setup and
  not the answer.

## Interweave the demo in the middle

- Alternate concept, immediate demonstration, interpretation, next
  concept, practical check. Never one long theory block followed by
  one long practical block.
- Put a real demo in the middle of the lesson, not only at the end.
  The interwoven demo is where the mechanism becomes believable.
- After each practical proof, return to the board or slide and write
  the result into the map or summary before the next concept.
  Transitions are subject logic, never screen mechanics.
- Complete setup still comes before the first step that needs it, and
  the closing checklist still gathers every step in order, with what
  the student should see at each stage.
- Recap against the opening goal using the measured result, and check
  explicitly whether the goal was achieved.

## End-frame verification

- Verify every demo take from its end frame against the evidence
  counts. The final visible output in the take must match the
  recorded evidence: same counts, same verdict, same command.
- Sample frames either side of every cut into and out of the demo,
  and at the moment each result is spoken. Confirm the output is in
  frame before the result narration starts.
- Check the last seconds of each demo segment for the next command
  typing early, a result scrolling away, or captions covering the
  output. Fix by retiming or retaking, then recheck the neighbours.
- A take whose end frame disagrees with the evidence package fails,
  however good it looks in motion. Retake it or correct the claim.

## Do and do not

Do:

- Do record a real editor and integrated terminal, live.
- Do prove feasibility with repeats and a control before scripting
  the claim.
- Do make counts the proof and label seconds noisy up front.
- Do match the on-screen command to the evidence command flag by
  flag.
- Do disclose substitutions, speed changes and honest limits.
- Do use silent pre-rolls so output precedes result narration.
- Do interweave demos through the lesson and write results back into
  the theory surface.
- Do verify takes from end frames against evidence counts.

Do not:

- Do not use a rendered imitation terminal or typed fake output.
- Do not fabricate, stage or cherry-pick a run without disclosure.
- Do not rest a claim on one timing or one lucky run.
- Do not show a command the evidence run did not use, or hide a flag
  it did.
- Do not imply sped-up footage is real elapsed time.
- Do not narrate a result before it is visible, or let leftover
  output spoil it early.
- Do not show secrets, personal paths, notifications or signed-in
  sessions.
- Do not present a generated diagram or table as a measured result.

## Acceptance criteria

A demo passes only when all of these hold:

1. The recording shows a real editor and real terminal, with a clean
   environment, large font and a clear caption band.
2. Feasibility evidence exists: repeated runs, a control run under
   the same protocol, and a claim sized to what reproduced.
3. Counts carry the proof, and every timing is labelled noisy before
   it appears.
4. The on-screen command matches the evidence command flag by flag,
   and description commands match the recording.
5. Every substitution is disclosed with its effect on the claim.
6. Every non-real playback speed is disclosed in the description and
   QC records with its factor.
7. Output is visible before each result is narrated, proven by frame
   sampling at result moments, with no early spoilers.
8. Demos are interwoven through the lesson, with results written
   back into the theory surface after each proof.
9. End frames of every take match the evidence counts and verdicts.
10. Honest limits are stated in the lesson: what the demonstration
    does not show and what may differ on the viewer's machine.

## Evidence to file

- Feasibility log: commands, versions, inputs, repeated run outputs,
  control outputs, and the decision on claim size.
- Evidence package with full logs, frozen test definitions and
  scoring outputs behind every count shown.
- Command match check: on-screen commands, evidence commands and
  description commands compared flag by flag.
- Disclosure record: substitutions, speed factors per segment, data
  sources, licences and attribution.
- Frame samples either side of demo cuts and at each result moment,
  plus end frames of every take checked against evidence counts.
- Alignment manifest and QC report covering demo sentences, and
  learner-view watch notes for one demo result at normal speed with
  captions on.

## Ceiling-and-refusal gate for training videos (M37, G49)

Adopted 2026-12-14 after four measured runs: clear wins where the base model failed on format or routing, inconclusive results where it could already do the task, and refusal traps failed because nobody trained for them.

1. Probe the base model before training on 30 to 50 development rows held out from training, never the frozen test, with the exact prompt, output contract and temperature 0. Record slice, rows, score and date. Dev rows never join training or the frozen test.
2. Probe at or above about 85 percent on the primary metric: do not train as designed. Make the task genuinely harder or reframe the claim to format reliability, boundary behaviour or cost. Record the route before training. Training the original design anyway needs owner approval recorded.
3. Lock the on-camera prediction after the probe. Never edit it after tuned scores are seen.
4. Refusal or boundary traps shown on camera require refusal examples in training, counts disclosed, trap prompts never in training, trap results reported separately from the headline score.
5. A difference interval including zero is stated as improvement not conclusive in title promise, narration, recap and description.
6. Probe only inside a free session or another approved zero-cost route. Otherwise skip, harden the design against the trivial baseline, and disclose the skip.

## Rainfall lessons on targets and baselines

- Where a dataset target field disagrees with the ratio or function of its displayed inputs, withhold the original field, recompute the target from the displayed inputs, and use the original only as an agreement check. Disclose the disagreement and the recomputation on camera.
- A rule baseline that is perfect by construction is stated plainly as perfect by construction. It is a sanity reference, not a competitor the model beat.
- Eligibility filters, teaching bins and thresholds invented for the lesson are disclosed as ours, not official declarations.
- Sampler or evaluation capacity failure: preserve partial predictions unchanged, stop cleanly, resume scoring missing rows only, and never quote partial scores as headline results.
- Training restart or checkpoint recovery is disclosed in the log and, where it affects the run, in the video. Repeated steps are named.
