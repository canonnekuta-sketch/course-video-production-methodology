# Fish Audio and FFmpeg adapter

Use this adapter when Fish Audio generates the course voice and FFmpeg renders one silent
screen recording plus measured teacher-turn WAV files. It replaces lesson-specific timing
arrays and hard-coded `adelay` shell scripts.

## Voice configuration

Keep credentials outside the project. The environment may load them from its existing
secret mechanism, but the adapter receives only the configured environment-variable name.

```json
{
  "voice_role": "calm experienced technical instructor",
  "target_wpm": 150,
  "audio_format": "wav",
  "sample_rate": 44100,
  "pronunciations": {
    "/products": "slash products",
    "Pageable": "pageable"
  },
  "provider_adapter": {
    "name": "fish-audio",
    "credential_env": "FISH_API_KEY",
    "reference_id": "environment-owned-reference-id",
    "backend": "s2.1-pro-free",
    "fallback_backends": ["s2-pro"],
    "speed": 0.96,
    "latency": "normal",
    "normalize": true,
    "sdk_paths": ["/workspace/studio/.venv/lib/python3.13/site-packages"]
  }
}
```

`reference_id`, SDK paths, and backends are environment configuration, not universal
pedagogy. Never copy connector secrets, API keys, authentication files, shell history, or
cookies into a tutorial project or skill bundle.

## Measured production sequence

First compile the approved teacher turns to obtain the provider-neutral TTS manifest:

```bash
python3 <skill>/scripts/compile_tutorial.py <project>
```

Generate one WAV per teacher turn. The explicit confirmation flag prevents an inspection
or dry run from accidentally spending provider credits:

```bash
export FISH_API_KEY='loaded-by-the-environment-secret-mechanism'
python3 <skill>/scripts/fish_tts_adapter.py synthesize <project> \
  --confirm-provider-call
```

The adapter preserves each turn's complete text, uses a stable voice and speed, measures
the resulting WAV with ffprobe, and writes durations to both `audio/tts-manifest.json` and
`teaching/narration.json`. It uses fallback backends only when synthesis fails. It does not
increase speech speed to force a turn into the recording.

If audio already exists, measure without making a provider call:

```bash
python3 <skill>/scripts/fish_tts_adapter.py measure <project>
```

Compile again using measured durations:

```bash
python3 <skill>/scripts/compile_tutorial.py <project> --require-measured
```

If compilation rejects a hold, revise narration or re-record the visual. V6 has no large-hold
override.

## Render

Inspect the deterministic FFmpeg plan before rendering:

```bash
python3 <skill>/scripts/ffmpeg_single_take_renderer.py plan <project>
```

Render only after the measured timeline is accepted:

```bash
python3 <skill>/scripts/ffmpeg_single_take_renderer.py render <project>
```

The renderer:

- consumes `build/render-manifest.json`, `build/timeline.json`, and the measured TTS manifest;
- inserts approved hold frames from the timeline;
- places each WAV at its compiled `timeline_start`;
- mixes against a silence bed;
- writes H.264, `yuv420p`, AAC, and fast-start MP4 by default;
- probes the resulting video and writes `final/render-report.json` with its SHA-256 hash.

The bundled renderer intentionally supports one source take. Multi-clip lessons, captions,
semantic highlights, zooms, and code-native compositions require an environment renderer
that consumes the same manifests. Do not pretend unsupported screen actions were rendered.

## Final review

Run narration audit against the actual video, then complete the final teaching critic:

```bash
python3 <skill>/scripts/narration_audit.py \
  <project>/teaching/narration.json \
  --video <project>/final/tutorial.mp4 \
  --silence-plan <project>/build/silence-plan.json \
  --voice <project>/spec/voice.json \
  --out <project>/final/final-narration-audit.json \
  --strict
```

The deterministic audit rejects unplanned gaps above eight seconds, process or transition waits
above twelve seconds, any silence above twenty seconds, and speech above the voice profile's
maximum. The final critic must still inspect the rendered video and confirm that the voice refers
to evidence while it is visible. It cannot waive a deterministic failure. A successful FFmpeg
command proves media integrity, not pedagogical quality.
