# Whiteboard QR sample v4: final blind visual pass

Method: frames sampled every 4 seconds across the whole v3 video and
read as a learner with no script first, then compared with narration
timings and captions. Nothing uploaded. Same audio, demo capture and
word-aligned wrapped42 captions as v3.

## Findings in v3, ranked

1. Empty highlight boxes before their content. Worst at 68-70s: a large
   empty blue box alone on screen for about two seconds while narration
   had already started the check-data sentence; the panel title only
   arrived at 70.1s. Same pattern, shorter, on goal, misconception,
   module, budget and location panels.
2. QR codes revealed as a vertical slice, on the board and in the demo
   overlay. Mid-reveal it reads as a broken sliver inside a large empty
   outline, not as drawing.
3. Demo filled the whole frame, so YouTube captions would cover the
   terminal prompt and output at the bottom. QR overlay was unlabelled.
4. Partial-word text slices (stored tw, err, Loca) read as glitches in
   stills and distract in motion.
5. Level H bars had no values on them; both fills are the same length
   and only the side labels differed, so the comparison was unclear.
   Budget bar had no label on the bar itself and the QR overlapped the
   highlight border. Budget title arrived after its first content line.
6. Common-guess red cross overshot the two QR codes and crossed the
   title area. Finder-pattern boxes were oversized and the bottom one
   extended below the QR border.
7. Dotted board grid read as dirt specks at video scale. Recap zoom-out
   is legible at full resolution but dense; TRY IT box sat on the frame
   edge. Mouse cursor, Sign In button and clipped line 16 remain in the
   real demo capture and were left honest rather than painted over.

## Fixes in v4

- Highlight wash and outline start with the first content of their
  section, never before it. Check-data title moved to 68.2s so the
  panel is never blank while narration is speaking.
- QR images fade in whole; border draws quickly. No slice reveals.
- Text reveals whole words in free flow, never partial words.
- Demo is caption-safe: editor and terminal occupy the top 960px with
  a clear caption band below. QR overlay labelled clean code, 15%
  patch or 20% patch.
- Bars carry 30% labels and of codewords / of printed area wording.
  Budget bar labelled budget and spent; title before content; QR clear
  of the highlight border.
- Cross inset to the QR pair; finder boxes measured to the finder
  squares; dot grid removed; TRY IT box lifted off the frame edge.
- Same narration audio copied from v2 (-16.03 LUFS, -1.36 dBTP, one
  Sophia voice), same reveal timings otherwise, alignment unchanged.

## General lessons recorded

Skill, pilot plan, register M34 and gate G48: no empty highlight or
blank panel while narration speaks; no slice reveals of images; whole
word text reveal; caption-safe demo framing with labelled overlays;
values on bars, not only beside them.
