---
name: technical-tutorial-production
description: >-
  Plan, record, narrate, render, and critique portable screen-based technical
  tutorials for programming, networking, systems, cybersecurity, and databases.
  Use when an agent must create a complete tutorial video or any of its lesson,
  recording, event-log, teaching-beat, natural narration, TTS, synchronization,
  or final-review stages. Protocol v6.
---

<!-- SUPERSEDED-NOTICE:START (managed by tools/apply_skill_notices.py) -->
> **Superseded rules notice (added in this repository, not part of the original skill).**
> Where this skill conflicts with the owner's playbook, methodology/playbook wins. The series resolutions are in
> methodology/SERIES-PLAYBOOK.md section 11 and methodology/narration-rules.md. Its protocol (global master first, separate writer and critic passes, measured TTS durations, hold and silence caps) is used for this series.
> - The Fish adapter's speed 0.96 and free backend (references/fish-ffmpeg-adapter.md), and drafts on a free tier (C18): replaced by Fish Sophia, reference_id 0efe38923c0b445ab09382e851ae1e30, on s3-pro, speed 0.9, for every master turn.
> - The suggested 140 to 160 words per minute (references/narration-naturalness.md, narration-fit.md): speed 0.9 runs near 120 words per minute, and length is estimated with that rate.
<!-- SUPERSEDED-NOTICE:END -->

# Technical Tutorial Production

Create a technical lesson, not a code-generation recording.

Protocol version: **6**.

The system is portable across agents because decisions live in canonical artifacts and deterministic gates, not in one model's memory or one giant prompt. Agent-specific commands belong in an environment profile; pedagogy and artifact contracts remain unchanged.

## Invariants

- The lesson specification and source/project state outrank video inference.
- Record only the code, configuration, commands, diagrams, and proofs that carry the lesson's claim. Complete ceremony and rehearsal off camera.
- Record structured events from the same clock as the capture. Do not reconstruct a missing event log from pixels and pretend it is authoritative.
- Screen events are not narration units. Group events into teaching beats.
- Teaching beats are not writing units. Group beats into connected teacher turns before writing narration.
- Narration adds reasoning, causality, prediction, interpretation, misconception repair, and connection. It does not read the screen.
- Write a plain-text global master before timing. Split turns must reproduce it exactly; revise the master rather than silently rewriting during alignment.
- Writer and critic are separate fresh-context passes, even when the same model performs both roles sequentially.
- Use measured TTS durations for the final timeline. Do not speed up speech to rescue a weak recording.
- A semantic critic cannot waive deterministic limits by renaming a gap, hold, or failed invariant.
- The final rendered video must pass screen-truth, pedagogy, naturalness, timing, and technical-proof gates.

## Start here

Read [references/universal-production-protocol.md](references/universal-production-protocol.md) for the stage sequence. Read [references/portable-artifact-contract.md](references/portable-artifact-contract.md) when creating the workspace or exchanging work between agents. Read [references/environment-profile.md](references/environment-profile.md) when adapting the process to a machine, editor, recorder, TTS provider, or renderer.

For narration, always read [references/narration-naturalness.md](references/narration-naturalness.md), [references/narration-standard.md](references/narration-standard.md), [references/narration-fit.md](references/narration-fit.md), and [references/critic-rubric.md](references/critic-rubric.md). For programming or networking decisions, read [references/domain-guides.md](references/domain-guides.md). For renderer/TTS integration, read [references/integration-contract.md](references/integration-contract.md).

When the environment uses Fish Audio and FFmpeg for a single recorded take, also read
[references/fish-ffmpeg-adapter.md](references/fish-ffmpeg-adapter.md).

When installing or handing the system between different agents, read [references/agent-adapter.md](references/agent-adapter.md).

When the recording environment uses Recording host/Grokbot-style tmux-driven Neovim takes and
`rec-session.py` sidecars, also read
[references/recording-host-grokbot-recording-adapter.md](references/recording-host-grokbot-recording-adapter.md).

## Production stages

Follow these gates in order:

1. **Lesson spec** — define the observable outcome, learner state, source truth, claim, proof, and out-of-scope concepts.
2. **Rehearsal** — make the final technical state work off camera and record exact before, after, command, expected, and observed truth.
3. **Recording plan** — select claim code, proof commands, holds, and silence; remove ceremony and clutter.
4. **Recorded take** — capture screen actions and append events from capture time zero. Reject broken or incomplete takes.
5. **Teaching plan** — group events into beats that state the learner question, central idea, evidence, misconception, and teaching function.
6. **Discourse plan** — create a narrative arc and group beats into teacher turns. A turn carries one connected line of thought across actions and pauses.
7. **Narration** — draft `teaching/master-script.txt` as one coherent spoken lesson, approve it, then split it into screen-anchored turns without changing its normalized words.
8. **Pre-render critic** — reject unsupported, irrelevant, redundant, staccato, generic, temporally misplaced, or overloaded narration.
9. **TTS and timeline** — synthesize per teacher turn, measure real durations, recompile, and add or re-record visual holds where needed.
10. **Render and final critic** — mux, inspect the actual video, revise only affected turns, and approve the final deliverables.

Use `scripts/production_gate.py` to prevent a new agent from silently skipping stages. Use `scripts/compile_tutorial.py` to compile teacher turns into TTS, timing, screen-action, and render manifests. Use `scripts/narration_audit.py` as a warning system for staccato prose, isolated micro-turns, repeated formulae, and rendered voice/silence imbalance. Save its report before the pre-render critic and run it again against the final video.

The compiler and renderer reject individual automatic holds above 12 seconds, total generated
holds above 15 percent of source duration, opening or closing abandonment, and any silence above
20 seconds. These are non-waivable V6 limits. Treat failure as a request to refit, compress, or
re-record. Production limitations belong in critic artifacts and must not be spoken to learners.

For an existing Recording host/Grokbot take, run `scripts/recording_audit.py` against the raw
sidecars before importing them with `scripts/import_recording_host_recording.py`. Normalization
does not turn an unproven claim into proof; fix or re-record any failed verification.

## Narration generation rule

Plan locally; write globally.

Before drafting any line, create a segment-level discourse plan containing:

- the opening problem;
- the throughline that connects code to consequence;
- the proof sequence;
- the final payoff and next bridge;
- planned silence and what thought remains active across it.

Then write the full spoken script in one fresh narration-only pass. Keep production schemas out
of the prose-writing context where possible. Save only spoken words to
`teaching/master-script.txt`; split it into timed turns only after the voice sounds coherent.
Run the estimated compiler before TTS so the approved words are known to fit the recording.

Do not optimize for punchiness. Sentence fragments, slogans, repeated contrast formulas, and a string of sub-eight-word sentences are warning signs. Natural teaching uses varied sentence length, explicit causal links, references to the learner's last observation, and occasional brief emphasis inside otherwise complete thought.

## Recording rule

Use a clean, stable camera profile, but do not hard-code one machine's paths, panes, fonts, or provider IDs into this skill. Put them in `environment.json` and `voice.json`.

When the agent creates the code while recording:

- rehearse the complete change first;
- restore the intentional before state;
- type only the claim-bearing lines at a readable pace;
- log each event from the capture clock;
- compile or validate on camera;
- show a happy proof and a meaningful failure when the concept has one;
- hold decisive evidence long enough for natural narration and reading;
- stop when instructional motion ends.

## Output

A completed project normally contains:

- lesson, environment, voice, rehearsal, and recording-plan artifacts;
- source recording, event log, and capture session;
- teaching beats, discourse plan, narration turns, and critic review;
- TTS manifest and measured audio segments;
- compiled timeline and screen actions;
- final video and final critic report;
- `production-state.json` with every gate passed against current artifact hashes.

Do not claim completion when only the narration manifest exists. State exactly which stage is complete and which adapter or artifact is still missing.
