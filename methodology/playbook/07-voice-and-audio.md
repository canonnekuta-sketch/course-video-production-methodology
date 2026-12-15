# 07. Voice and audio

One voice, generated once, measured on the final master. This doc covers
voice generation, pitch and join checks, loudness, silences and
pronunciation. Gate items: G07, G22, G42, G43, G47. Register entries:
M21, M29, M30.

## The locked voice

- Do use one high-quality voice for the whole video. The default is Fish
  Audio Sophia, reference_id `0efe38923c0b445ab09382e851ae1e30`, model
  `s3-pro`, speed `0.9`.
- Do pass the reference_id, model and speed explicitly on every single
  turn, including short fix turns generated days later. Put them in the
  generation command or request for that turn, not in a note beside it.
- Do make the generation helper fail closed: a turn with no reference_id
  must error, never fall back to a default voice.
- Do record, per turn, in the QC report: turn number, script text or its
  hash, reference_id, model, speed, output file, and whether the turn came
  from the main pass or a later fix.
- Do treat a voice change as a whole-video change only. A new voice needs
  a short comparison sample on the same script lines and Canon approval
  flagged before generation. Regenerate every turn in the new voice.
- Do not omit the reference_id and assume the service holds the voice
  across separate calls. It does not. Omitting it put different voices
  inside one lesson (M29) and is a defect, not a shortcut.
- Do not mix voices to save time, to fix one bad turn, or because one turn
  sounds better in another voice. One audible switch fails G42.
- Do not record the voice route as a vague label such as "Sophia voice
  route". That wording hid the M29 defect. Record the exact values.

## When to generate: one pass plus small fixes

- Do generate voice only after the storyboard gate (G04) and the script
  critic pass (G06) have passed and fixes are applied. Voice is the
  expensive step to redo, so clarity problems get fixed in text first.
- Do generate one narration pass for the whole script, then small fix
  turns only for defects found in listening: mispronunciation, wrong
  wording, a clipped or garbled phrase, a turn that must move.
- Do record script words and bytes, pass count, fix count, and the cost
  estimate with its method and rate (G07, M21).
- Do not claim an exact charge without billing data. State the estimate
  and how it was derived.
- Do not regenerate the whole narration for a one-sentence fix, and do
  not keep regenerating a turn hunting for a better reading. Fix the
  defect, keep the rest.
- Do not change script wording after generation without regenerating the
  affected turn. Captions and alignment treat the script as ground truth,
  so audio and script must say the same words.

## Pitch table and join listening

Pitch measurement catches a voice switch that a quick listen misses, and
join listening catches what pitch cannot: a change in energy, pace or
room feel between turns. Both are required. Neither replaces the other.

- Do measure median pitch (fundamental frequency) for every turn and
  table it in QC: turn, median pitch in Hz, and the range across the
  video. State the measurement method.
- Do read the table as a cluster check. One voice forms one cluster with
  natural variation by sentence type. A turn sitting far outside the
  cluster, or a second separated cluster, is a suspected voice switch:
  listen to that turn against its neighbours and regenerate it with the
  locked parameters if it is a different voice. In the M29 case, median
  pitch inside one lesson ranged from about 100 Hz to 219 Hz, which is
  two voices, not expression.
- Do not apply a universal Hz pass band copied from another video. Judge
  separation within this video and against the known voice. A tight
  cluster in an unexpected place still needs a listen.
- Do listen across every turn join at normal speed, a few seconds either
  side, and note the result per join or per group of joins with
  timestamps. Listen for voice identity, volume step, pace step, clipped
  word starts or ends, and doubled or missing words.
- Do listen to the start of every turn as well as the join. A turn can
  begin mid-word or with a swallowed first syllable while the join itself
  sounds clean.
- Do re-measure pitch and re-listen to both neighbouring joins after any
  fix turn is inserted. A fix is a new join on each side.
- Do not sign off voice identity from the generation log alone. The log
  proves what was requested; the pitch table and join listen prove what
  is in the master.

## Loudness and true peak: measure the final master

- Do measure integrated loudness and true peak on the final encoded
  master file, the exact file that will be uploaded. Record integrated
  LUFS, true peak in dBTP, loudness range, master file name and SHA-256
  together (G22, G26, G47).
- Do target about -16 LUFS integrated. Investigate and normally correct
  any master more than 1.5 LU from target.
- Do keep true peak at or below -1 dBTP. This is a hard limit, not a
  target to approach.
- Do run the audio QC script and file its output:
  `scripts/audio_qc.py <master.mp4>` from the video-workflow-qc skill. It
  reports loudnorm measurement and long silences. It reports only; it
  does not fix.
- Do normalise, re-encode, then measure again on the new file. The
  second measurement is the evidence, not the normalisation settings.
- Do not trust a pre-encode measurement, a copied audio track, or the
  loudness of the narration files. Copied audio has measured -17.31 LUFS
  with -0.17 dBTP on a final master while sounding fine in isolation.
  Encoding and muxing change the numbers; only the master counts.
- Do not fix loudness by turning up one quiet turn by ear. Correct at
  the master stage so turn-to-turn balance, already checked at the
  joins, is preserved.

## Silences and pauses

- Do run silence detection on the final master and record the command,
  settings and result (G22). The audio QC script flags silences longer
  than 2.5 seconds.
- Do explain every flagged silence in QC: intentional prediction pause,
  silent demo pre-roll so output is on screen before it is narrated, or
  defect. An unexplained long silence fails.
- Do keep pauses at sentence ends. A short pause after a finished
  sentence, longer before a new idea, is lecturer pacing. Keep the
  thought active across a prediction pause: the question must still be
  answerable when narration resumes.
- Do check the head and tail of the master: no long dead air before the
  first word, no narration clipped at the end, last caption cue ending
  before the video ends (G21).
- Do not insert silence inside a sentence or between words that belong
  together, and do not add a hold after every full stop. That produces
  staccato narration and breaks compound terms apart.
- Do not mask a long silence with music, motion or filler narration.
  Shorten it, or justify it as a teaching pause with something on screen
  worth studying.

## Pronunciation

Technical narration is full of words a voice model can mangle: product
names, identifiers, version numbers, acronyms, file names, commands and
non-English words. Decide how each is spoken before the main pass, while
fixing it is still free.

- Do build a pronunciation list at script stage: every identifier,
  version number, acronym, command, file name and non-English term, with
  the spoken form the student should hear. Example decisions: whether a
  version is spoken digit by digit or as a number, whether an acronym is
  spoken as a word or spelled out, how a camel-case identifier is split.
- Do keep the spoken form and the written form separate. Slides and
  captions show the correct written form. If the voice input needs a
  phonetic spelling to say a term correctly, that spelling lives only in
  the voice input, never in captions, slides or the description.
- Do check the first generated turns containing listed terms before
  generating the rest, when the list is long or the terms are new. A
  systematic mispronunciation caught on turn two costs one fix; caught
  after the pass, it costs many.
- Do listen to every listed term in the assembled narration and record
  timestamps for the terms checked. A term that is spoken wrongly is a
  fix turn, regenerated with the same locked voice parameters.
- Do speak numbers the way the student must use them. A count, a version
  and a measurement are spoken so they can be matched to the value on
  screen, and the spoken value must equal the visible value (see doc 08).
- Do not let the voice guess at an identifier and hope. If the correct
  pronunciation is genuinely uncertain, say the term once, clearly, in a
  form a student can repeat, and show the written form on screen at the
  same moment.
- Do not respell captions to match a mispronunciation, and do not change
  the script wording to dodge a hard term the lesson needs. Fix the
  audio, keep the teaching.

## Narration content rules that affect audio

- Do narrate the subject: the data, the code, the numbers, the reasoning.
- Do not narrate pointing, highlighting, outlines, screen layout or the
  video-making process (M30, G43). Highlighting draws the eye silently.
  The banned-phrase grep over the final script is filed in QC with zero
  hits or justified subject-matter exceptions.
- Do disclose automated voice and typing in the description only, with
  the statement that every run and number is real (G28, G40). Never
  disclose it in narration or on slides.

## Acceptance criteria

Voice and audio pass only when all of the following hold, with evidence
filed in the QC report:

- [ ] Every turn tabled with the same explicit reference_id, model and
      speed; no turn generated without them; any voice change is
      whole-video with comparison sample and Canon approval recorded.
- [ ] Voice generated after storyboard gate and critic pass; one main
      pass plus named small fixes; script words, bytes, pass and fix
      counts, and cost estimate method recorded; no exact charge claimed
      without billing data.
- [ ] Per-turn median pitch table filed with range and method; one
      cluster, or every outlier listened to and resolved; no second
      voice cluster remains.
- [ ] Every join listened to at normal speed with notes; fix turns
      re-checked at both neighbouring joins for pitch and sound.
- [ ] Final encoded master measures about -16 LUFS integrated (within
      1.5 LU) and true peak at or below -1 dBTP; values recorded with
      master file name and SHA-256; audio QC script output filed.
- [ ] Silence detection run on the final master; every silence over
      2.5 seconds explained; no mid-sentence inserted silence; head and
      tail clean.
- [ ] Pronunciation list built before generation; every listed term
      listened to in the assembled narration; mispronunciations fixed by
      regeneration; captions and slides keep correct written forms.
- [ ] Banned-phrase grep over the final script filed with zero hits or
      justified exceptions; disclosure line present in the description.
