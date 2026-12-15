# Narration fit and teacher presence

Use this reference after the continuous lesson has been drafted and before any paid TTS call.
Its purpose is to keep natural teaching compatible with the recorded visual sequence.

## Separate writing from fitting

Write the spoken lesson as one plain-text master in `teaching/master-script.txt`. It contains
only words the learner will hear: no timestamps, stage directions, JSON fields, or production
notes. Approve its pedagogy and natural voice before splitting it.

Then copy the master, in order and without rewriting, into `teaching/narration.json` teacher
turns. The deterministic compiler rejects a split whose normalized turn text does not exactly
reproduce the master. If the fitted script needs substantive editing, revise the master first
and invalidate its prior approval.

## Fit before synthesis

Run the compiler with estimated durations before generating TTS. It tests every turn against
its visual window. A long script is not made compatible merely by lowering TTS speed or
freezing the last visible frame.

Resolve an overrun in this order:

1. Remove repetition or adjacent theory from the master.
2. Move a sentence into an earlier compatible soft teaching window.
3. Split at a genuine change of thought, keeping the original word order.
4. Re-record a live visual action or useful hold.
5. Use a small generated hold only for the remaining mismatch.

Generated holds are synchronization repairs. One may not exceed 12 seconds, and all generated
holds together may not exceed 15 percent of source duration. These limits cannot be raised by
project configuration, a critic note, or a command-line override.

## Hard and soft placement

Hard anchors are claims that depend on visible evidence. Do not name a response value, error,
protocol state, route, test result, or completed code element before it appears.

Soft teaching windows carry explanation that remains true while the learner watches related
typing, startup, command execution, or a stable result. Use them for intent, mechanism,
prediction, misconception repair, and connection. If a command takes thirty seconds, the
choice is not limited to premature field reading or thirty seconds of silence: place relevant
prediction or conceptual explanation inside the wait, compress the wait, or re-record it.

Do not move an entire explanation onto the final proof frame. The result should close the
lesson, not become a static background for another miniature lecture. As a review signal,
interpretation of one terminal result should normally fit its live evidence window and should
rarely need more than about 70–110 spoken words.

## Silence bridges

Declare every planned gap longer than eight seconds in `teaching/narration.json`:

```json
{
  "silence_bridges": [
    {
      "after_turn_id": "turn-compile",
      "before_turn_id": "turn-result",
      "kind": "observation",
      "reason": "Learner reads the completed build result",
      "screen_evidence": "BUILD SUCCESS remains visible"
    }
  ]
}
```

Allowed kinds are `reading`, `observation`, `process-wait`, and `transition`. A model may not
invent a new category to waive a limit. Process waits and transitions may not exceed 12
seconds. No rendered silence may exceed 20 seconds, even when it is described as planned,
scripted, required, or justified.

The compiler writes `build/silence-plan.json` from the measured timeline. The final narration
audit compares actual detected silence with this compiled plan. A prose critic cannot replace,
rename, or override that result.

## Teacher presence

Global speech share is diagnostic, not a target to game. Roughly 40–75 percent is often useful
for an instructor-led technical walkthrough, but local behavior matters more:

- begin teaching within five seconds;
- do not abandon active construction;
- prime reading silence with a question or attention cue;
- resume by interpreting what the learner observed;
- avoid unbroken exposition that competes with dense code or terminal evidence;
- end within five seconds of the final visual while leaving a short inspection pause.

Use the voice profile's `target_wpm` and `max_wpm`. For early-intermediate technical teaching,
about 145–160 words per minute is usually a useful starting range. Measured TTS above the
project maximum is a blocking error, not a warning that can be accepted by the critic.

## TTS continuity

Generate paragraph-level teacher turns, not sentence clips. If the provider lacks previous-text
or continuation context, prefer fewer coherent turns with identical voice settings. Split only
where a human teacher would naturally redirect attention. Do not make every clip begin with an
orientation or end with a conclusion.

## Acceptance rule

The model writes and critiques meaning. Scripts enforce duration, hold, silence, stream, and
hash invariants. When a deterministic report fails, the production is blocked. The model may
revise an upstream artifact and run the gate again; it may not redefine the failed condition.
