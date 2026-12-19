# Course video production methodology

The end-to-end method used to produce the faceless Mobile Quality Engineering Masterclass lessons, captured at
the level of lessons 4 to 9. It is written for another AI agent (or a human producer) that must make a new
lesson video with the same look, the same teaching standard and the same checks.

**Agents: read [AGENT_START.md](AGENT_START.md) first.**

## What is here
| Path | Contents |
|---|---|
| AGENT_START.md | Ordered procedure from topic to delivered video, with gates, inputs, outputs and scripts |
| methodology/ | House style (pure white canvas), narration rules, storyboard gate, QC gates G01 to G49, privacy, emulator and packaging rules |
| methodology/visual-flow-patterns.md | Optional, additive animation and layout flow patterns, with the rule that real demos run full screen and split screen is used only where needed |
| methodology/dataset-licence-gate.md | Dataset licence gate: triangulate card, paper and upstream, confirm at direct source, strictest reading, stop on unresolved conflict |
| methodology/SERIES-PLAYBOOK.md | Series production playbook: owner decisions, precedence, pipeline, conflict resolutions |
| methodology/prep-brief-common.md | The prep brief used to prepare lessons up to boards waiting for approval |
| methodology/playbook/ | The owner's video production playbook, documents 00 to 12, PLAYBOOK.md, artefacts (scripts, templates, mistakes register, gate, QR whiteboard sample notes) |
| skills/ | Course Development skills as they stand: faceless-course-video, storyboard-gate, instructor-narration, doodle-hand-whiteboard, technical-tutorial-production v6 |
| tools/ | Voice, build, storyboard, review and Drive delivery scripts, with usage notes in tools/README.md |
| templates/ | White canvas CSS and helpers, world-state and board schemas, script, QC, HANDOFF, checklist, emulator plan and blind review templates |
| examples/lesson-09-risk-based-testing-automate-first/ | One complete worked lesson: scripts, boards, world-state, slide HTML, QC and handoff, stills |
| SYNC.md, CHANGELOG.md | How to keep this repository current, and what changed |
| tools/sync_from_studio.sh | Recopies sources from the studio box into a staging folder and shows the diff |

## The look in one paragraph
Pure white #FFFFFF board, ink #161616, IBM Plex Sans and IBM Plex Mono, five meaning colours (blue input,
green success, red failed, orange runs, purple recap), at most two accents per board, frames still while read, with silent
highlights and selective motion only where it teaches, no hand or pointer, bottom 200 px clear. Real demos run
full screen on their own; split screen is used only where side by side teaches causality or contrast. Optional flow
patterns: methodology/visual-flow-patterns.md. Voice: Fish Audio Sophia, s3-pro, speed 0.9. Details in
methodology/house-style.md.

## Pipeline

~~~mermaid
flowchart TD
  A[Brief and mistakes register] --> B[Feasibility: real runs, repeats]
  B --> C[Approvals and emulator plan]
  C --> D[World-state and storyboard panels]
  D --> E{Owner approves board?}
  E -- no --> D
  E -- yes --> F[Script: global master]
  F --> G[Humanize, blind review, revise]
  G --> H[Real runs fill placeholders]
  H --> I[Fish voice, per paragraph]
  I --> J[Transcribe and align words]
  J --> K[Timeline from trigger phrases]
  K --> L[Render stills and highlights]
  L --> M[Loudness, mux, captions, archive old playable]
  M --> N[QC gate G01 to G49 with evidence]
  N -- fail --> L
  N --> O[Checklist resource and HANDOFF]
  O --> P{Owner says yes to upload?}
  P -- yes --> Q[Stage, privacy scan, OCR, Drive, sha check]
~~~

## Precedence
The owner's latest decision first, then honesty and safety, then the numbered playbook documents, then older
house skills only where the playbook is silent. The older skills in skills/ are kept, but each one carries a
notice at the top marking the rules that the playbook supersedes, such as Ink Stock, the doodle hand, the spoken
"welcome" opener and the 160 px strip. Where they conflict, methodology/playbook wins; for this series the white
canvas rules replace them.

## Finished lessons
Series Drive folder: https://drive.google.com/drive/folders/1Ocl2deRjfv6Q4LxPKFedrZdrFOGp28fv
Lesson 09: https://drive.google.com/drive/folders/1RqunVZ9ss83wHMbETYCdGZpj2ZdApN_R
Series repo: https://github.com/mtjikuzu/mobile-quality-engineering-masterclass
