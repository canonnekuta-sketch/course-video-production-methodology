# 08. Alignment, highlights and captions

Narration must match what is on screen, sentence by sentence, especially
the highlight. Alignment is a data problem solved before rendering, then
proven with frames from the final master. It is never a final eyeball.
Gate items: G20, G21, G38, G46. Register entries: M05, M14, M27, M33.
Skill: narration-screen-alignment.

## The manifest comes first

- Do build the alignment manifest before rendering, from the narration
  script and turn timings, refined by word timings once audio exists.
  One row per narration sentence.
- Do fill every row from the storyboard with all of these fields:
  - `scene`: the panel, board state or demo take the sentence plays over.
  - `required_on_screen`: what must be visible while the sentence is
    spoken.
  - `highlight_target`: the exact item, line, value or area the highlight
    must sit on, named precisely enough that a reviewer can verdict it.
  - `forbidden_visible`: what must not be visible yet. Results, prediction
    answers, future counts and later table rows belong here.
  - `trigger_word`: the spoken word at which each reveal or highlight
    move happens, plus `trigger_occurrence` when that word repeats in
    the sentence.
  - `verdict` and `notes`: filled during frame sampling, never before.
- Do write prediction rows so the answer is forbidden, result rows so
  the output is required, and setup rows so the exact file, line or
  command being described is required.
- Do treat a blank field as a failed row. A row left blank cannot pass,
  and a reveal with no trigger word must be given one before the gate
  passes on a new production.
- Do not write vague targets such as "the code" or "the result". Name
  the line, the value or the panel element. If the target cannot be
  named exactly, the storyboard is not ready.
- Do not build the manifest after rendering to describe whatever the
  render happens to show. The manifest is the specification the render
  is built from and then judged against.

## Word timings: faster-whisper is the authority

- Do get word timings by forced alignment of the master audio to the
  known script wording with the alignment skill script:
  `scripts/word_align.py --video <master.mp4> --srt <captions.srt>
  --out-words word-timestamps.json --out-srt <captions-word-aligned.srt>`
  run from the word-align virtual environment.
- Do use faster-whisper 1.2.1 with the Systran/faster-whisper-small.en
  model. The script wording is ground truth and never changes to match
  the transcript.
- Do read the matched-word percentage in `word-timestamps.json` and file
  it in QC (G20). On the reference batch it ran from 80.6 to 91.0
  percent. Unmatched words are mostly version numbers and identifiers
  the transcript renders as digits, plus non-English words; those runs
  are interpolated between matched neighbours.
- Do investigate before trusting trigger timings when matched percentage
  falls below 80 percent, or when any long unmatched run falls outside
  numbers and identifiers. Find the cause: wrong audio, wrong script,
  a section of narration the transcript cannot follow. Do not ship
  timings you have not explained.
- Do flag every interpolated trigger word. Its timing is estimated
  between neighbours, so it gets frame or waveform inspection in
  sampling, and the MFA cross-check below where available.
- Do derive sentence boundaries for the manifest from the same word
  timings, so manifest, captions and reveals share one timing source.
- Do not use phrase-level or turn-level timing as a fallback. Phrase
  timing is not accepted without explicit Canon approval, disclosed in
  QC and the scorecard (M05, G20).
- Do not edit script wording to raise the matched percentage. The
  percentage describes the transcript, not the lesson.

## MFA cross-check: segmented, never whole-file

Montreal Forced Aligner is an independent cross-check on word timings,
not the timing authority. It pairs more words than faster-whisper but
drifts inside some segments on the house voice.

- Do run MFA in segments cut on faster-whisper word gaps longer than
  0.7 seconds, with a maximum segment length of 45 seconds.
- Do add custom dictionary entries for technical out-of-vocabulary terms
  before aligning. The stock dictionary lacks common lesson vocabulary.
- Do flag every MFA and faster-whisper disagreement over 500 ms for
  frame or waveform inspection before the gate passes. Give trigger
  words and interpolated numbers and identifiers priority: those are
  the timings the student actually sees.
- Do record the outcome per flagged word: which timing the frames
  support, and any reveal retimed as a result.
- Do not align the whole file in one MFA run. Silent demo pre-rolls get
  compressed and drift grows to tens of seconds.
- Do not chunk MFA on phrase caption boundaries. Segment on word gaps
  from the faster-whisper timings, as above.
- Do not replace faster-whisper timings with MFA timings wholesale
  because MFA paired more words. Resolve disagreements word by word
  against frames or waveform.

## Render from the manifest

- Do schedule every reveal, highlight move and demo-take start at its
  trigger-word start from `word-timestamps.json`.
- Do log, for each demo take, when each command output appears in the
  take. Start result narration only after that output is on screen.
- Do trim take heads so no leftover output from a previous run is
  visible during narration that precedes the result. Mask or crop stale
  terminal regions that cannot be trimmed.
- Do not reveal items on a uniform schedule, at panel start, or when
  the layout looks empty. Reveals ahead of narration, results announced
  before output appeared, and leftover terminal output spoiling counts
  are the exact defects this system exists to prevent (M33).
- Do not let a highlight move early to be ready, or linger on the
  previous item while narration has moved on. The highlight sits on the
  narrated item for the words that name it.

## Highlights: exact, legible, silent

- Do highlight the exact code, line, number or area being narrated, at
  the time it is narrated (M27, G38).
- Do use shape plus colour, never colour alone, with a consistent legend
  explained at first use. Meaning must survive a greyscale check.
- Do size the highlight to cover the whole narrated section including
  its labels, with padding, as a wash behind the content plus an
  outline. Start the highlight with the first content of its section,
  never as an empty box waiting for content.
- Do keep highlights legible and clear of the text they point to. A
  highlight that covers its own target fails.
- Do not narrate the highlight. No pointing language, no outline
  announcements, no screen-layout directions (M30, G43). The highlight
  draws the eye silently while narration teaches the subject.
- Do not highlight a whole panel when one line is being discussed, and
  do not highlight two competing areas at once unless the sentence is
  explicitly comparing them and the manifest says so.

## Captions: word-aligned, wrapped, monotonic

- Do ship captions from the word-aligned SRT: original cue grouping
  retimed to the first and last spoken word of each cue, overlong cues
  split at clause or phrase boundaries.
- Do wrap caption lines to at most 42 characters, at most two lines per
  cue, breaking at phrase boundaries so a line never splits a compound
  term or separates a number from its unit.
- Do run caption QC and file the output. It flags cues over 20
  characters per second, over 180 words per minute, shorter than
  1 second, longer than 7 seconds, more than two lines, and lines over
  42 characters. Split flagged cues at phrase boundaries; where
  technical density genuinely justifies a flag, record the reason per
  cue instead of ignoring the report.
- Do verify captions against the final master (G21): cue times
  monotonic with no overlaps, last cue ending before the video ends,
  and a spot check of at least three cues, start, middle and end,
  against the audio with timestamps and words heard recorded.
- Do keep caption wording identical to the script wording, including
  correct written forms of identifiers and numbers, whatever spelling
  the voice input needed (see doc 07).
- Do keep captions out of the way of the teaching content: no label
  under caption text, no content in the caption zone, demo framing
  caption-safe with a clear caption band.
- Do not ship phrase-timed captions, auto captions, or captions timed
  to turn boundaries. Word alignment is the standard (G20).
- Do not fix a caption timing problem by rewording the caption. Retime
  or split the cue; the words stay as spoken.

## Sampling and verdicts on the final master

- Do sample frames from the final encoded master, not a preview render:
  sentence start, middle and end, plus either side of every scene cut,
  grouped into labelled contact sheets of six sentences.
- Do review every sheet full size. Per row, check: highlight on the
  exact narrated item or line, spoken numbers and versions visible and
  matching, nothing forbidden visible, no leftover terminal spoilers,
  no text overflow, slide still while read.
- Do sample either side of every trigger word with the trigger frames
  script. The before frame, trigger start minus 0.35 seconds, must not
  yet show the revealed item or moved highlight. The after frame, plus
  0.35 seconds, must show it, highlight on the exact narrated item.
- Do zoom into individual frames wherever a sheet is ambiguous. OCR may
  assist number checks; the vision verdict is authoritative.
- Do record `verdict` pass or fail and `notes` on every manifest row.
  Every sentence gets a verdict. Sampling a subset and asserting the
  rest is a failed gate.
- Do fix every fail at its cause: retime the reveal or highlight, trim
  or mask the take, or swap mis-ordered narration turns using existing
  recordings in the one voice. Regenerate narration only when wording
  must change, then re-run word alignment.
- Do re-sample each fixed sentence and its immediate neighbours.
  Moving one element shifts timing around it, so a fix is not verified
  until its neighbours still pass.
- Do generate the alignment report and file it with the manifest,
  contact sheets, trigger-frame sheets and word timestamps in the video
  folder. The report passes only when every sentence passes.
- Do not upload unless gate G46 passes with this frame evidence,
  word-aligned captions supplied, and trigger-word frames verdicted.

## Acceptance criteria

Alignment, highlights and captions pass only when all of the following
hold, with evidence filed in the QC report:

- [ ] Manifest built before rendering; every sentence row complete with
      scene, required content, exact highlight target, forbidden
      content and trigger word; no blank fields.
- [ ] Word timings from faster-whisper small.en against unchanged script
      wording; matched-word percentage filed; below 80 percent or any
      long unexplained unmatched run investigated and resolved;
      interpolated trigger words flagged and inspected.
- [ ] MFA cross-check, where run, segmented on word gaps over 0.7
      seconds with 45 second maximum, never whole-file and never on
      phrase boundaries; every disagreement over 500 ms inspected
      against frames or waveform and resolved in writing.
- [ ] Every reveal and highlight move scheduled at its trigger word;
      no uniform-schedule reveals; demo results narrated only after
      output is visible; no leftover terminal spoilers.
- [ ] Highlights exact, shape plus colour with legend, covering the
      whole narrated section without covering its text, and never
      narrated.
- [ ] Captions word-aligned, wrapped to 42 characters, at most two
      lines, split at phrase boundaries, monotonic with no overlaps,
      last cue before video end, three-cue spot check recorded, caption
      QC output filed with every flag split or justified.
- [ ] Final master sampled at sentence start, middle and end, either
      side of cuts, and either side of every trigger word at plus and
      minus 0.35 seconds; contact sheets reviewed full size; every row
      verdicted; fails fixed and neighbours re-sampled.
- [ ] Alignment report passes every sentence and is filed with manifest,
      frames, trigger sheets and word timestamps. No pass, no upload.

## MFA cross-check, segmented, never whole-file

Montreal Forced Aligner is an independent cross-check. Faster-whisper word timing remains the primary authority.

- Run MFA in segments cut on faster-whisper word gaps longer than 0.7 seconds, with a custom dictionary for technical terms the stock dictionary lacks.
- Flag every MFA and faster-whisper disagreement over 500 ms, especially trigger words and interpolated numbers or identifiers, for frame and waveform inspection.
- Do not align the whole file in one MFA run. Silent demo pre-rolls compress and drift accumulates.
- Do not chunk MFA on phrase caption boundaries; chunk heads corrupt. Segment on word gaps.
- Do not replace faster-whisper timings wholesale because MFA paired more words. Resolve disagreements word by word with evidence.

## Caption re-wrap with identity verification

- Word-aligned captions may be re-wrapped to lines of about 42 characters for readability.
- Re-wrapping must verify programmatically that wording and every cue start and end time are identical to the approved word-aligned file. Only line breaks change.
- Pin the exact caption filename in the upload instructions, naming superseded phrase-timed and unwrapped files as do-not-upload.
- Cue splitting at phrase boundaries is the fuller fix for long cues; re-wrap alone is not oversold as a complete caption fix.
