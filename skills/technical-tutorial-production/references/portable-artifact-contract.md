# Portable artifact contract

Use the same project layout across OpenCode, Grok-based agents, Pi, Codex, Cursor, or a custom harness. Tools may differ; artifact names and meanings do not.

```text
tutorial-project/
├── production-state.json
├── spec/
│   ├── lesson.json
│   ├── environment.json
│   └── voice.json
├── rehearsal/
│   └── rehearsal.json
├── recording/
│   ├── recording-plan.json
│   ├── take.session.json
│   ├── take.events.jsonl
│   ├── recording-audit.json
│   └── take.mp4
├── teaching/
│   ├── beats.json
│   ├── discourse.json
│   ├── master-script.txt
│   ├── narration.json
│   ├── narration-audit.json
│   └── pre-render-critic.json
├── audio/
│   ├── tts-manifest.json
│   ├── duration-report.json
│   └── turns/
├── build/
│   ├── timeline.json
│   ├── silence-plan.json
│   ├── screen-actions.json
│   └── render-manifest.json
└── final/
    ├── tutorial.mp4
    ├── render-report.json
    ├── final-narration-audit.json
    └── final-critic.json
```

## Canonical ownership

| Artifact | Owns |
|---|---|
| `lesson.json` | learner, outcome, claim, proof, scope, technical truth |
| `environment.json` | machines, paths, editor, capture, event logger, renderer adapters |
| `voice.json` | provider-neutral voice policy plus provider-specific adapter settings |
| `rehearsal.json` | proven before/after state, fixtures, commands, expected and observed output |
| `recording-plan.json` | on-camera action sequence and planned holds/silence |
| `take.events.jsonl` | append-only capture-clock events |
| `recording-audit.json` | raw sidecar/media validation and reviewed input hashes |
| `beats.json` | pedagogical meaning grouped from events |
| `discourse.json` | narrative arc, teacher turns, and silence bridges |
| `master-script.txt` | the approved continuous spoken lesson before timing splits |
| `narration.json` | approved turn text, anchors, pronunciation, and performance direction |
| `duration-report.json` | measured duration and provider result for every generated turn |
| `timeline.json` | measured global schedule and media edits |
| `silence-plan.json` | compiled gaps and the fixed V6 silence policy used by the final audit |
| critic files | independent approval evidence |
| `render-report.json` | duration, streams, codec inspection, and hash of the rendered video |
| `production-state.json` | gate status and artifact hashes |

## Exchange rule

When moving from one agent to another, transfer the project directory. The receiving agent must run the gate checker before acting. It must not regenerate an already approved upstream artifact merely because it would have written it differently.

If an upstream artifact changes, invalidate and rerun the dependent gates. Do not silently preserve a critic pass against obsolete narration or a timeline against obsolete TTS.

## Minimum event schema

Each JSONL event contains:

```json
{
  "id": "event-004",
  "start": 52.4,
  "end": 66.8,
  "type": "code_edit",
  "purpose": "The list endpoint requests one page instead of the whole catalog",
  "state": "active",
  "file": "ProductController.java",
  "before": "List<Product> list()",
  "after": "Page<ProductResponse> list(Pageable pageable)",
  "concepts": ["pagination", "API contract"],
  "visible_evidence": ["Page<ProductResponse>", "Pageable pageable"]
}
```

Verification events add `command`, `expected`, and `observed`. Holds add `duration` and the evidence the learner should inspect.

When a verification supports more than a single status or exit code, add structured
`assertions` and `proof_status`. The observed object must contain every field the narration
will claim. A visible JSON response plus `"observed": "HTTP 200"` is not sufficient evidence
for claims about content count, page number, total elements, protocol state, or data values.

## Teacher-turn schema

`discourse.json` groups beats before prose is timed:

```json
{
  "opening_problem": "The list endpoint returns the entire catalog",
  "throughline": "A list endpoint should expose a bounded page contract",
  "proof_arc": "Compare page zero and page one while total elements stays constant",
  "payoff": "Content changes by page; total catalog size does not",
  "next_bridge": "Use page metadata to design navigation",
  "teacher_turns": [
    {
      "id": "turn-03",
      "beat_ids": ["beat-compile", "beat-http-proof"],
      "purpose": "Separate structural proof from behavioral proof",
      "continues_from": "The new paging contract is complete",
      "hands_to": "The application startup wait"
    }
  ],
  "silence_bridges": [
    {
      "after_turn_id": "turn-03",
      "before_turn_id": "turn-04",
      "kind": "process-wait",
      "reason": "The application must finish starting before the HTTP proof",
      "screen_evidence": "Startup log reaches the ready state"
    }
  ]
}
```

Write and approve `master-script.txt` as one coherent lesson first. `narration.json` then adds
screen anchors, pronunciation, actual TTS duration, and critic review while reproducing the
master's normalized words exactly and in order. TTS assets are generated per teacher turn,
never per sentence by default. The compiler derives `silence-plan.json`; agents and critics may
not invent new silence categories or raise its numeric limits.
