# Universal production protocol

The protocol is model-independent. A model may choose different tools, but it must consume and produce the same artifacts and pass the same gates.

## 1. Capability discovery

Read `environment.json`. Confirm which machine owns the repository and display, how commands reach it, which editor and capture tool are available, how events are logged, and which TTS and renderer adapters exist.

Capability discovery may change commands. It may not change the lesson, evidence standard, or artifact schemas.

## 2. Lesson specification

Create `lesson.json` before editing or recording. The lowest-level segment outcome wins over broad course language.

Define:

- observable course, module, lesson, and segment outcomes;
- learner-known, teaching-now, and do-not-assume concepts;
- previous and next segment;
- one claim or behavior for the take;
- claim-bearing code or configuration;
- happy proof and meaningful failure proof where applicable;
- technical sources of truth;
- explicit exclusions.

Reject “understand X” as the sole outcome. State what the learner should be able to explain, predict, diagnose, configure, or build.

## 3. Rehearsal

Implement and verify the complete final state off camera. Save exact before/after code, commands, expected results, observed results, fixtures, and known waits in `rehearsal.json`.

Rehearsal prevents syntax recovery, dependency edits, seed changes, and exploratory debugging from becoming accidental teaching footage.

After rehearsal, restore the intentional before state without discarding unrelated user work.

## 4. Recording plan

Create `recording-plan.json` from the lesson and rehearsal truth. Every planned action must have an instructional purpose.

Prefer:

`prove previous -> frame problem -> type claim -> compile/validate -> run if necessary -> predict proof -> execute proof -> interpret evidence -> hold payoff`

Plan stable holds at completed code, decisive compile output, protocol state, and proof results. Plan silence for visually dense typing, logs, JSON, route tables, or packet traces.

## 5. Recorded take and event log

Start capture and event logging from the same zero point. Append, do not rewrite, events during the take.

An event records at least:

- start and end or start plus known duration;
- type;
- purpose;
- active/stale/intentional-error state;
- visible evidence;
- before/after for edits;
- expected/observed for verification.

Stop and reject a take when claim code is broken, proof is wrong, the event log is empty, capture bytes are invalid, or clutter obscures the decisive evidence.

## 6. Teaching plan

Convert events into a small number of teaching beats. A beat answers one learner question and connects one central idea to visible evidence.

Do not place finished narration in events. Do not make one beat per import, line, keystroke, or terminal command.

## 7. Discourse plan

This stage prevents robotic narration.

Create `discourse.json` before drafting prose:

- `opening_problem` — the tension the learner should care about;
- `throughline` — the causal idea repeated and developed across the segment;
- `proof_arc` — what will be predicted, observed, and interpreted;
- `payoff` — the final durable understanding;
- `next_bridge` — why the next segment follows;
- `teacher_turns[]` — connected spoken passages grouping one or more beats;
- `silence_bridges[]` — what thought is introduced before silence and resumed after it.

A teacher turn is normally two to five connected sentences. A one-sentence turn is allowed for a precise cue or confirmation, not as the default shape of the lesson.

## 8. Narration drafting

Draft the entire segment with the discourse plan and adjacent turns visible. The prose should feel like one person thinking with the learner, not independent JSON fields filled in isolation.

Save the global draft as plain spoken text in `teaching/master-script.txt`. It must not contain
stage directions or production notes. After the global draft sounds natural:

1. split it into teacher turns;
2. anchor each turn to evidence;
3. add pronunciation and performance direction;
4. estimate timing;
5. run the naturalness and pedagogy critics.

The concatenated turn text must reproduce the master exactly after whitespace normalization.
Read [narration-fit.md](narration-fit.md) and run the estimated compiler before any provider call.

## 9. TTS and synchronization

Generate one audio asset per teacher turn so local revisions do not require regenerating the whole lesson. Preserve paragraph-level continuity through consistent voice settings and explicit performance directions.

Measure actual audio duration. Recompile the timeline and compiled silence plan. If a turn does not fit:

1. remove redundancy, not reasoning;
2. move secondary material out of the segment;
3. divide at a genuine thought boundary;
4. extend or re-record a stable visual hold.

Do not make TTS unnaturally fast. Do not reduce connected teaching into slogans merely to fit a take.
Do not use an override to authorize a hold above 12 seconds or total generated holds above 15%
of the source. No planned or renamed silence may exceed 20 seconds.

## 10. Rendered review

Review the actual muxed video, not only the JSON.

Check:

- the voice refers to evidence while it is visible;
- dense visuals have reading time;
- long silence is intentional and bridged;
- speech bursts are not unnaturally fast;
- proof claims match observed output;
- stale warnings and logs are ignored;
- the lesson ends with a durable idea, not a generic command or slogan.

Revise the smallest affected teacher turn, regenerate its audio, recompile, and render again.
Run the final narration audit with the compiled silence plan and voice profile. Approve only after
that deterministic audit, the final critic, and `production-state.json` all pass against current
artifact hashes.
