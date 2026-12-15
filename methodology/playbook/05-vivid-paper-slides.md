# 05 Vivid Paper slides

## Status: read this first

- Vivid Paper is the current house style for theory slides. It
  replaced a drab palette and an earlier dark direction, and it is
  the style across the published LedgerLite lessons.
- The whiteboard hybrid is an approved pilot, not yet the house style
  (doc 04). Until the pilot is judged and a decision recorded, build
  theory slides in Vivid Paper unless a pilot segment is explicitly
  commissioned.
- Where a whiteboard pilot segment is made, render the same segment
  in Vivid Paper too, so the comparison is between identical teaching
  content.

## The look in one paragraph

Warm paper ground with vivid semantic colour. Sparse panels, one idea
per panel, hierarchy obvious at a glance. Slides stay completely
still while being read. The proof line is the most prominent element
on a result panel. Full logs live in the evidence package, not on
screen.

## Ground and colour

- Use the warm paper ground from the established Vivid Paper template.
  Record the exact ground value used in the QC report for the video,
  and reuse it unchanged across the video and the series. Do not
  invent a new paper tint per video.
- Use vivid semantic colour with the same meanings as the whiteboard
  palette, so a viewer moving between surfaces keeps one legend:
  - Blue #1D4ED8: stored, remembered, input.
  - Green #047857: survives, restored, success.
  - Red #B91C1C: deleted, failed, warning.
  - Orange #B45309: work actually runs, caution.
  - Purple #6D28D9: recap, key claim.
  - Primary ink #161616 for main text.
- Keep one meaning per colour for the whole video. Explain the legend
  at first use.
- Colour is a second channel only. Carry meaning also by label, shape,
  position and underline, never by colour alone. The slide must still
  read in greyscale.
- Put no channel handle, watermark, email or personal detail anywhere
  on a slide, in a footer or on the thumbnail.

## Still slides: no motion while reading

- Lock slides completely still while they are being read. No pan, no
  zoom, no drift, no crop animation, no whole-slide movement of any
  kind. A slideshow that moves all over the screen while a student
  reads is a defect, however subtle the movement looks in the editor.
- Reveal content inside a still slide instead: rows, lines and panels
  appear in narration order on a fixed frame.
- Freeze detection is a diagnostic only. It can flag movement; it
  cannot prove a slide was still and readable. Verify stillness by
  sampling frames across each slide's hold and by the learner-view
  watch.
- The whiteboard camera exception in doc 04 does not apply here. It
  applies only inside board segments.

## Sparse panels and hierarchy

- One idea per panel. Fewer words. A slide supports the narration; it
  does not duplicate the script.
- Make hierarchy obvious at a glance: title, then the one line the
  student must take away, then supporting detail in descending
  prominence.
- On a result panel, the proof line is the most prominent element:
  the count, the verdict or the measured outcome, larger and clearer
  than everything around it.
- Keep result panels sparse: proof lines and count summaries on
  screen, full logs in the evidence package. Do not paste a full log
  onto a slide and shrink it until it fits.
- Define every term in plain language at first use, on the slide or
  in the narration at or before its first appearance. Explain every
  new element when it appears: number, label, diagram part, table
  column.
- Label every diagram part. Graph edges must never cross confusingly;
  redraw the layout rather than accepting a tangle.
- Keep internal production detail off slides: no episode numbering,
  no chapter lists, no production errors, no mention of AI
  procedures. Chapters belong in the description only.

## Contrast

- Body text contrast at least 4.5 to 1 against the paper ground.
- Large titles and proof lines at least 3 to 1.
- Measure every text colour against the actual ground value used,
  including accent colours used for text and tint washes behind text.
  A vivid colour that fails on warm paper is changed or used only
  for large strokes, never for body text.
- Highlights must stay legible and never cover the text they point
  to. Check highlighted states as their own states, not only the
  resting slide.

## Overflow audit: every panel, every reveal state

Text overflowing its box is a known, repeated defect. The audit is
panel by panel and state by state, with evidence.

- Audit every panel and every reveal state, including mid-build
  states that hold text. A slide that is clean in its final state can
  still overflow halfway through a build.
- Check that no text touches or crosses a box border, no label sits
  outside its panel, nothing is clipped by the frame edge, and no two
  elements overlap or crowd each other.
- Measure text against its box at final rendered size. Do not trust
  the layout tool's preview at a different scale.
- Fix overflow by shortening words, enlarging the box or splitting
  the panel. Never fix it by shrinking type below legibility at 1080p
  and small player size.
- Record the audit per panel in the QC report. A blank audit field is
  a failed item and blocks publishing.

## Tables build row by row

- Build tables row by row as results land, in narration order. Each
  row appears when the narration reaches it, keyed to its trigger
  word, never all at once before the results are spoken.
- No future result leaks early. A row, total or verdict must not be
  visible before the narration explains it, and leftover content from
  a previous state must not spoil the next result.
- Label every column at first appearance and keep units in the header
  or the cell, consistently.
- Keep the proof row or total visually dominant once it lands, and
  audit the table at each row count for overflow and crowding.
- Counts are the proof. Where timings appear in a table, label them
  noisy before the first timing is shown (doc 06).

## Highlights on slides

- Colour-highlight the exact code, line, number or area being
  narrated, at the moment it is narrated, keyed to the trigger word.
- Use shape plus colour, not colour alone, with the consistent legend
  explained at first use.
- Measure the highlight to cover the whole narrated section including
  its labels, with padding. A box that cuts off part of its section
  is a defect.
- Start the highlight with the first content of its section, never as
  an empty box waiting on screen, and never leave a panel blank while
  narration is speaking.
- Highlighting is silent. Narration never mentions pointing,
  highlighting, outlines, box colours or screen layout. Speak about
  the subject itself.

## Caption band

- Keep a caption-safe band clear at the bottom of every slide state.
  No label, proof line, table row or footer sits where caption text
  will cover it.
- Check the band with captions actually on, at the size viewers will
  see, during the learner-view watch. A slide that only works with
  captions off fails.
- Wrap caption lines to about 42 characters and split cues at phrase
  boundaries, so the band the slide must respect is predictable.

## Alignment with narration

- Build the sentence-level manifest before rendering: for each
  sentence, the required visible content, the exact highlight target,
  the trigger word, and forbidden not-yet-visible content.
- Generate reveals and highlight moves from word-level narration
  timestamps, never a uniform schedule.
- After rendering, sample frames at sentence start, middle and end,
  and either side of every reveal and cut. Verdict every sentence
  pass or fail with frame evidence. Fix failures and recheck
  neighbours. No publish without a clean alignment report.

## Do and do not

Do:

- Do keep every slide locked still while it is read.
- Do keep panels sparse, one idea each, proof line dominant.
- Do measure contrast for every text colour on the paper ground.
- Do audit overflow on every panel and every reveal state.
- Do build tables row by row as results land.
- Do keep the caption band clear and check it with captions on.
- Do state honestly that Vivid Paper is the current house style.

Do not:

- Do not pan, zoom, drift or crop-animate a slide.
- Do not paste full logs onto a slide.
- Do not shrink type to make overflow fit.
- Do not reveal a whole table, total or verdict before its narration.
- Do not put a channel handle or internal numbering on a slide.
- Do not present the whiteboard pilot as the house style.

## Acceptance criteria

A Vivid Paper deck passes only when all of these hold:

1. Warm paper ground matches the established template value, recorded
   in QC, and accent meanings match the shared legend.
2. Every slide is still for its whole hold, verified by frame
   sampling across the hold and by the learner-view watch.
3. Panels are sparse, one idea each, hierarchy obvious, proof line
   most prominent on result panels.
4. Body text contrast is at least 4.5 to 1 and large titles and proof
   lines at least 3 to 1, measured against the ground used.
5. The overflow audit covers every panel and every reveal state, with
   no text touching or crossing a box border.
6. Tables build row by row in narration order, with no early leakage
   of rows, totals or verdicts.
7. Highlights cover their whole section, start with its first
   content, land on the trigger word and stay silent in narration.
8. The caption band is clear in every state, checked with captions
   on.
9. The alignment report passes every sentence with frame evidence.
10. No channel handle, watermark or internal production detail
    appears on any slide.

## Evidence to file

- The ground value and accent values used, with contrast measurements
  per text colour.
- Panel-by-panel overflow audit, one entry per panel and reveal
  state, with contact sheets at final size.
- Stillness evidence: sampled frames across slide holds.
- Alignment manifest and alignment QC report with a verdict per
  sentence.
- Learner-view watch notes with captions on, covering the opening,
  one slide-to-demo transition, one demo result and the recap.
- For a pilot comparison, the Vivid Paper render of the same segment
  and authoring time per finished minute for both versions.
