---
name: Storyboard gate
description: >-
  Use before rendering a faceless teach scene. Build
  title-plus-diagram-plus-claim panels, lock or inherit a chapter world-state,
  flag selective path motion, get approval. Do not render until approved.
---

<!-- SUPERSEDED-NOTICE:START (managed by tools/apply_skill_notices.py) -->
> **Superseded rules notice (added in this repository, not part of the original skill).**
> Where this skill conflicts with the owner's playbook, methodology/playbook wins. The series resolutions are in
> methodology/SERIES-PLAYBOOK.md section 11 and methodology/house-style.md. The board gate itself still applies: title + diagram + one claim per panel, world-state locks, and no render before approval.
> - The Ink Stock brand block in the world-state example and the "Default Ink Stock" look (paper #E8E0D4, ink #1A1714, oxide #9C2F16, Source Serif 4) (C3): replaced by ground #FFFFFF, ink #161616, IBM Plex Sans and IBM Plex Mono, and the five meaning colours (blue #1D4ED8, green #047857, red #B91C1C, orange #B45309, purple #6D28D9).
> - "Footer print only" (C14): no footer brand at all.
> - Runtime "doodle-hand" and the doodle-hand, HyperFrames or Manim compositors (C4, C21): no hand or pointer. Lessons 4 to 9 used HTML boards.
> - The storyboard fields gain highlight target, trigger word, forbidden content and transition reason (C12).
> - The post-render QC list from doodle-hand-whiteboard (C11): replaced by the full gate G01 to G48, which folds in the 18 post-render questions.
<!-- SUPERSEDED-NOTICE:END -->

# Storyboard gate

A teach scene starts as a board, not a render. Approve the board, then write.

## When

Any new or rewritten faceless scene: doodle-hand whiteboard, HyperFrames teach cards, Manim explainer, Shorts. Skip only when the user hands you an already-approved board and says render that.

## A panel

Each panel is three things, together:

1. **Title** — the beat name, not a slogan.
2. **Diagram** — boxes, arrows, flows, nodes. Something you could point at.
3. **Claim** — one sentence the diagram proves.

Reject a panel that is a word list, a slogan over two icons, or a title with no drawing.

## Chapter world-state (CANVAS-lite)

Before the first board in a course or chapter, create or load a **world-state** file so later lessons interpolate the same visual grammar instead of inventing a new look each cut.

Path: `studio/storyboard/world-state/<chapter-slug>.json`

### Schema

```json
{
  "chapter_slug": "theme5-remedial",
  "title": "Theme 5 — Cost accounting remedial",
  "runtime_default": "doodle-hand",
  "brand": {
    "paper": "#E8E0D4",
    "ink": "#1A1714",
    "oxide": "#9C2F16",
    "role_blue": "#1a3058",
    "type_serif": "Source Serif 4",
    "type_sans": "IBM Plex Sans",
    "type_mono": "IBM Plex Mono",
    "footer_print": "THE SYSTEMS CUT",
    "speak_brand_in_vo": false
  },
  "canvas": {
    "width": 1920,
    "height": 1080,
    "fps": 30,
    "ink_floor_y": 920,
    "box_corner": "sharp",
    "spoke_rule": "stop_at_box_edge"
  },
  "locked_nodes": [
    { "id": "chair-factory", "label": "Chair factory", "role": "scenario" }
  ],
  "locked_labels": ["contribution", "break-even", "variable cost"],
  "numbers_lock": "Use only values approved on the first lesson board; do not invent replacements mid-chapter.",
  "motion_policy": "selective_path_only",
  "voice": {
    "provider": "fish",
    "persona": "locked course woman narrator",
    "speed": 0.9,
    "reference_id": null
  },
  "delivery": {
    "chat_playable": "h264_yuv420p_aac_faststart",
    "silent_video_only_ok": false
  },
  "qc_checklist_id": "post-render-v1",
  "lessons": []
}
```

### Rules

- **First lesson in a chapter:** write the world-state, then the board. Put `world_state: studio/storyboard/world-state/<chapter-slug>.json` on the board JSON.
- **Later lessons:** load the same file. Reuse `locked_nodes`, colors, type, footer, voice, and numbers. Only add nodes/labels that the new claim needs; do not rename locked ones.
- **Interpolate vs extrapolate:** panels must *interpolate* locked world-state (same boxes, ink, labels that already exist). They may *extrapolate* only the new claim, new arrows, and selective path motion noted on that panel.
- If `studio/brand/style.json` exists, brand tokens must match it unless the user overrides the chapter.
- Never invent a second palette mid-chapter without rewriting world-state and re-approving.

## Path motion on the board

While cutting beats, ask for each panel: *Does this claim need to show travel along a link or through a graph?*

- **Yes** (hello exchange, LSA flood, SPF/cost path, packet RTT, state marker advance): put one concrete motion line in `diagram.notes` (what token, which path, direction, reply or not, edge stop). Doodle-hand will implement it after draw-on. See [Doodle-hand whiteboard](sand-workflow:doodle-hand-whiteboard) — Selective path motion.
- **No** (definitions, compares, static maps that already prove the claim): write `draw-on only` or leave motion out. Do not sprinkle travel on every panel.

Contact sheets stay static proofs; motion is described in notes, not animated on the sheet.

## House look

If `studio/brand/style.json` exists, use those tokens. Default Ink Stock: paper `#E8E0D4`, ink `#1A1714`, oxide `#9C2F16` only when it marks a role on the diagram. Type: Source Serif 4, IBM Plex Sans, IBM Plex Mono. No navy, cyan, Inter, gradients, or glass.

Footer print only. Never speak a brand name in VO.

## Pipeline

1. Read the source (doc, script, or brief).
2. Load or create chapter world-state (see above).
3. Cut it into beats. One claim per beat. No 15-second cap. Long enough to teach.
4. For each beat, draw the diagram first, then place labels and the claim. Prefer locked nodes/labels from world-state. Decide draw-on vs path motion; write that into `diagram.notes`. Write board JSON under `studio/storyboard/boards/<slug>.json` with `world_state` path.
5. Render the contact sheet with `studio/storyboard/render_board.py`.
6. Show the sheet. Status is `waiting`. **Stop. Do not Remotion/HyperFrames/Manim/FFmpeg a playable.**
7. On approval, set `status: approved` and only then open the compositor named on the board (`runtime`: `doodle-hand` | `hyperframes` | `manim`).
8. After the playable exists, run the **post-render QC** list in [Doodle-hand whiteboard](sand-workflow:doodle-hand-whiteboard) (or the HyperFrames/Manim equivalent using the same questions). Fail → localized recut; do not regenerate the whole chapter from scratch.
9. If the board is rejected, rewrite the board. Do not patch the old playable.

## Board JSON

```
slug, title, runtime, status (draft|waiting|approved|rejected),
world_state (path to chapter JSON),
panels[]: id, title, claim, diagram { boxes, arrows, labels, notes }, hold_frames
```

`diagram.notes` is what the drawing does in one line (e.g. `THEORY + SCENARIO → PAPER 2`), plus motion when needed (`After link drawn: HELLO token R1→R2; reply R2→R1; stop at edges`). If you cannot fill `diagram`, the panel is not ready.

## Do not

- Render a playable from a `draft` or `waiting` board.
- Collapse a lesson into a metaphor and call it a board.
- Ship left-aligned bullet slides.
- Copy another studio's board UI. This is a house print sheet.
- Start the doodle-hand compositor, HyperFrames, or Manim until `status` is `approved`.
- Require path motion on panels that a static diagram already teaches.
- Change chapter colors, locked node names, or VO persona mid-series without updating world-state and re-approving.
