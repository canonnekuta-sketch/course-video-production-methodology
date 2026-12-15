# 04 Whiteboard drawing and diagrams

## Status: read this first

- Vivid Paper slides are the current house style. See doc 05.
- The whiteboard hybrid is an approved pilot, not yet the house style.
  It was approved on 2026-12-12 for the next approved production, to be
  judged against a Vivid Paper version of the same segment.
- Do not present the whiteboard as the settled house style, and do not
  rebuild a series in it, until that judgement is made and recorded.
- Use this doc for pilot segments and for any whiteboard sample or
  insert. Every rule below still applies in full to a pilot.

## The board in one paragraph

Theory goes on a white board canvas. Visuals are drawn among the text,
in narration order, on one canvas per chapter segment. Practical work
goes in a real editor and terminal (doc 06). After each practical
proof, return to the board and write the result into the map before
the next concept. Completed regions may fade to grey to control
clutter. End with a zoom-out recap that shows the whole argument as a
map.

## Palette: exact values, fixed meanings

Use these values. Do not substitute near colours.

| Role | Hex | Meaning, fixed across the whole video |
| --- | --- | --- |
| Board ground | #FFFFFF | White board. Warm off-white #FAFAF7 is allowed to soften glare. |
| Primary ink | #161616 | Main writing and drawing. |
| Blue | #1D4ED8 | Stored, remembered, input. |
| Green | #047857 | Survives, restored, success. |
| Red | #B91C1C | Deleted, failed, warning. |
| Orange | #B45309 | Work actually runs, caution. |
| Purple | #6D28D9 | Recap, key claim. |

Rules:

- Keep one meaning per colour for the whole video, and across a series
  where the colour is reused. Explain the legend at first use.
- Black plus at most two accent colours on screen in any one board
  state. Choose the pair for the meaning of that state. Five colours
  at once is a defect, and so are three or four.
- Retire an accent from a segment rather than squeezing it in. In the
  QR sample, purple was retired so every state held black plus two.
- Every accent passes WCAG AA contrast on the board ground: at least
  4.5 to 1 for text, at least 3 to 1 for large labels and strokes.
  Measure it. Do not eyeball it.
- Colour is a second channel only. Carry meaning also by label, shape,
  position, icon and underline, never by colour alone. The board must
  still read in greyscale and for colour-blind viewers.
- Use clear sans-serif labels. Hand-drawn style lives only in strokes,
  arrows, underlines and boxes, never in a handwriting font for body
  text.
- Put no channel handle, watermark, email or personal detail anywhere
  on the board.

## No hand, no pen, no pointer

- Show no hand, no pen, no pointer, no marker tip and no dot, ever.
  Nothing is attached to the writing.
- Writing and drawing appear in free flow, aligned to the narration.
  Reveals are keyed to trigger words in the narration, not to a
  uniform schedule.
- Draw original, code-drawn shapes only. Use no stock doodle library,
  no character library and no decorative clip art. A shape earns its
  place by teaching what the narration is saying at that moment.
- Code on the board is a label or a short formula only. Show real code
  in the real editor.

## Stable lines: precompute once, reveal by arc length

Flickering, crawling lines were the main defect of sample v2. The root
cause was in code: the line function recomputed its subdivision from
the current partial length every frame, so jitter points moved as the
line grew.

Do this instead:

- Precompute each path once, from a fixed seed, with one gentle fixed
  bow. Store the finished polyline.
- Reveal by clipping that fixed polyline by arc length. Points never
  move between frames. A line grows along its own track and then sits
  still.
- Never recompute jitter, subdivision or randomness per frame. Never
  re-sample a path to draw a longer version of it.
- Use round caps and round joints, and one consistent stroke width for
  primary strokes. Rounded corners on boxes.
- Keep highlight geometry in a static table, drawn once. Do not append
  to a highlight list every frame and redraw outlines thousands of
  times.
- Supersample the board and downscale for anti-aliasing. Pillow
  ImageDraw does not anti-alias shapes, so render large and downscale
  with LANCZOS. Thin strokes on a large board alias badly under video
  compression; check stroke width at final panel size, not at board
  size.

## Solid cartoon shapes: fill before outline

- Draw solid cartoon shapes in the Doodly spirit, without Doodly, stock
  doodles or a fake hand. The look is reproduced with original
  code-drawn shapes.
- Fill before outline. Lay a pale solid tint first, then the outline,
  so the shape reads as one solid card and text on it stays legible.
- Outline-only wireframes are a defect. Cells, bars and budget bars
  carry solid pale fills.
- Keep shapes simple and tied directly to the narration. One idea per
  panel, fewer words, every diagram part labelled.
- Check that crossings and marks stay inside their subject. A cross
  must not overshoot the pair it cancels or cross the title area.
  Finder boxes and similar markers are measured to the squares they
  mark, and must not extend past the border of the thing marked.
- Remove background decoration that reads as dirt at video scale. A
  dotted grid was removed from the QR sample for exactly that reason.

## Sizing, whitespace and camera

- Board content sits smaller in the frame with generous whitespace
  margins: about 78 percent of frame width for a panel, centred, with
  margin on all sides. Never zoomed edge to edge, never oversized.
- Audit size, placement, crowding and readability in every board
  state. Correct content at the wrong scale is still a defect.
- Keep text readable while listening, legible at 1080p and at small
  player size. If a recap zoom-out is dense, simplify the map rather
  than shrinking the type.
- Hold the camera completely still while text is being read. Pan or
  zoom only as a transition between ideas and for the final zoom-out
  recap: slow ease, predictable left-to-right order, no drift, no Ken
  Burns, no whole-frame motion. This is the one named exception to
  the still-slide rule, and it applies only inside board segments.
- Keep a caption-safe band clear at the bottom of every board state.
  No label sits under caption text, and no box sits on the frame edge.

## Highlights: wash plus outline, measured coverage

- Highlight the exact code, line, number or area being narrated, at
  the moment it is narrated, keyed to the trigger word.
- A highlight is a pale tint wash behind the whole section plus a
  rounded outline in that item's accent colour.
- Measure the box to cover the whole narrated section, including its
  labels, with padding, and check it against measured text widths. A
  box that cuts off a label or leaves part of its section outside is
  a defect. Hand-guessed boxes caused exactly that in sample v2.
- Start the wash and outline with the first content of the section,
  never before it. An empty highlight box waiting on screen is a
  defect. In sample v3 a large empty box sat alone for about two
  seconds while narration had already started.
- Never leave a panel blank while narration is speaking. The panel
  title arrives before or with its first content line, never after.
- Keep the highlight stroke thin enough not to fight the content, and
  keep other elements clear of the highlight border.
- Highlighting is silent. Narration never mentions pointing,
  highlighting, outlines, box colours, screen layout or the
  video-making process. Speak about the subject itself.

## Reveals: whole words, whole images, labelled bars

- Reveal text as whole words, never partial-word slices. A half word
  reads as a glitch in a still and distracts in motion.
- Fade images in whole, never as a vertical slice. A mid-reveal sliver
  inside a large empty outline reads as broken, not as drawing. Draw
  the border quickly, then fade the whole image in.
- Put values on bars themselves, not only beside them. If two bar
  fills are the same length and only side labels differ, the
  comparison is unclear. Label what the value is a share of, for
  example of codewords or of printed area, when that distinction
  matters.
- Label every diagram part, and label any overlay placed on a demo
  frame.

## Renderer guidance

- Use own code. SVG stroke draw-on is the planned route, and rough.js
  is permitted. Drive every element from the alignment manifest and
  word timestamps.
- Give every board element a manifest row: trigger word, draw
  duration, canvas coordinates, draw style, highlight target, and
  forbidden not-yet-visible content. Elements complete by their
  trigger word. Nothing appears before it is explained, and no future
  result leaks early.
- For SVG draw-on, match the dash length to each path, keep the
  resting state as plain strokes, and manage round caps so they do
  not leave a start dot.
- For Pillow rendering, supersample and downscale with LANCZOS, use
  joint="curve" for polylines, and verify stroke width after
  downscaling to panel size.
- Lock randomness with a seed so a shape regenerates identically.
  Roughness and bowing are fixed at precompute time, never per frame.
- Record authoring and render time per finished minute for the pilot,
  so board cost can be compared honestly with Vivid Paper.

## Audits: every state, with evidence

Run all of these on the rendered master, not on intentions:

- Overflow and overlap audit of every board state, including mid-draw
  states that hold text. No text touches or crosses a box border.
- Contrast audit: measure black and every accent against the board
  ground in each state.
- Greyscale check: convert sampled states to greyscale and confirm
  meaning survives without colour.
- Colour-count pixel audit: sample frames and count accent colours
  present. Black plus at most two accents per state, verified by
  pixels, not by plan.
- Stability check: diff two hold frames a short interval apart. The
  QR sample v3 hold-frame diff was near zero after the path fix.
  Any visible crawl or flicker fails the state.
- Alignment verdicts: sample frames at sentence start, middle and
  end, and either side of every reveal and cut. Verdict every
  sentence pass or fail with frame evidence.
- Learner-view watch at normal speed with captions on, as a student,
  without scrubbing, before any style verdict. A blind pass, frames
  read as a learner with no script first, found the empty-box and
  slice-reveal defects that script-led QC had missed. Keep it.

## Do and do not

Do:

- Do precompute paths once and reveal by arc length.
- Do fill before outline, with pale tints under text.
- Do sit panels at about 78 percent of frame width with whitespace.
- Do start each highlight with its first content.
- Do reveal whole words and whole images.
- Do put values on bars and labels on every part.
- Do audit pixels for colour count and frames for stability.

Do not:

- Do not show a hand, pen, pointer, marker tip or dot.
- Do not recompute jitter per frame.
- Do not use more than black plus two accents in one state.
- Do not move the camera while text is being read.
- Do not publish an empty highlight box, a blank panel under speech,
  a partial-word reveal or a slice reveal.
- Do not use stock doodles, a character library or decorative clip
  art.
- Do not claim the whiteboard is the house style before the pilot is
  judged.

## Acceptance criteria

A whiteboard segment passes only when all of these hold:

1. Palette hex values match the table, meanings are consistent, and
   the legend is explained at first use.
2. Every sampled state shows black plus at most two accents, proven
   by a pixel audit.
3. No hand, pen, pointer or dot appears in any frame.
4. Lines are stable: hold-frame diff near zero, no flicker or crawl
   in the learner-view watch.
5. Shapes are solid, fill before outline, with legible text on tints.
6. Panels sit at about 78 percent of frame width with whitespace
   margins and a clear caption band.
7. Camera is still while reading; motion occurs only between ideas
   and in the recap zoom-out.
8. Every highlight covers its whole section including labels, starts
   with its first content, and lands on its trigger word.
9. Text reveals whole words, images fade in whole, bars carry values
   on the bar.
10. Overflow, contrast and greyscale audits pass for every state,
    including mid-draw states.
11. The pilot status is stated honestly wherever the style is
    described, and the same segment exists in Vivid Paper for
    comparison when the pilot requires it.

## Evidence to file

- Alignment manifest with one row per board element, and the
  alignment QC report with a verdict per sentence and frame evidence.
- Contact sheets of every board state at final size, plus the
  greyscale versions used for the meaning check.
- Colour-count pixel audit output per sampled state, and contrast
  measurements per accent.
- Hold-frame stability diff figures.
- Learner-view watch notes, including the blind pass findings.
- Authoring and render time per finished minute, for the pilot
  comparison against Vivid Paper.
