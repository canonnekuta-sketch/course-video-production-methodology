# 01 Style and look

## Status, stated honestly

Vivid Paper is the current house style for teaching videos. The
whiteboard hybrid is an approved pilot on the next approved production,
not yet house style. The QR whiteboard sample v4 in
`artefacts/whiteboard-sample-qr/` is the pilot visual reference. Produce
in Vivid Paper unless Canon has approved the pilot for this production
or has adopted the hybrid after judging the pilot. Never present the
pilot as the default look.

## Overall feel

- Present as a university lecturer teaching students, not a content
  creator performing for an algorithm.
- Keep it calm, clear and concrete. One idea at a time. Every claim
  shown, measured or sourced.
- Use two surfaces, interwoven: a theory surface (Vivid Paper slides,
  or the whiteboard canvas during the pilot) and a real editor with a
  real terminal for practical work.
- Show no face and no webcam.
- Put no channel handle, watermark, email, secret, token, personal
  path or signed-in session anywhere on screen, in captions or on the
  thumbnail.
- Keep internal production detail off screen: no episode numbering,
  no chapter lists, no production errors, no AI procedures. Chapters
  belong in the description only.
- Use no em dashes in screen text, script, captions or description.

## Vivid Paper deck (house style)

- Use a warm paper ground with dark ink text and vivid semantic
  colour. Colour meanings stay consistent across the whole video and,
  where reused, across the series:
  - Blue: stored, remembered, input.
  - Green: survives, restored, success.
  - Red: deleted, failed, warning.
  - Orange: work actually runs, caution.
  - Purple: recap, key claim.
- Explain the colour legend at first use, in subject terms. Colour is
  a second channel only: carry meaning also by label, shape, position,
  icon and underline, never colour alone. The panel must still read in
  greyscale.
- Lock slides completely still while they are read. No pan, zoom,
  drift, Ken Burns, crop animation or whole-frame motion of any kind.
  Title, footer and body text stay in exactly the same position for
  the whole panel.
- Allow motion only where it teaches: diagram tokens, graph node
  highlighting, row reveals, highlighted diff, proof-line callouts,
  clock and progress indicator. A callout must itself be stable while
  readable, on a still slide.
- Treat freeze detection as a diagnostic, never a gate and never a
  reason to move a slide. Report freeze results honestly.
- Keep panels sparse: one idea per panel, fewer words, large text
  readable while listening and legible at 1080p and at small player
  size. Put proof lines and count summaries on result panels. Keep
  full logs in the evidence package, not on screen.
- Make hierarchy obvious at a glance. The proof line is the most
  prominent element on a result panel.
- Meet contrast minimums: body text at least 4.5 to 1, large titles
  and proof lines at least 3 to 1.
- Build tables row by row as results land. Keep graph edges from
  crossing confusingly. Label every diagram part. Put values on bars.
- Audit every panel and every reveal state full size for text
  overflowing, sliding out of, touching or crossing its box border.
  Measure and wrap text to its container. Record a panel-by-panel
  overflow audit in QC notes before publishing.

## Whiteboard hybrid (approved pilot only)

Apply this section only to the approved pilot segment. Judge it
against the Vivid Paper version of the same segment.

### Board and palette

- Use a white board ground, #FFFFFF, or warm off-white #FAFAF7 to
  soften glare. Use black primary ink, #161616, for main writing.
- Use semantic accent colours for writing, drawing, icons, underlines
  and highlights, with the same meanings as Vivid Paper:
  blue #1D4ED8 stored or remembered, green #047857 survives, restored
  or success, red #B91C1C deleted, failed or warning, orange #B45309
  work actually runs or caution, purple #6D28D9 recap or key claim.
- Hold colour discipline: black plus at most two accent colours on
  screen in any one board state. Choose the pair for the meaning of
  that state. Five colours at once is a defect. Pixel-audit sampled
  frames for colour count.
- Pass WCAG AA contrast on white: at least 4.5 to 1 for text, 3 to 1
  for large labels and strokes. Measure every accent against the
  board ground and run a greyscale check that meaning survives
  without colour.

### Writing and drawing

- Show no hand, no pen, no pointer, no marker tip, ever. Writing and
  drawing appear in free flow, aligned to the narration. Nothing is
  attached to the writing.
- Draw visuals among the text, in narration order, on one canvas per
  chapter segment. Fade completed regions to grey to control clutter.
  End with a zoom-out recap that shows the whole argument as a map.
- Draw solid cartoon shapes in the Doodly spirit, original and
  code-drawn: fill before outline, pale solid tints so text stays
  legible, simple shapes tied directly to what the narration says.
  Use no stock doodle library, no character library, no decorative
  clip art.
- Keep lines stable. Precompute each path once from a fixed seed and
  reveal it along that fixed track by arc-length clipping. Never
  recompute jitter per frame. Lines must not flicker, crawl or drift
  off their own line. Use round caps and joints, one consistent
  stroke width, and supersampled rendering downscaled for
  anti-aliasing.
- Use clear sans-serif labels. Keep hand-drawn style only in strokes,
  arrows, underlines and boxes, never a handwriting font for body
  text.
- Label every diagram part. Carry bar values on the bar. Fade images
  in whole, never as a vertical slice. Reveal text as whole words,
  never partial-word slices.
- Keep code on the board to a label or short formula only. Show real
  code in the real editor.

### Sizing, placement and camera

- Sit board content smaller in the frame with generous whitespace
  margins, roughly three quarters of frame width for a panel. Never
  zoom edge to edge, never oversize.
- Keep one idea per panel and fewer words. Keep it readable while
  listening and legible at small player size.
- Hold the camera completely still while text is being read. Pan or
  zoom only as a transition between ideas and for the final zoom-out
  recap: slow ease, predictable left-to-right order, no drift. This
  is the one named exception to the still-slide rule, inside board
  segments only.
- Keep a caption-safe band clear at the bottom of every board state
  and demo frame. No label sits under caption text.
- Audit every board state, including mid-draw states that hold text,
  for overflow, overlap, crowding, contrast and legibility.

### Pilot production rules

- Drive drawing from the alignment manifest and word timestamps.
  Give every board element a manifest row: trigger word, draw
  duration, canvas coordinates, draw style, highlight target,
  forbidden not-yet-visible content. Complete elements by their
  trigger word.
- Interweave: board mental model, practical proof in the real editor
  and terminal, board interpretation with the result written into the
  map, next concept.
- Record authoring and render time per finished minute for both the
  board and Vivid Paper versions. Cost is a pilot evaluation
  criterion, named honestly.

## Highlights, both surfaces

- Highlight the exact code, line, number or area being narrated, at
  the moment it is narrated, keyed to the trigger word in the
  narration.
- Build the highlight as a tint wash behind the whole section plus a
  rounded outline in that item accent colour, measured to cover the
  whole narrated section including its labels, with padding. A box
  that cuts off part of its section is a defect.
- Start the highlight with the first content of its section. Never
  show an empty highlight box waiting on screen. Never leave a panel
  blank while narration speaks.
- Keep highlights legible and never covering the text they point to.
- Keep highlighting silent. Narration never mentions pointing,
  highlighting, outlines, box colours, screen layout or the
  video-making process. See 02 for banned phrases.

## Practical surface, look only

Full demo rules are in 04. For look: real editor and real terminal,
fixed in frame, large font, clean workspace, caption-safe framing,
labelled overlays, no notifications or personal detail. Never a
rendered imitation terminal or editor.

## Do

- Do reuse the semantic colour meanings and explain the legend once,
  at first use.
- Do audit size, placement, crowding and readability in every state.
- Do check frame-level QC for handles, secrets and personal detail.
- Do compare pilot and Vivid Paper on comprehension, readability,
  sync, camera discipline, demo honesty, production cost and Canon
  feel verdict after a learner-view watch of both.

## Do not

- Do not move a slide or board while it is being read.
- Do not use more than black plus two accent colours in one board
  state.
- Do not publish with an empty highlight box, a partial-word reveal,
  flickering lines, or captions covering demo output.
- Do not adopt the whiteboard as house style, start a production to
  run the pilot, or rebuild a series in it without Canon decision.
- Do not use strict black-and-white for the board. That early variant
  is superseded. Black plus semantic colour is the pilot palette.

## Acceptance criteria

- House-style videos are Vivid Paper, still, sparse, overflow-audited.
- Pilot segments meet every board rule above and match the QR sample
  v4 reference quality.
- Every state passes overflow, contrast, legibility, colour-count and
  caption-band audits, including mid-draw and reveal states.
- No frame contains a handle, secret, email, personal path, signed-in
  session, hand, pen, pointer or fake terminal.

## Evidence required

- Panel-by-panel or board-state-by-state overflow and contrast audit
  with measured ratios and a greyscale check for the pilot.
- Frame tiles proving title, footer and text do not move on still
  panels, and colour-count pixel audit for board states.
- Contact sheets reviewed full size, filed with the QC report.
- For the pilot: same-segment Vivid Paper render, cost per finished
  minute for both, and learner-watch notes for both versions.
