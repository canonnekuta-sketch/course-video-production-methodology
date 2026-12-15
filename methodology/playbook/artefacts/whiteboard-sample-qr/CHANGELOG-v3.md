# Whiteboard QR sample v3 change log

Canon feedback 2026-12-12 23:42 CAT: narration and screen much better;
improve the drawings. Lines flickering across the screen or not in the
same line. Highlight square boxes sometimes do not cover the whole
section. Doodly style is the idea, drawings solid, colours fine, but
think when to use which colours so five colours are not on screen at
once. Demo in the middle, interwoven, looks great. Research how to make
drawings and whiteboarding solid, cartoon style, tied to what we say.

## Screenshot audit of v2 (every board state)

Frames sampled at 6, 17, 26, 33, 41, 49, 83, 94, 101, 128, 142, 150,
161s plus the v2 contact sheet.

- Flicker root cause found in code, not just look: `rough_line`
  recomputed its subdivision from the current partial length every
  frame, so jitter points moved as a line grew. Lines crawled and were
  not in the same place frame to frame. Highlight list also appended
  every frame, redrawing outlines thousands of times.
- Thin 7-unit strokes on a 6400-wide board, downscaled to panel size,
  aliased under H.264. Pillow ImageDraw does not anti-alias shapes.
- Highlight boxes were hand-guessed: module, finder, bars and goal
  boxes cut labels or left part of the narrated section outside.
- Colour count per state reached five accents on panel 1 (blue, red,
  green, purple, orange) and four on panel 5.
- Drawings were outline-only wireframes, not solid cartoon shapes.

## Research used

- Pillow ImageDraw has no shape anti-aliasing; supersample and
  downscale with LANCZOS, joint="curve" for polylines:
  https://pillow.readthedocs.io/en/latest/reference/ImageDraw.html
  and https://pillowpython.com/reference/imagedraw/
- SVG draw-on: dash length must match each path, resting state should
  be plain strokes, round caps leave a start dot if unmanaged:
  https://css-tricks.com/svg-line-animation-works/ and
  http://anthonylee.me/articles/svg-draw-in-pathlength
- Rough.js / Excalidraw: roughness and bowing controls, solid fill
  style, seed locks randomness so a shape regenerates identically:
  https://runany.dev/blog/roughjs/
- Doodly style: solid cartoon images drawn in scene order, colour used
  sparingly, one main colour and theme per scene, simple shapes:
  https://woofresh.com/doodly-review/ and
  https://finedose.com/tips-on-creating-whiteboard-animation/
  No Doodly purchase, no stock doodles, no fake hand: the look is
  reproduced with original code-drawn shapes only.

## Changes in v3

- Stable geometry: every line path is precomputed once from a fixed
  seed with one gentle fixed bow, and the reveal clips that fixed
  polyline by arc length. Points never move between frames. Round caps
  and joints. Highlight geometry is a static table, drawn once.
- Solid cartoon shapes: fill before outline. Puzzle cells, bars and
  budget bar have solid pale fills; highlight is a pale tint wash
  behind the whole section plus a rounded outline, so the section
  reads as one solid card.
- Consistent stroke widths (9 board units primary), rounded corners.
- Highlight boxes re-measured to cover the whole narrated section
  including labels, with padding, and checked against text widths.
- Colour discipline: black plus at most two accent colours per board
  state. Panel pairs: blue/red, red/blue, blue/orange, blue/red,
  green/red, red/blue, orange/red, green/red. Purple retired from this
  sample. Verified by pixel audit of sampled frames.
- Same narration audio, same real demo interwoven in the middle, same
  word-aligned wrapped42 captions, same reveal timings as v2.
  No hand, pen or pointer. Nothing uploaded.
