# Recording host/Grokbot recording adapter

This adapter covers the recording half of the universal protocol when an agent drives
Neovim and terminals through tmux while `rec-session.py` captures the display and writes
JSONL events. The names Recording host and Grokbot describe an environment and harness, not a
pedagogical variant. The canonical artifacts remain the same for OpenCode, Pi, Codex,
or another model.

## Current component mapping

| Environment component | Responsibility | Canonical destination |
|---|---|---|
| `lesson-*.json` | Mission, learner state, segment claim, visible proofs | `spec/lesson.json` |
| `*_prep.py` | Rehearse, seed fixtures, verify the final state, restore the intentional before-state | `rehearsal/rehearsal.json` plus operational logs |
| `rec-session.py` | Own capture time zero, video process, event append, and session metadata | `recording/take.*` |
| `*_take.py` | Perform only planned on-camera actions and emit capture-clock events | `recording/take.events.jsonl` |
| `EVENT-LOG.md` | Legacy event documentation | this skill's event contract |

Do not merge these responsibilities into one improvised prompt. The preparation script
may change fixtures and explore failures off camera. The take script must be deterministic,
readable, and limited to claim-bearing actions.

## End-to-end recording example

Assume the lesson is pagination: change `GET /products` from unbounded `findAll()` to a
Spring Data `Page`, then prove page zero and page one are different slices of the same
catalog.

### 1. Create and approve the lesson spec

The lesson must exist before recording. It should state:

- the learner already knows controllers and JSON;
- the segment teaches `Pageable`, `Page`, and bounded list responses;
- the claim is that the endpoint returns one requested page, not the entire catalog;
- the proof asserts the HTTP status, page number, page size, content count, and total;
- adjacent topics such as custom serialization remain out of scope.

Legacy keys such as `course_mission`, `module_mission`, `on_camera_proofs`, and
`claim_code` are accepted by the importer and normalized. New lessons should use the
canonical schema directly.

### 2. Rehearse and prepare off camera

Run the environment-owned preparation script before capture. It may seed enough products,
compile the final code, start the application, clean the terminal panes, position Neovim,
and restore the exact before-state.

The preparation step must be idempotent. Never kill a hard-coded process ID. Resolve the
owned process from the configured pane or a session-owned PID file. Never discard unrelated
repository changes while restoring the lesson's before-state.

Save exact rehearsal truth in `rehearsal/rehearsal.json`; a `/tmp` log alone is diagnostic,
not a portable artifact.

### 3. Start capture

Start `rec-session.py` with the lesson attached. The recorder establishes time zero before
any on-camera action and creates the MP4, event JSONL, lesson copy, and session sidecar.

The session runner should reject a missing lesson, a second active session, an invalid
capture process, or a stale ownership marker that has not been explicitly recovered.

### 4. Perform the deterministic take

Run the lesson-specific take script. For the pagination example the planned sequence is:

1. show the old unbounded response;
2. type only the `Page`/`Pageable` imports and method body;
3. compile and hold `BUILD SUCCESS`;
4. start the application;
5. predict and request page zero;
6. hold the JSON long enough to read;
7. request page one and hold the changed content plus stable total.

Every event needs capture-clock timing, purpose, state, and visible evidence. Code edits
also need before and after. Verification events need machine-readable assertions, not only
a prose expectation.

Use this proof shape:

```json
{
  "id": "event-006",
  "start": 91.2,
  "end": 97.8,
  "type": "terminal_test",
  "purpose": "page zero returns a bounded slice",
  "state": "active",
  "command": "curl ...?page=0&size=2",
  "visible_evidence": ["HTTP 200", "number: 0", "size: 2", "two content items"],
  "expected": "HTTP 200 with page number 0, size 2, two items, and totalElements at least 3",
  "observed": {
    "http_status": 200,
    "number": 0,
    "size": 2,
    "content_count": 2,
    "total_elements": 3
  },
  "assertions": [
    {"field": "http_status", "operator": "eq", "expected": 200, "observed": 200, "passed": true},
    {"field": "content_count", "operator": "eq", "expected": 2, "observed": 2, "passed": true},
    {"field": "total_elements", "operator": "gte", "expected": 3, "observed": 3, "passed": true}
  ],
  "proof_status": "pass"
}
```

Parsing only `HTTP 200` is insufficient when the narration claims that two items were
returned or the total stayed constant. The take may look correct to a person while still
being unverifiable by a later agent.

Log an event after the action has a known end, or use explicit append-only start and close
records. Do not leave most code, compile, and run events without an end time and expect the
narration planner to guess their intervals.

### 5. Stop and validate in a finally path

The orchestration harness owns cleanup. It must stop capture even when the take script,
compile, or HTTP proof fails. A take is rejected when:

- ffprobe cannot read the MP4;
- an event lies outside the media duration;
- the event log is empty or out of order;
- a verification lacks expected and observed evidence;
- an assertion fails;
- the visible proof does not support the lesson claim.

Run:

```bash
python3 <skill>/scripts/recording_audit.py \
  --lesson <recording-id>.lesson.json \
  --session <recording-id>.session.json \
  --events <recording-id>.events.jsonl \
  --video <recording-id>.mp4 \
  --output <recording-id>.recording-audit.json
```

Warnings identify migration debt such as missing stable IDs, state, evidence, or end times.
Errors reject the take. Do not hide errors by normalizing the sidecars.

### 6. Import into the portable project

After the raw audit is acceptable, initialize the canonical project and import the take:

```bash
python3 <skill>/scripts/production_gate.py init <tutorial-project>

python3 <skill>/scripts/import_recording_host_recording.py \
  --project <tutorial-project> \
  --lesson <recording-id>.lesson.json \
  --session <recording-id>.session.json \
  --events <recording-id>.events.jsonl \
  --video <recording-id>.mp4 \
  --audit <recording-id>.recording-audit.json
```

The importer copies media, normalizes legacy lesson keys, assigns stable event IDs, converts
comma-separated concepts to arrays, and records when missing event ends were inferred from
the next event or media duration. It never changes the raw sidecars.

The importer refuses to replace canonical artifacts unless the operator explicitly passes
`--force`. When replacing an approved take, invalidate the `recorded_take` gate and every
downstream gate first.

`spec/environment.json`, `spec/voice.json`, `rehearsal/rehearsal.json`, and
`recording/recording-plan.json` remain independently owned artifacts. Supply or create them
before passing their gates. Do not claim the recorded-take gate merely because import
succeeded.

### 7. Continue with any model

Transfer the canonical project and this skill to the next agent. It runs
`production_gate.py check` and `status`, then continues from teaching beats. Grokbot may
record, OpenCode may write narration, a custom TTS service may synthesize audio, and Codex
may critique the render; all of them see the same approved evidence and stage hashes.

## Required improvements to legacy take generators

- Move absolute paths, tmux panes, display, delays, and commands into `environment.json`.
- Replace hard-coded process IDs with session-owned process resolution.
- Emit start and end timing for all material events.
- Parse response bodies into structured observations and assertions.
- Save rehearsal and proof reports inside the tutorial project, not only `/tmp`.
- Stop capture and preserve diagnostics through a guaranteed cleanup path.
- Validate the source MP4 and raw event log before narration begins.
- Keep TTS and muxing in separate adapters; the recording script must not write pedagogy.
