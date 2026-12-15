# 02 Teaching and script

## Lecturer standard

- Present as a university lecturer teaching students. Never assume
  prior knowledge.
- Explain every new element on screen at or before its first
  appearance: code, file, command, number, label, diagram part, tool
  panel and result.
- Define every technical term in plain language at first use, in
  narration and on screen.
- Show the mechanism, not only the outcome. The viewer learns why,
  not only what happened.
- Put a worked example before abstraction where the topic allows.
- Shape content for learning: fewer words, one idea per panel,
  diagrams with every part labelled.
- Keep teaching clarity ahead of length. A complete lesson may run
  long. Never pad to fill time, and never cut a needed explanation to
  hit a duration.
- Keep internal production detail out of narration and visuals: no
  internal numbering, no chapter lists, no production errors, no AI
  procedures. Disclose automated voice and typing, and any playback
  speed other than real speed, in the description and QC records
  only.

## Lesson arc

Write every lesson in this order:

1. Goal. State at the start what the whole work is trying to achieve
   and what success looks like, in measurable terms. State the
   learning goal as what the viewer will be able to predict or do.
2. Prediction. Before each key result, ask for a prediction as a
   lecturer question, with a real pause. Check the prediction
   immediately after the result.
3. Definitions and mechanism. Define terms at first use. Build the
   mental model step by step, one idea per beat.
4. Demonstration. Prove each claim with a real run, table or source.
   Narrate results only after the output is visible on screen.
5. Misconception. Name at least one common misconception and correct
   it with evidence, not assertion.
6. Interpretation. Say what the result means, what it does not prove,
   and where it would differ on the viewer machine.
7. Recap. Return to the opening goal and predictions. Check
   explicitly whether the goal was achieved, using the measured
   result. State what students should see if they follow the steps.
8. Practice and checklist. End with a practice exercise, a checklist
   of every step in order, a way to check the numbers, and honest
   limits: what the demonstration does not show.

Deliver the title and thumbnail promise in the first 30 seconds. Do
not promise in the title what the video does not deliver.

## Interweave theory and practical

- Alternate concept, immediate practical demonstration,
  interpretation, next concept, practical check.
- Never structure a main lesson as one long theory block followed by
  one long practical block.
- Make transitions subject logic, never screen mechanics. The reason
  to move is that the idea now needs proof, or the proof now needs
  explaining.
- Complete setup still comes before the first step that needs it.
  The closing checklist still gathers all steps in order.
- After each practical proof, return to the theory surface and write
  the result into the map or summary before the next concept.
- Main lessons stay complete lecturer style even if longer. Shorter
  task-focused videos are a separate format, only when Canon asks.

## Followable end to end

A student must be able to reproduce the work without guessing or
missing information. Include, in narration and copyable form:

- Prerequisites, accounts needed, and how credentials are handled
  without ever showing a secret.
- Exact versions, install commands, environment variables, file
  layout, dataset source, revision and download where relevant.
- Exact commands and flags, and the meaning of each output line that
  matters.
- Any plan, cost or safety check before a launch or paid step, with
  the expected result of that check stated before it runs.
- Failure points: what can go wrong, how to recognise it, and what
  to do next.
- Evaluation, scoring or verification steps, and the expected result
  at each stage.
- Cost where relevant, stated plainly, including when the cost is
  zero and under what conditions.

Slow down and emphasise at setup and at any step a first-time follower
could get wrong. Repeat critical values. Put copyable commands and
files in the description or evidence package. The critic pass audits
for steps a first-time follower would guess at. See 03.

If a step cannot be shown honestly, say so in the video and the
description, and change the lesson if the claim no longer holds. See
04 for demo honesty.

## No meta-narration

Narration teaches the subject. It never narrates screen mechanics or
the production process. Highlighting draws the eye silently.

Banned in narration and screen text, as production instructions or
AI telltales:

- welcome, in this lesson, let us, here is
- pause here and predict, as a production instruction
- I will point to each one, a coloured outline will appear
- as you can see, notice, watch, on screen are
- any mention of pointing, highlighting, outlines, pointer colours,
  screen layout directions, or how the video was made

Ask predictions as a lecturer question about the subject, with a real
pause, not as an instruction to operate the player. Speak about the
data, the code, the numbers and the reasoning.

Run a banned-phrase grep over the final script before voice
generation and again in QC. Zero hits required, decimal-number uses
of the word point excepted. Quote the grep result in QC.

## Sentence craft

- Write short sentences. One idea per beat. Complete sentences with
  pauses at sentence ends, so narration sounds like a teacher.
- Prefer concrete nouns and measured numbers over adjectives. State
  counts as proof. Label timings as noisy before any timing appears.
- Define before use, every time a term, file, flag or number first
  appears. Do not rely on a previous video having defined it.
- Name the exact thing being discussed at the moment the highlight
  lands on it, so narration and screen match word for word in
  meaning. The manifest trigger word comes from this sentence. See
  06.
- Avoid templated filler and repeated sentence shapes. Vary rhythm
  the way a lecturer does, without losing precision.
- Read the script aloud, or have the critic read it cold, before
  voice generation. Fix any sentence that needs a second hearing.
- Use no em dashes. Use commas, colons or full stops.
- Keep one high-quality voice throughout the whole video, never
  mixed. Standard voice settings and per-turn evidence are in 05.
  Write for that voice: short beats, clear numbers, no tongue
  twisters stacked in one sentence.

## Pronunciation: spoken form versus screen form

Screen text, captions and the description always carry the correct
spelling of names, commands, flags, file names and technical terms.
The spoken script may respell a word phonetically so the voice says
it correctly. Keep the two forms separate and deliberate.

- Maintain a pronunciation table in the script file: screen form,
  spoken respelling, and where it occurs. Example pattern only:
  screen form as written correctly, spoken form respelled by sound.
- Respell only where the voice demonstrably mispronounces the correct
  spelling. Test with a short voice sample before the full pass.
- Spell out symbols, flags and abbreviations in speech when a student
  must type them exactly, and show the exact characters on screen at
  the same moment.
- Read numbers, versions and counts in the form a lecturer would say
  them, while the screen shows the exact digits.
- Captions use the correct screen spelling, word-aligned to the
  audio, never the phonetic respelling. See 06.
- Listen to every respelled term in the rendered narration. A correct
  spelling on screen does not excuse a wrong sound in audio.
- Never respell in a way that changes meaning, invents a different
  term, or hides the real name from the student.

## Do

- Do state the goal, ask predictions, correct a misconception, recap
  against the goal, and set practice, in every main lesson.
- Do interweave theory and practical with subject-logic transitions.
- Do slow down at setup, checks, launch and scoring.
- Do disclose shortfalls and limits in the lesson itself.

## Do not

- Do not assume prior knowledge, skip definitions, or explain an
  element after it has already appeared unexplained.
- Do not narrate pointing, highlighting, layout or production steps.
- Do not use banned phrases, em dashes, internal numbering or chapter
  lists in narration or visuals.
- Do not shorten a lesson by removing steps a follower needs.
- Do not let the spoken respelling leak into captions or screen text.

## Acceptance criteria

- A first-time viewer can state the goal, the mechanism, the measured
  result, whether the goal was achieved, and the steps to reproduce
  it, after one watch.
- Every term and screen element is defined at or before first use.
- Prediction, misconception, recap, exercise, checklist and limits
  are all present and tied to evidence.
- Banned-phrase grep returns zero hits. No em dashes anywhere.
- Pronunciation table exists, respellings are tested, captions carry
  correct spelling.

## Evidence required

- Final script with goal, predictions, misconception, recap, exercise
  and checklist identifiable by section.
- Banned-phrase grep output with zero hits, quoted in QC.
- Pronunciation table and short test-sample verdict for respelled
  terms.
- Critic pass record from 03 showing guessed-step audit passed before
  voice generation.
