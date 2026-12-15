# Integration contract

This skill is renderer- and TTS-provider-neutral. The agent owns instructional judgment; adapters own pixels and audio bytes.

## Stage boundary

```text
lesson spec + source truth
        -> screen events + teaching beats
        -> discourse arc + global master script
        -> exact teacher-turn split + estimated fit
        -> deterministic compile
        -> screen-actions.json + tts-manifest.json
        -> renderer adapter + TTS adapter
        -> measured TTS durations
        -> final compile and synchronized render
        -> teaching critic
```

## TTS adapter

For every `tts-manifest.json` segment, generate one audio file named by the stable teacher-turn `id`. Preserve the text exactly unless the project explicitly authorizes pronunciation-only SSML changes. Do not split a turn into sentence-sized generations by default; doing so resets prosody and recreates the stop-start failure this system is designed to prevent.

The adapter should return measured durations:

```json
{
  "01-api-boundary": 18.72,
  "02-explicit-mapping": 16.31
}
```

Write each value into the corresponding teacher turn as `actual_duration_seconds`, then compile again. The compiler schedules measured audio, emits `build/silence-plan.json`, and creates bounded visual holds where appropriate.

Do not time-stretch speech as the default synchronization strategy. Re-plan the visual or narration when measured audio does not fit.

Automatic hold repair is bounded. An individual generated hold may not exceed 12 seconds and
total generated holds may not exceed 15% of source duration. These limits cannot be raised by
manifest configuration or command-line override. Longer repairs usually expose a recording-plan
or narration failure. Re-record a deliberate live hold or reduce secondary narration instead of
shipping a conspicuous frozen terminal.

## Renderer adapter

The renderer consumes:

- `timeline.json` for media order, global beat timing, and hold-frame edits;
- `screen-actions.json` for semantic highlights, zooms, crops, cursor rests, and diagram states;
- one TTS audio file per manifest segment;
- the source media or code-native composition.

Renderer-specific code resolves semantic targets such as `controller method signature` or `OSPF neighbor state column` into coordinates, DOM selectors, composition props, or editor ranges. Keep those coordinates out of the pedagogical plan.

## Existing recordings versus generated visuals

For an existing recording, event extraction may begin from video frames, but source code and recorded output outrank visual inference. Holds repeat a stable frame or short loop.

For code-native video generation, capture structured events during creation. The planner may request a longer hold or different focus before rendering, which is preferable to reconstructing intent from the final MP4.

## Critic placement

Run the semantic critic twice:

1. after the initial teaching beats, before expensive rendering or TTS;
2. after measured timing and final synchronization, checking the rendered evidence.

The second pass may fix temporal alignment or cognitive load, but it must not introduce unsupported narration.

The final renderer writes a report containing the output hash, container duration, individual
video and audio stream durations, and stream probe. Each duration must match the compiled visual
timeline within 0.25 seconds, and the output must contain exactly one video and one audio stream.
The render gate must approve that exact file before the final teaching critic begins.
