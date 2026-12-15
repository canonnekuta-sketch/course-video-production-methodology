---
name: Faceless course video
description: >-
  Use when producing a faceless YouTube or Udemy lesson: storyboard gate,
  script, Fish Audio voiceover, Manim or HyperFrames visuals, Whisper captions,
  FFmpeg assemble.
---

<!-- SUPERSEDED-NOTICE:START (managed by tools/apply_skill_notices.py) -->
> **Superseded rules notice (added in this repository, not part of the original skill).**
> Where this skill conflicts with the owner's playbook, methodology/playbook wins. The series resolutions are in
> methodology/SERIES-PLAYBOOK.md section 11 and methodology/house-style.md.
> - "Ink Stock on teach cards" (C3): replaced by pure white #FFFFFF boards, ink #161616, IBM Plex Sans and IBM Plex Mono, and the five meaning colours.
> - "Doodle-hand on whiteboard scenes" (C4): no hand, pen, pointer, marker tip or dot. The doodle-hand compositor is not used.
> - Doodle-hand, Manim and HyperFrames as the visual stack (C21): any renderer is fine if the board rules hold. Lessons 4 to 9 used HTML boards rendered with Chrome or Playwright.
> - "Burned-in captions plus a separate SRT" (C7): replaced by a sidecar word-aligned SRT and VTT track, with no burned-in captions on long-form.
> - "Transcribe the voiceover with Whisper" (C8): replaced by forced alignment of faster-whisper small.en word timings to the known script wording (word_align.py).
> - "Fish Audio S2 Pro" and drafts on the free tier (C18): replaced by Fish Sophia on s3-pro, speed 0.9, for every master turn.
> - 9:16 Shorts and title or outro cards: not part of this series' lessons (C15).
<!-- SUPERSEDED-NOTICE:END -->

# Faceless course video

Produce one lesson as a professional faceless video. No on-camera talent.

## Gate first

Run [Storyboard gate](sand-workflow:storyboard-gate) before any compositor. Approve title + diagram + claim panels. Do not render a playable from a `draft` or `waiting` board.

## Stack

- **Fish Audio S2 Pro** (`fish-audio-sdk`): voiceover. Needs `FISH_API_KEY`.
- **Doodle-hand** (Remotion): whiteboard teach scenes. See [Doodle-hand whiteboard](sand-workflow:doodle-hand-whiteboard).
- **Manim**: concept explainers (code, packets, topologies, math).
- **HyperFrames**: title cards, lower thirds, captions, chapter cards, 16:9 and 9:16 motion graphics.
- **faster-whisper**: captions/SRT from the voiceover.
- **FFmpeg**: assemble voice + visuals + captions.

Studio root: `/workspace/studio` (scripts, voice, manim, templates, captions, renders, assets, brand, storyboard).

## Pipeline

1. Cut the lesson into a board. Save under `studio/storyboard/boards/`. Show the sheet. Wait for approval.
2. Write a spoken script (short sentences, one idea per beat). Save under `studio/scripts/`.
3. Generate voiceover with Fish Audio S2 Pro. Save under `studio/voice/`. Do not invent an API key; ask for `FISH_API_KEY` via secret-request if missing.
4. Pick the visual track named on the approved board:
   - Doodle-hand for whiteboard diagrams.
   - Manim for diagrams, packet flows, code stepping, equations.
   - HyperFrames for titles, outros, list slides, captioned talking-points, shorts.
5. Transcribe the voiceover with Whisper. Export SRT to `studio/captions/`.
6. Compose in HyperFrames or FFmpeg: video + voice + captions. 1920x1080 for Udemy/YouTube, 1080x1920 for Shorts.
7. Render to `studio/renders/`. Quality `standard` or `high`. Check audio sync and caption timing before calling it done.

## House style

Read `studio/brand/style.json` and reuse existing HyperFrames/Manim templates. Ink Stock on teach cards. Doodle-hand on whiteboard scenes. No clutter. Burned-in captions plus a separate SRT.

## Do not

- Show a face or a webcam.
- Render before the board is approved.
- Ship a render without captions.
- Rebuild templates that already exist.
- Call Fish Audio without a real key.
