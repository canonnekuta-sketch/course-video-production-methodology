# House style: pure white canvas

This is the look used for Mobile Quality Engineering Masterclass lessons 4 to 9. The owner's playbook
(playbook/) and his decisions recorded in SERIES-PLAYBOOK.md win over older Course Development house rules.
Where an older skill in skills/ still describes Ink Stock (warm paper #E8E0D4, oxide red), Vivid Paper,
a doodle hand, a spoken "Welcome to", or a 160 px bottom strip, that older rule does not apply here.

## Canvas
- Background pure white #FFFFFF everywhere: frames, slide HTML, thumbnails. No warm paper, no #FAFAF7, no #E8E0D4.
- 1920x1080, 30 fps.
- Primary ink #161616.
- Bottom 200 px kept clear (y 880 to 1080) so player controls and captions never cover content. qc.py counts
  frames with any non-white pixel in that band; the target is 0.
- Corners white.

## Meaning colours (fixed for the series)
| Colour | Hex | Pale tint | Meaning |
|---|---|---|---|
| blue | #1D4ED8 | #EFF6FF | input, set by the tester, definition |
| green | #047857 | #ECFDF5 | success, verified |
| red | #B91C1C | #FEF2F2 | failed, warning |
| orange | #B45309 | #FFFBEB | runs, caution, TO RUN (a check not yet run) |
| purple | #6D28D9 | #F5F3FF | key claim, recap |

- Black plus at most two accent colours in any one board state. tools/storyboard/qc_frames.py checks this.
- The accents look alike in greyscale, so meaning is also carried by label, shape, position or underline.
- A box edge comes from its outline stroke, never from the tint alone.

## Type and drawing
- IBM Plex Sans for labels and text, IBM Plex Mono for code and commands. No handwriting font.
- Code and mono text at least 22 px. Lesson 09 raised board 05 from 21 px to 22 px in production.
- No hand, pen, pointer, marker tip or dot.
- Frames are still while they are read; selective motion is allowed only where it teaches. See Motion below.
- No gradients, no stock doodles, no clip art.

## Motion (reconciled with playbook 01 and 04)
- Still while read: a frame stays completely still while it is being read. No pan, zoom, drift, Ken Burns, crop
  animation or background motion, and title and body keep their position for the whole panel.
- Motion only where it teaches: board draw-ons, diagram tokens along drawn links, syntax-synced diagram updates,
  state transitions, row reveals, highlighted diffs, silent highlights and proof-line or pop-out callouts. A callout
  is itself stable while it is read.
- Camera moves only between ideas: slow, eased pans or zooms as transitions between ideas (for example a roadmap
  transition at a chapter boundary) and the final zoom-out recap, inside board segments only.
- Optional flow patterns that use this motion are described in visual-flow-patterns.md.

## Demos and split screen
- Real demos (emulator captures, terminal or IDE runs, live app proofs) run full screen on their own whenever the
  viewer needs full readability, real UI detail, or undivided focus on the live proof. Do not squeeze a demo into a
  slideshow panel or mix it into a multi-zone board.
- Split screen and multi-zone layouts are situational and opt-in, never a default. Use them only when side by side
  directly teaches causality or contrast, and only while everything stays readable.
- After a full-screen demo, return to the board to record the result and its interpretation.

## Highlights
- One silent highlight at a time: pale tint wash plus a rounded outline in the item's accent.
- Found by its visible text ("needle"); add @k to pick the k-th match when the text repeats.
- Placed from the rendered ink of the target, not the element box (lesson 09 render_html.py), with the border in
  the gap between the target and nearby ink. At least 2 px clear on every side of the target ink, neighbour
  lines and panel borders. Tight mono lines may use a 2 px border instead of 3 px.
- A highlight lands 0.12 s before its trigger phrase (timeline.py).

## Panels
- Each panel: title (the beat name), diagram (boxes, arrows, tables, code, output), and one claim.
- One idea per panel. Every part labelled.
- Demo panels show typeset real output with a pill such as "Real output, PC, 13 Dec 2026" when they are not
  screen captures. Say so in QC (G13) rather than calling them recordings.

## Never on screen, in captions or on a thumbnail
Channel handle, watermark, email, secret, token, personal path, signed-in session, notifications, episode
numbers, chapter lists, AI or production talk, footer brand, em dashes or en dashes.

## CSS
The shared CSS and HTML helpers are in templates/white-canvas/. They come from lesson 09 storyboard/src.
templates/white-canvas/visual_flow_helpers.py adds optional helpers for the flow patterns.

## Visual flow patterns
Optional, additive patterns for animation and layout flow: methodology/visual-flow-patterns.md.
