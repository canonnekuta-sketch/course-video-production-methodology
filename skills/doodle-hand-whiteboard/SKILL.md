---
name: Doodle-hand whiteboard
description: >-
  Use when producing a Remotion doodle-hand whiteboard scene: stroke reveal,
  photo hand, selective path motion, chapter world-state
  interpolate/extrapolate, fast write, post-render QC. Teach with diagrams plus
  labels. Run the storyboard gate first.
---

<!-- SUPERSEDED-NOTICE:START (managed by tools/apply_skill_notices.py) -->
> **Superseded rules notice (added in this repository, not part of the original skill).**
> Where this skill conflicts with the owner's playbook, methodology/playbook wins. The series resolutions are in
> methodology/SERIES-PLAYBOOK.md section 11 and methodology/house-style.md. This skill is kept for its post-render-v1 checklist of 18 questions, which is folded into the gate G01 to G48.
> - The photo hand, pen, stroke reveal with hand, and the hand checks (questions 7 to 9) (C4): no hand, pen, pointer, marker tip or dot. Lesson frames are still while they are read; silent highlights and selective motion only where it teaches are allowed (see methodology/house-style.md, Motion).
> - Ink Stock (paper #E8E0D4, ink #1A1714, oxide #9C2F16, Source Serif 4) and the paper, ink, oxide and footer check (question 4) (C3): replaced by pure white #FFFFFF boards, ink #161616, IBM Plex Sans and IBM Plex Mono, and the five meaning colours.
> - "Ink above y=920", a 160 px bottom strip (C9): replaced by a 200 px bottom-clear area (y 880 to 1080).
> - "Footer print only" (C14): no footer brand.
> - Voice opens with welcome, hook and what will be discussed (question 16) (C1): replaced by an opening from the problem, then the goal, then the first prediction. "welcome" is banned.
> - Remotion as the compositor (C21): lessons 4 to 9 used HTML boards rendered with Chrome or Playwright.
<!-- SUPERSEDED-NOTICE:END -->

# Doodle-hand whiteboard

Remotion stroke-reveal + photo hand. Project: `/workspace/studio/doodly-test/`. Output under `/workspace/studio/renders/`. White 1920×1080 30fps. Ink above y=920. Silent picture unless Fish VO is requested.

## Gate first

Do not open this compositor on a new or rewritten scene until [Storyboard gate](sand-workflow:storyboard-gate) is `approved`. A teach board is **title + diagram + claim**. Boxes, arrows, flows, then the words that name them. Do not ship a left-aligned word list. Do not collapse a document into two icons and a slogan.

At board time, decide whether any panel needs **path motion** (see Selective path motion). Write that decision into `diagram.notes` before approval.

Load the board's `world_state` path. Inherit brand, canvas, locked nodes/labels, numbers, voice, and delivery from that file.

## Interpolate vs extrapolate

For every panel:

- **Interpolate** — reuse world-state locks: paper/ink/oxide, type, footer, box corner style, spoke-to-edge rule, existing node ids and labels, approved numbers, hand tip/scale.
- **Extrapolate** — only what this panel's claim needs: new boxes/arrows, new labels not yet locked (then add them to world-state after approval), and selective path motion when `diagram.notes` asks for it.

Do not redesign the chapter look inside a single Remotion composition.

## Stack

- `src/HandDraw.tsx`: `HandDraw` ink only (`showHand={false}`). One `SceneHand`.
- `src/alphabet.ts`: upright marker caps. Tip `{x:475, y:102}`, scale 0.36, rotation 0.
- Path helpers: `@remotion/paths` (`getPointAtLength`, `getLength`) and Remotion `interpolate` for token travel after a link is drawn. Proof pattern: `OspfHelloProof.tsx`.

## Pacing

Fast write (2–4f/stroke). Short gaps glide. Section hold 24–36f empty (slide off, rest off-canvas, slide in). No parked hand. No long finished-canvas tail.

## Color

Ink `#1A1714` (or world-state `brand.ink`). Blue `#1a3058` and oxide `#9C2F16` only when they mark a role on the diagram (apply / result / support level), matching world-state.

## Selective path motion

Default animation is **draw-on only** (stroke reveal + hand). Add a second layer — a token riding a path — only when motion teaches something a static arrow cannot.

### When motion earns a beat (use it)

Ask: *Does the claim require seeing something move along a link or through a graph?* If yes, mark the panel and animate **one** clear travel after the supporting strokes are drawn.

Useful cases:

- **Hello / neighbor exchange** — HELLO (or DBD) token travels R1→R2 on the link; optional reply the other way.
- **Flood** — LSA or update token fans along edges after the topology is drawn.
- **Cost / SPF path** — highlight or walk the chosen lowest-cost path after costs are labeled.
- **State advance** — a marker steps along an already-drawn state chain only when the VO says “now we move to …” and a jump would confuse.
- **Packet / probe on a wire** — any teach beat whose claim is about *traversal*, *round-trip*, or *propagation delay*.

### When to stay draw-on only (skip path motion)

- Definition / taxonomy / side-by-side compare panels (two boxes and labels).
- Static claims that a finished diagram already proves.
- Text-heavy claims, tables, or checklists.
- Every panel “for polish” — house rule is selective motion, not motion on every card.
- Metaphor gags (paper-planes, emoji, paint fills).

### How to board it

In `diagram.notes`, write one line such as: `After link drawn: HELLO token R1→R2 (~30f); optional reply R2→R1; stop at box edges.` If no motion: omit or write `draw-on only`.

### How to implement it

1. Draw boxes, link, and labels first (hand + stroke reveal).
2. Keep the link path static.
3. Spawn a small **solid marker** token (dot or oxide-outlined rounded box with a short label like `HELLO` / `LSA`).
4. Move it with `getPointAtLength(linkPath, progress)` where `progress = interpolate(frame, [start, end], [0, 1])`.
5. Stop at the **box edge**, not inside the box (same spoke rule).
6. Optional second token for the reply direction after a short beat.
7. Hold the claim; slide the hand off during long holds.

Do not: emoji paper-planes, paint-splash fills, continuous looping traffic on every link, or path motion while the hand is still writing the link.

## Audio and chat delivery

No scratch.wav during encode. For **chat delivery**, remux to H.264 **yuv420p** + **AAC** (silent AAC is fine) with `+faststart` — video-only MP4s often fail to play for the user. Fish VO uses the locked course voice from world-state when narration is requested.

## Post-render QC (checklist id: post-render-v1)

Run after every playable (silent or VO-muxed), before telling the user it is done. Prefer a visual video review pass answering these **yes/no** questions. Any **no** → localized recut of the failing panels only; do not remake the whole chapter.

### Board and claim

1. Is every panel still title + diagram + one claim (not a word list or slogan slide)?
2. Can you read each claim without broken word gaps, clipped letters, or overlapping ink?
3. Do claims match the approved board (no silent claim rewrites)?

### World-state continuity

4. Do paper, ink, oxide, type, and footer match the chapter world-state?
5. Are locked node labels spelled and placed consistently with earlier lessons in the chapter?
6. Are approved numbers unchanged unless the board explicitly changed them?

### Hand and draw-on

7. Does the pen ride each stroke in one continuous motion (no hover while letters self-write)?
8. Is the hand off-canvas during long VO/section holds (no parked hand freeze)?
9. Between letters, does the hand still glide on-screen rather than popping?

### Diagram geometry

10. Do spokes and arrows stop on the box edge (not inside the box)?
11. Is ink kept above the floor (`ink_floor_y`, default 920)?

### Selective path motion

12. Is path motion present only on panels whose `diagram.notes` asked for travel?
13. Are tokens solid markers (dot or labeled rounded box), not emoji or paint fills?
14. Do tokens stop at the box edge after the link is fully drawn?

### Delivery

15. Is the chat file H.264 yuv420p + AAC with faststart (not video-only)?
16. If VO is present: does it open with welcome/hook/what will be discussed, and does each next beat have a spoken handoff?
17. If VO is present: is the locked course voice and speed from world-state used (no surprise persona swap)?

### Teaching tone

18. Does the cut teach the technical idea directly (no door/analogy metaphors unless the approved board required them)?

Record pass/fail per question in a short note next to the render (e.g. `renders/<slug>-qc.md`). Ship only when all applicable answers are yes.

## Do not

- Render from a `draft` or `waiting` board.
- Word-list slides.
- Slogan-only metaphors.
- Hover or park the hand.
- Pop the hand between letters.
- Path-animate every panel by default.
- Ignore world-state locks mid-chapter.
- Skip post-render QC before delivery.
