# Environment profile

Keep universal teaching rules out of machine-specific instructions. Put operational details in `spec/environment.json`.

## Schema

```json
{
  "profile_id": "recording-host-shop",
  "repository_owner": {
    "host": "recording-host",
    "transport": "ssh",
    "working_directory": "/srv/workspace/shop-api",
    "path_prefix": "/root/.local/bin:/usr/local/bin:/usr/bin"
  },
  "off_camera_agent": {
    "harness": "configured-harness",
    "protected_sessions": ["example-pane"]
  },
  "camera": {
    "display": ":99",
    "resolution": "1280x720",
    "fps": 25,
    "layout_profile": "three-pane-terminal"
  },
  "editor": {
    "command": "/root/.local/bin/nvim",
    "profile": "clean-teaching",
    "typing_mode": "character-at-a-time",
    "character_delay_seconds": 0.12,
    "line_delay_seconds": 0.5
  },
  "capture": {
    "adapter": "rec-session.py",
    "event_clock": "capture-zero",
    "master_codec": "mpeg4"
  },
  "renderer": {
    "adapter": "ffmpeg",
    "delivery_codec": "h264",
    "pixel_format": "yuv420p",
    "audio_codec": "aac"
  }
}
```

The example values describe one environment, not universal requirements. Another environment may use a browser IDE, OBS, Remotion, a local desktop, or a different editor while preserving the lesson/event/beat/turn contracts.

## Adapter rule

An agent adapter translates canonical actions into tool calls:

- `open_file_at_claim`
- `type_claim_lines`
- `start_capture`
- `append_event`
- `compile_or_validate`
- `run_proof`
- `hold_evidence`
- `stop_capture`
- `synthesize_turn`
- `render_timeline`

Do not store pedagogy in adapter code. Do not store machine credentials, protected-pane details, or provider secrets in the universal skill.

## Voice profile

Keep a provider-neutral layer:

```json
{
  "voice_role": "calm experienced technical instructor",
  "target_wpm": 150,
  "speed_policy": "stable-course-voice",
  "audio_format": "wav",
  "sample_rate": 44100,
  "pronunciations": {
    "201": "two hundred one",
    "/products": "slash products",
    "findAll": "find all"
  },
  "provider_adapter": {
    "name": "configured-provider",
    "voice_id": "environment-owned-value",
    "model": "environment-owned-value"
  }
}
```

Provider IDs may be present in the project profile when appropriate, but the production protocol must not depend on one provider.
