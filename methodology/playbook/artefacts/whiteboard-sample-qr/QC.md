# Whiteboard sample QC: How a QR code survives damage

Held for Canon review. Not uploaded or published.

- Master: whiteboard-sample-qr.mp4, 1920x1080, 162.0s (2:42), 11.1 MB
- SHA-256: 20594050ff904fe406e417079b72850178b8f29e861ab435e9b16b28b081bfa9
- Audio final master: -16.03 LUFS, true peak -1.36 dBTP, LRA 3.90 LU, no silences over 2.5s
- Voice: one voice, Fish Sophia reference 0efe38923c0b445ab09382e851ae1e30, model s3-pro, speed 0.9, explicit on all 10 turns. Rough FFT median pitch per turn 204.6 to 258.4 Hz, no voice switch.
- Captions: word-aligned (faster-whisper small.en, 95.2% matched, wording identical, monotonic), re-wrapped to 42 characters, 37 cues. Caption QC flags 5 cues for reading speed only.
- Alignment: 33/33 sentences pass, frame sampled start/mid/end on final master, contact sheets in alignment-frames/. Reveals and highlights keyed to trigger words. MFA cross-check not run for this sample.
- Package validator: PASS (title 29 chars, description 922/5000, 7 chapters, thumbnail 1280x720).
- Thumbnail audit: PASS size, contact sheet thumbnail.audit.png.
- Banned meta-narration grep: clean. No channel handle. No em dashes in script or package.
- Demo honesty: real VS Code editor and integrated terminal recording. Commands run live in the capture: clean decoded, 15% centre patch decoded, 20% FAILED. The 15% segment plays at 1.15x and the 20% segment at 1.3x, disclosed in the package description. QR images shown are the real generated and damaged files.
- Defects found and fixed: equations text overflow risk (resized and moved), 20% FAILED output initially appeared after the board cut (demo retimed, rechecked frame at 121.7s shows FAILED highlighted before the result is spoken).
- Known limits: next command typing is briefly visible at the end of the clean demo segment (no result spoiled). Level H 30% figure is codewords, explained as different from printed area. Decoder result is specific to zxing-cpp in this test.

## v2 (Canon feedback 2026-12-12 23:09 CAT)

- Master: whiteboard-sample-qr-v2.mp4, 1920x1080, 162.0s, 9.5 MB
- SHA-256: 58f6966e29764de53591292e0615f99337acf7f790cf0117bf0f1a496482c5e5
- Pointer, pen and hand removed completely; free-flow writing and drawing.
- Board panels at about 78 percent of frame width with whitespace margins;
  highlight stroke thinned; demo QR overlay 260px.
- Same narration audio as v1: -16.03 LUFS, true peak -1.36 dBTP.
- Same word-aligned wrapped42 captions and reveal timings; alignment
  timings unchanged from v1 33/33 pass, contact-sheet-v2.png checked.
- Change log: CHANGELOG-v2.md. Held for Canon review, not uploaded.

## v3 (Canon feedback 2026-12-12 23:42 CAT)

- Master: whiteboard-sample-qr-v3.mp4, 1920x1080, 162.0s, 9.2 MB
- SHA-256: ff9574ca8715d4dabb88584b02cb29866993169efac66c5e056e0c92ef6bf156
- Stable precomputed paths clipped by arc length; v2 flicker root cause
  (per-frame jitter re-sampling) removed. Hold-frame diff at 16.0/16.5s
  mean abs 0.0001.
- Solid fill-before-outline cartoon shapes; highlight tint wash behind
  content plus rounded outline measured to cover whole section.
- Colour discipline black plus at most two accents per board state,
  pixel-audited on sampled frames. Purple retired from sample.
- Same audio copied from v2 (-16.03 LUFS, -1.36 dBTP), same demo
  interwoven, same captions and reveal timings. Contact sheet:
  contact-sheet-v3.png. Change log and research: CHANGELOG-v3.md.
- Held for Canon review, not uploaded.
