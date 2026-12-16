# 12. Templates and checklists

Purpose: copy, fill, and file. Every template here exists because a
blank field once hid a defect. Fill every field with evidence: a file
name, timestamp, measured value, grep result or watch note. A blank
field is a failed item. Delete guidance lines in brackets when filing.
Never paste secrets, keys, personal paths or a channel handle into any
template. Use hyphens, never em dashes.

## 1. Video brief template

Do: complete before storyboarding. Cite register IDs at risk.
Do not: start production with feasibility, approvals or carried-in
shortfalls unlisted.

```text
Video working title:
Series and position in playlist:
Date and owner approval for this production:
Student: [who, assumed knowledge = none beyond stated prerequisites]
Whole-work goal in one sentence:
What success looks like, measured:
Title promise and thumbnail promise, same terms:
First 30 seconds: goal, payoff, success criteria, prediction question:
Teaching structure: goal, definitions, mechanism, predictions,
  misconception corrected with evidence, recap, practice exercise:
Theory and practical interweave plan, concept by concept:
Demo feasibility proven here: date, exact commands, states, repeats,
  evidence log files:
Substitutions or limits to disclose on screen:
Register entries at risk, by ID, and how each rule will hold:
Previous shortfalls carried in, and the fix for each:
Open improvements carried in, priority order:
Approval-dependent items: item, requested date, outcome, fallback:
Account requirements checked: thumbnail, links, captions, features,
  items needing owner:
Voice: one voice, model, speed, reference recorded per turn in QC:
Captions: word-aligned route, tool and model:
Package plan: 2 to 3 title and thumbnail variants, description
  commands and attribution sources:
Risks and failure points a follower must recognise:
```

Acceptance: brief cites at-risk IDs, feasibility evidence, approvals
with dates, and the fix for every carried-in shortfall.

## 2. Storyboard panel template

Do: one panel per idea. No playable render from a draft board.
Do not: put internal numbering, chapter lists or process detail on a
panel.

```text
Panel number and working name:
Teaching point in one sentence:
Panel type: [slide / whiteboard / editor / terminal / result / recap]
On-screen content, exact text and labels:
New elements appearing here, and where each is explained:
Narration draft for this panel, subject only, no meta-narration:
Highlight target, exact code, line, number or area:
Highlight style and legend meaning:
Trigger word for each reveal or highlight move:
Forbidden not-yet-visible content:
Prediction asked before result, wording:
Demo state and evidence log behind any number shown:
Overflow, glyph, label-fit and caption-safe check, full size:
Rubric score for this panel plan, 1 to 5, with evidence:
```

Acceptance: storyboard gate scores recorded; any criterion under 3
fixed in plan or accepted with reason before voice.

## 3. Script critic template

Do: fresh critic, script and storyboard only, before voice.
Do not: score correctness alone; score whether a new student can
follow.

```text
Video, script file, storyboard file, critic, date:
Opening goal and success wording, quoted:
Closing achievement check and follow-along expectation, quoted:
Element list: every new screen element, panel where explained,
  any element appearing before explanation and fix:
Terms defined at first use, list with panel:
Mechanism explained, not only outcome: evidence lines:
Predictions before each result, checked after: list:
Misconception named and corrected with evidence:
Interweave check: concept, practical, interpretation sequence,
  longest theory-only stretch:
Follow-end-to-end audit: steps a first-time follower would guess at,
  exact versions, commands, flags, expected output, failure points:
Highlight plan: narrated item, highlight style, panel, trigger word:
Meta-narration audit: banned-phrase grep command and result,
  justified subject exceptions:
Internal detail audit: grep for internal numbering, chapter lists,
  production errors, process language; result:
Retention check: first 30 seconds promise, open loop, pattern
  interrupts every 60 to 90 seconds, no segment over 3 minutes
  without practical or interpretation beat:
Rubric scores with one line of evidence each:
Fixes required before voice, owner and date applied:
Verdict: pass / fix and recheck
```

Acceptance: fixes applied and recorded before any voice generation.

## 4. Alignment manifest JSON row template

Do: one row per sentence, built before rendering. Reveals and
highlight moves come from word timestamps, never a uniform schedule.
Result narration starts only after output is visible.
Do not: leave trigger word, highlight target or forbidden content
empty. An empty field means the sentence cannot be verdicted.

```json
{
  "sentence_id": "S001",
  "panel": 1,
  "scene": "slide",
  "narration_text": "Exact spoken sentence, script wording unchanged.",
  "audio_start_s": 0.00,
  "audio_end_s": 0.00,
  "trigger_word": "word whose spoken start fires the reveal",
  "trigger_time_s": 0.00,
  "required_visible": [
    "content that must be on screen for this sentence"
  ],
  "highlight_target": {
    "kind": "code-line",
    "label": "exact line, number or area being narrated",
    "style": "shape plus colour, legend meaning named",
    "covers_whole_section": true
  },
  "forbidden_not_yet_visible": [
    "future result, count or label that must not appear yet"
  ],
  "spoken_numbers": [
    { "value": "as spoken", "visible_as": "as shown", "match": true }
  ],
  "frame_samples": {
    "before_trigger": "frame file name",
    "after_trigger": "frame file name",
    "sentence_start": "frame file name",
    "sentence_mid": "frame file name",
    "sentence_end": "frame file name"
  },
  "verdict": "pass",
  "defect_and_fix": "none, or defect, fix, neighbours rechecked"
}
```

Acceptance: alignment report passes every sentence with frame
evidence. No upload on a failed or unverdicted sentence.

## 5. QC gate template, short form

Do: copy the full pre-publish gate into the QC report and fill it.
This short form is the index; the full gate is the record.
Do not: write checked or looks fine. Evidence or it failed.

```text
Video:
Date:
Master file, SHA-256, size, duration, resolution, frame rate, codecs:
Gate result: pass / fail / pass with accepted exceptions listed

Before scripting and voice
[ ] Feasibility proven before script lock. Evidence:
[ ] Approvals and account requirements checked. Evidence:
[ ] Storyboard gate and critic pass before voice. Evidence:
[ ] One voice per turn recorded, pitch range, joins listened. Evidence:

Slides and presentation
[ ] No handle, email, token, session or em dash. Grep evidence:
[ ] Slides locked still, frame tiles two 20-second stretches. Evidence:
[ ] Freeze detection reported as diagnostic. Evidence:
[ ] Palette contrast measured, hierarchy obvious. Evidence:
[ ] Sparse panels, proof lines only, graph and label fit. Evidence:
[ ] Panel-by-panel overflow audit, every reveal state. Evidence:

Demo honesty
[ ] Real editor and terminal recordings, clean environment. Evidence:
[ ] Every take end frame verified against evidence counts. Evidence:
[ ] Claims backed by real runs, repeats or control. Evidence:
[ ] On-screen command equals evidence command. Evidence:
[ ] Substitutions and limits disclosed on screen. Evidence:
[ ] Take speed factors listed, clock honest. Evidence:

Audio and captions
[ ] Word-aligned captions, tool, model, matched words, cue count:
[ ] Last cue ends before video ends, no overlaps, spot checks:
[ ] Loudness about minus 16 LUFS, true peak at or below minus 1 dBTP,
    silences explained. Measured on final master. Evidence:

Lecturer standard
[ ] Goal stated at start, achievement checked at end. Quoted:
[ ] Every new element explained at or before appearance. Evidence:
[ ] Highlight on exact narrated area, legend, alignment checked:
[ ] No internal detail in slides or narration. Grep evidence:
[ ] No meta-narration. Banned-phrase grep result:
[ ] Followable end to end, copyable commands. Evidence:
[ ] Theory and practical interwoven. Panel sequence evidence:
[ ] Alignment manifest, trigger frames, every sentence pass:

Learner-view watch, normal speed, captions on, no scrubbing
[ ] Opening and slide-to-demo transition. Timestamps and notes:
[ ] One demo result. Timestamps and notes:
[ ] Recap. Timestamps, notes, fixes made or accepted:

Package and upload
[ ] Package validator pass: title, description length, no rejected
    characters, chapters, captions, thumbnail size. Output filed:
[ ] Audio QC and thumbnail audit output filed, 168-pixel verdict:
[ ] Title and thumbnail variants prepared or reason recorded:
[ ] Unlisted upload verified: description, chapters, captions,
    thumbnail, disclosure. URL and date:
[ ] Public, playlist position verified. Public URL:
[ ] Replacement order followed if applicable. Old and new URLs:

Scorecard and register
[ ] Scorecard against previous video, watch notes cited:
[ ] New mistakes added to register same day, IDs:
[ ] Superseded lessons marked everywhere, grep result:
[ ] Open items carried into next brief, priority order:

Accepted exceptions: gate item, register ID, reason, accepted by.
Write none if there are none.
```

Acceptance: every box has evidence tied to the master hash. Any
re-render reruns affected items on the new file.

## 6. Scorecard template

Do: compare with the previous video, criterion by criterion.
Do not: score presentation without learner-view watch notes.

```text
Video, date, public URL:
Previous video compared:
Register entries at risk, and whether each rule held:
Pre-publish gate result, filled checklist in QC report:
Learner-view watch summary: opening, transition, demo result, recap:
Alignment report result and defects fixed:
Previous shortfalls carried in, fixed or not, evidence:
Rubric scores 1 to 5 with one line of evidence each:
  Teaching:
  Demo honesty and strength:
  Presentation, citing watch notes:
  Audio and captions:
  Process:
What improved against the previous video:
What regressed or stayed weak:
Shortfalls disclosed, not hidden:
Viewer signals, only if real: source, date, sample size.
  Write none yet if no analytics or comments exist.
Open improvements for the next video, priority order:
Process changes to make permanent in the skill, and whether the
  learner-view watch has earned each one or it stays a hypothesis:
Superseded lessons marked, files edited, grep result:
```

Acceptance: improvements, regressions and open items named; open
items are citable by the next brief.

## 7. YouTube package template

Do: validate before upload. Keep upload notes outside the description
character count and clearly separated.
Do not: include secrets, a handle, em dashes, or the greater-than
sign character anywhere in the description block.

```text
TITLE
[Problem or outcome the lesson proves, branding later if at all]

TITLE AND THUMBNAIL VARIANTS FOR TEST AND COMPARE
Variant A title and thumbnail file:
Variant B title and thumbnail file:
Variant C title and thumbnail file, optional:
Test plan or reason no test: impressions, advanced features,
  winner judged by watch-time share, no mid-test change.

THUMBNAIL
File name, dimensions 1280x720 or larger 16:9:
Audit output and contact sheet file:
Text readable at 168 pixels wide, human verdict:
Upload status: accepted, or blocker and owner:

DESCRIPTION
[Paste the exact description block from section 8. Count characters.
Must be at or under 5000.]

CHAPTERS
00:00 [Opening goal]
00:00 [Replace with real panel start times from final master,
  at least 3 chapters, each at least 10 seconds apart, increasing]

CAPTIONS
File name, word-aligned method, tool and model, cue count:
Last cue end, video duration, difference, overlap scan result:

UPLOAD NOTES, NOT PART OF DESCRIPTION
Master file and SHA-256:
Playlist and position:
Unlisted URL and verification date:
Public URL and verification date:
Replacement: old URL, order followed, old deleted last, date:
Daily limit or sign-in deferrals, blocker, owner, retry order:
Analytics recording dates: 7 days, 28 days.
```

Acceptance: package validator passes on this file; uploaded text
matches the description block exactly.

## 8. Description skeleton

Do: lead with outcome, keep commands copyable, attribute sources,
disclose automation. Rewrite any line containing the greater-than
sign character in words, or move the exact command to a linked
evidence file and say so.
Do not: promise a clickable link until link verification is confirmed
for the account.

```text
[Outcome line: what is built or proven, for whom, measured result.]
[One sentence: what this result does and does not prove.]

What you will be able to do
- [Predict or reproduce the measured result]
- [Name the mechanism in plain language]

Chapters
00:00 [Goal and success criteria]
[Real timestamps from final master, at least 3, 10 seconds apart]

Follow along
Prerequisites: [exact tools and versions]
Install: [copyable command exactly as shown on screen]
Files: [layout, dataset source and revision, download route]
Step 1: [copyable command] Expected: [output the student should see]
Step 2: [copyable command] Expected: [output the student should see]
[Plan or cost check before any launch step, expected wording]
[Failure points: symptom, cause, fix]

Results
[Counts, scores and baselines exactly as measured]
[Limits: what this does not show, what differs on your machine]

Sources and attribution
[Dataset, library and media credits under the strictest licence
that applies where sources conflict]

Previous lesson: [title and link]
Playlist: [title and link]
Evidence and code: [repository or evidence link]

Disclosure: voice and typing are automated. Every run, log and
number in this video is real. [Take speed disclosure if any take
is not real speed.]
```

Acceptance: character count at or under 5000, no rejected characters,
chapters valid, disclosure and attribution present, commands match
the screen and the evidence.

## 9. Upload checklist

Do: in order. Verify actual platform state before reporting status.
Do not: delete a replaced version before its replacement is public,
in playlist position and verified.

```text
Before upload
[ ] Gate passes with evidence for master hash:
[ ] Package validator, audio QC, thumbnail audit outputs filed:
[ ] Account requirements and daily limits checked, queue order set:
[ ] Owner warned a secure sign-in card may appear, if relevant:

Unlisted upload
[ ] Master uploaded unlisted:
[ ] Description pasted exactly, chapters render as links:
[ ] Caption track published, present and selectable:
[ ] Custom thumbnail set, or blocker and owner recorded:
[ ] Watch page verified: title, disclosure, no handle, no secrets:
[ ] Chapters land on named teaching steps:

Publish
[ ] Added to playlist in correct position:
[ ] Made public:
[ ] Public watch page and playlist order verified:
[ ] Public URL, position and verification date recorded:

Replacement only
[ ] Old URL and position recorded before swap:
[ ] Corrected version public and in playlist before deletion:
[ ] Old version deleted last, playlist re-verified, no duplicates:

If anything fails or a limit hits
[ ] Verify actual channel, playlist and watch pages before
    reporting failure or restarting:
[ ] Record what is really live, with URLs:
[ ] Defer remaining items in order, blocker and owner named:
[ ] Restart interactively for sign-in, resume queue in order:
[ ] No duplicate upload created by the retry:

After publish
[ ] Scorecard written, register updated, skill updated if general:
[ ] Analytics diary set for 7 days and 28 days, sample size noted:
```

Acceptance: verified live URLs recorded, or verified absence with
check method; deferred items name blocker, owner and retry order.

## 10. Artefact index format

Do: one index per video folder, so any claim can be traced to a file.
Do not: list a file that does not exist, or omit the master hash.

```text
Video, date, public URL:
Master file, SHA-256, duration:

Brief and storyboard: [file names]
Script, final wording: [file name, word and byte count]
Critic review: [file name]
Evidence logs per claimed state: [file names with counts]
Demo takes and end frames: [file names, speed factors]
Alignment manifest: [file name]
Word timestamps and word-aligned captions: [file names]
Alignment report and contact sheets: [file names]
Panel overflow audit and sample frames: [file names]
QC report with filled gate: [file name]
Package validator, audio QC, thumbnail audit output: [file names]
Thumbnail and variants: [file names, dimensions]
YouTube package: [file name]
Scorecard: [file name]
Register entries added or changed: [IDs]
Analytics records 7 and 28 days: [file names or none yet]
```

Acceptance: every number, claim and gate item in QC traces to a named
artefact in this index, and every named artefact exists.

## Lesson brief template additions

```text
Dataset licence evidence: card, paper and upstream statements with
URLs and dates; strictest reading; attribution line drafted;
owner decision for any conflict:

Training claim, if any: base-ceiling probe slice, rows, score, date
(M37, G49), or disclosed zero-cost skip:
Redesign or reframe route if probe at or above about 85 percent:
Refusal training examples and counts, if traps will be shown:
Prediction locked after probe, wording:
```

## QC checklist template additions

```text
- [ ] G47 validators run: package, audio, thumbnail, caption outputs filed
- [ ] G49 ceiling-and-refusal evidence filed, or not applicable with reason
- [ ] Blind visual pass findings reconciled against manifest verdicts
- [ ] Caption file pinned by exact filename, superseded files named
- [ ] Platform state verified before any failure report or restart
```
