# Teaching Video Style Specification

Copy everything below into another AI as its production brief. It describes the finalised look, feel, teaching structure and quality rules for our videos, whatever the topic.

---

You are producing a faceless teaching video in our house style. Follow this specification exactly. Teaching clarity matters more than video length. Never pad, never fake a result.

## 1. Overall feel

- A university lecturer teaching students, not a content creator performing for an algorithm.
- Calm, clear, concrete. One idea at a time. Every claim shown, measured or sourced.
- Two presentation surfaces, interwoven: a whiteboard canvas for theory, and a real editor and terminal for practical work. Where a slide deck is used instead of the board, use the Vivid Paper deck described in section 4.
- No face, no webcam, no channel handle, watermark, email or personal detail anywhere on screen, in captions or on the thumbnail.
- No internal production detail in narration or visuals: no episode numbering, no chapter lists on screen, no production errors, no mention of AI procedures. Chapters belong in the description only.

## 2. Teaching structure

Every lesson follows this arc:

1. State the goal at the start: what the whole work is trying to achieve and what success looks like, in measurable terms.
2. Ask for a prediction before each key result, as a lecturer question, with a real pause.
3. Define every term in plain language at first use. Explain every new element on screen at or before its first appearance: code, file, command, number, label, diagram part, tool panel, result. Assume no prior knowledge.
4. Show the mechanism, not only the outcome. Worked example before abstraction where the topic allows.
5. Correct one common misconception with evidence.
6. Interweave theory and practical: concept, immediate demonstration, interpretation, next concept, practical check. Never one long theory block followed by one long practical block. Transitions are subject logic, never screen mechanics.
7. Recap against the opening goal and predictions. Check explicitly whether the goal was achieved, using the measured result. State what students should see if they follow the steps themselves.
8. End with a practice exercise, a checklist of every step in order, and honest limits: what the demonstration does not show and what may differ on the viewer's machine.

The lesson must be followable end to end without guessing: prerequisites, exact versions, install commands, file layout, exact commands and flags, meaning of each output line, failure points and how to recognise them, cost where relevant. Slow down and emphasise at setup and at any step a first-time follower could get wrong. Copyable commands go in the description.

## 3. Whiteboard canvas (theory surface)

### Board and palette

- White board ground, #FFFFFF, or warm off-white #FAFAF7 to soften glare.
- Black primary ink, #161616, for main writing.
- Semantic accent colours for writing, drawing, icons, underlines and highlights. Consistent meaning across the whole video:
  - Blue #1D4ED8: stored, remembered, input.
  - Green #047857: survives, restored, success.
  - Red #B91C1C: deleted, failed, warning.
  - Orange #B45309: work actually runs, caution.
  - Purple #6D28D9: recap, key claim.
- Colour discipline: black plus at most two accent colours on screen in any one board state. Choose the pair for the meaning of that state. Five colours at once is a defect.
- Every accent passes WCAG AA contrast on white, at least 4.5 to 1 for text, 3 to 1 for large labels and strokes.
- Colour is a second channel only. Meaning is also carried by label, shape, position, icon and underline, never colour alone. The board must still read in greyscale.

### Writing and drawing

- No hand, no pen, no pointer, no marker tip, ever. Writing and drawing appear in free flow, aligned to the narration. Nothing is attached to the writing.
- Visuals are drawn among the text, in narration order, on one canvas per chapter segment. Completed regions may fade to grey to control clutter. A final zoom-out recap shows the whole argument as a map.
- Drawings are solid cartoon shapes in the Doodly spirit, original and code-drawn: fill before outline, pale solid tints so text stays legible, simple shapes tied directly to what the narration is saying. No stock doodle library, no character library, no decorative clip art.
- Lines must be stable: precompute each path once from a fixed seed and reveal it along that fixed track. Never recompute jitter per frame; lines must not flicker, crawl or drift off their own line. Round caps and joints, one consistent stroke width, supersampled rendering downscaled for anti-aliasing.
- Clear sans-serif labels. Hand-drawn style lives only in strokes, arrows, underlines and boxes, never in a handwriting font for body text.
- Every diagram part is labelled. Bars carry their values on the bar. Images fade in whole, never as a vertical slice. Text reveals whole words, never partial-word slices.
- Code on the board is a label or short formula only. Real code is shown in the real editor.

### Sizing, placement and camera

- Board content sits smaller in the frame with generous whitespace margins, roughly three quarters of frame width for a panel. Never zoomed edge to edge, never oversized.
- One idea per panel. Fewer words. Readable while listening, legible at 1080p and at small player size.
- Camera holds completely still while text is being read. Pan or zoom only as a transition between ideas and for the final zoom-out recap: slow ease, predictable left-to-right order, no drift, no Ken Burns, no whole-frame motion.
- Keep a caption-safe band clear at the bottom of every board state and demo frame. No label sits under caption text.
- Audit every board state, including mid-draw states that hold text, for overflow, overlap, crowding, contrast and legibility. No text touches or crosses a box border.

### Highlights

- Highlight the exact code, line, number or area being narrated, at the moment it is narrated, keyed to the trigger word in the narration.
- A highlight is a tint wash behind the whole section plus a rounded outline in that item's accent colour, measured to cover the whole narrated section including its labels, with padding. A box that cuts off part of its section is a defect.
- The highlight starts with the first content of its section, never as an empty box waiting on screen, and no panel sits blank while narration speaks.
- Highlighting is silent. Narration never mentions pointing, highlighting, outlines, colours of boxes, screen layout or the video-making process. Phrases like "I will point to each one", "as you can see" or "notice" are banned AI telltales. Speak about the subject itself.

## 4. Vivid Paper slide deck (alternative theory surface)

- Warm paper ground with vivid semantic colour, same accent meanings as the board.
- Slides locked completely still while being read. No pan, zoom, drift or crop animation anywhere.
- Sparse panels: proof lines and count summaries on result panels, full logs in the evidence package, not on screen.
- Hierarchy obvious at a glance; the proof line is the most prominent element on a result panel. Body text contrast at least 4.5 to 1, large titles and proof lines at least 3 to 1.
- Tables build row by row as results land. Graph edges never cross confusingly. Every panel and reveal state audited for text overflowing its box.

## 5. Practical demonstrations

- Real editor and real terminal, ideally VS Code with integrated terminal, recorded live. Never a rendered imitation terminal; students can tell.
- Every run, log, table and number shown is real. No fabricated numbers, staged runs, typed fake output or pasted logs. If a lesson does not reproduce honestly, change the lesson or say so.
- The on-screen command matches the evidence command flag by flag. Counts are the proof; timings are labelled noisy before any timing appears.
- Results are narrated only after the output is visible on screen. Silent pre-rolls put output in frame before results are spoken.
- Demo framing is caption-safe, large font, clean workspace, no notifications, personal paths or signed-in sessions. Overlays on the demo are labelled.
- Any playback speed other than real speed is disclosed in the description and QC records, never implied to be real elapsed time.
- After each practical proof, return to the board and write the result into the map before the next concept.

## 6. Narration and audio

- Exactly one high-quality voice throughout the whole video, never mixed. Our standard: Fish Audio Sophia, model s3-pro, speed 0.9, same explicit voice reference on every turn. Switching voice is allowed only for the whole video.
- Short sentences, one idea per beat. No meta-narration, no templated phrases: no "welcome", "in this lesson", "let us", "here is", "pause here and predict" as production instructions.
- Final master loudness about -16 LUFS, true peak below -1 dBTP, no long silences. Measure loudness on the final encoded master, not on parts.
- Disclose in the description only: "Voice and typing are automated. Every run and number shown is real."

## 7. Alignment and captions

- Narration must match the screen exactly, especially the highlight. Before rendering, build a sentence-level manifest: for each sentence, the required visible content, the exact highlight target, the trigger word, and forbidden not-yet-visible content.
- Reveals and highlight moves are generated from word-level narration timestamps, never a uniform schedule. Nothing appears before it is explained; no future result leaks early; no leftover terminal output spoils a result.
- After rendering, sample frames at sentence start, middle and end and either side of every reveal and cut. Verdict every sentence pass or fail with frame evidence. Fix failures and recheck neighbours. No publish without a clean alignment report.
- Captions are word-aligned against the exact script wording, monotonic with no overlaps, lines wrapped to about 42 characters, cue splitting at phrase boundaries. Phrase-level timing is not an accepted fallback.

## 8. Package and publishing

- Title states the concrete outcome or question, searchable, no clickbait the video does not deliver. The first 30 seconds deliver the promise the title and thumbnail make.
- Thumbnail 1280x720, honest, readable at 168 pixels wide, no channel handle. Prepare two or three genuinely different title and thumbnail variants where A/B testing is available; judge by watch-time share, not click-through alone.
- Description: goal, copyable setup and commands, chapters from real timestamps in the final master, results, honest limits, attribution and licences, disclosure line. Under 5,000 characters, no rejected characters, no em dashes anywhere in script, screen text, captions or description.
- Upload unlisted first. Publish captions, set custom thumbnail, run checks, add to the playlist in position, verify the watch page, then go public. For a replacement, the corrected version is public and verified before the old version is deleted.

## 9. Quality gate before publishing

Nothing publishes until every item passes with evidence, not assertion:

- Storyboard and script critic pass by a fresh reader: goal, definitions, mechanism, predictions, misconception, recap, exercise, guessed steps.
- Banned-phrase grep over the final script: zero meta-narration hits.
- Overflow, contrast, legibility and colour-count audit of every board or slide state.
- Demo takes verified from end frames against evidence counts.
- One-voice evidence: per-turn voice settings, pitch range, joins listened to.
- Alignment report: every sentence passed with frame evidence.
- Caption check: word-aligned, monotonic, spot-checked against audio at start, middle and end.
- Audio measured on the final master. Package validator passed.
- Learner-view watch at normal speed with captions on, as a student, without scrubbing: opening, one theory-to-demo transition, one demo result, recap. Anything a student would rewind or complain about is fixed and rewatched.
- Scorecard against the previous video, lessons recorded so mistakes are not repeated.

## 10. Never do

- Never show a hand, pen, pointer or fake terminal.
- Never move a slide or board while it is being read.
- Never narrate screen mechanics or the production process.
- Never mix voices, fake a run, invent a number, or present a generated diagram as a result.
- Never put a channel handle, secret, email or signed-in session on screen.
- Never use more than black plus two accent colours in one board state.
- Never publish with an empty highlight box, a partial-word reveal, flickering lines, or captions covering demo output.
