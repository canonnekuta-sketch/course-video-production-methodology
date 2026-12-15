# Narration-to-screen alignment report: How a QR code survives damage

- Video: `whiteboard-sample-qr.mp4`
- SHA-256: `20594050ff904fe406e417079b72850178b8f29e861ab435e9b16b28b081bfa9`
- Sentences: 33  Verdicts: {'pass': 33}
- **Gate G46: PASS** (upload only if PASS)
- Timing method: faster-whisper small.en word alignment, script ground truth, 95.2% matched
- Timing limits: MFA cross-check not run for sample; trigger reveals keyed to word starts

| # | Time | Sentence | Required on screen | Highlight target | Forbidden | Verdict | Notes |
|---|------|----------|--------------------|------------------|-----------|---------|-------|
| 1 | 00:00.00-00:06.34 | A QR code can lose a visible chunk and still give back the exact same message. | A QR code can lose a visible chunk and still give back the exact same message. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 2 | 00:07.20-00:11.70 | Our goal is to explain why, then test the limit ourselves. | Our goal is to explain why, then test the limit ourselves. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 3 | 00:12.84-00:17.52 | Success means predicting when damage is survivable, and when it is not. | Success means predicting when damage is survivable, and when it is not. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 4 | 00:18.50-00:22.78 | A common guess is that the code simply stores the message twice. | A common guess is that the code simply stores the message twice. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 5 | 00:23.62-00:24.98 | That guess is wrong. | That guess is wrong. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 6 | 00:25.64-00:28.20 | Before any test, make a prediction. | Before any test, make a prediction. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 7 | 00:29.10-00:31.00 | Cover fifteen percent of the centre. | Cover fifteen percent of the centre. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 8 | 00:31.68-00:32.86 | Does the message survive? | Does the message survive? | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 9 | 00:34.68-00:36.64 | Start with the building blocks. | Start with the building blocks. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 10 | 00:37.34-00:41.30 | Each small square is a module, one cell in the grid. | Each small square is a module, one cell in the grid. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 11 | 00:41.88-00:44.86 | The three large squares are finder patterns. | The three large squares are finder patterns. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 12 | 00:45.46-00:49.50 | They tell a scanner where the code is, and which way up it sits. | They tell a scanner where the code is, and which way up it sits. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 13 | 00:50.48-00:55.56 | Now generate one code at the strongest correction level, called H. | Now generate one code at the strongest correction level, called H. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 14 | 00:56.28-00:58.64 | The message is a short web address. | The message is a short web address. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 15 | 00:59.56-01:07.06 | Decoding the clean image returns that address exactly, so the test starts from a known good code. | Decoding the clean image returns that address exactly, so the test starts from a known good code. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 16 | 01:08.04-01:14.76 | The protection comes from extra mathematical check data, built with Reed Solomon error correction. | The protection comes from extra mathematical check data, built with Reed Solomon error correction. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 17 | 01:14.76-01:18.78 | Think of each row in a puzzle carrying a checksum. | Think of each row in a puzzle carrying a checksum. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 18 | 01:19.56-01:23.30 | Missing pieces can be rebuilt when enough equations survive. | Missing pieces can be rebuilt when enough equations survive. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 19 | 01:24.94-01:29.44 | Correction level H can rebuild roughly thirty percent of the codewords. | Correction level H can rebuild roughly thirty percent of the codewords. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 20 | 01:30.38-01:34.38 | A codeword is a small group of modules carrying data. | A codeword is a small group of modules carrying data. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 21 | 01:35.38-01:41.14 | Thirty percent of codewords is not the same as thirty percent of the printed area. | Thirty percent of codewords is not the same as thirty percent of the printed area. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 22 | 01:41.14-01:45.02 | Cover fifteen percent of the centre with white. | Cover fifteen percent of the centre with white. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 23 | 01:45.56-01:50.90 | The finder patterns stay intact, and the decoder still returns the full address. | The finder patterns stay intact, and the decoder still returns the full address. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 24 | 01:51.66-01:55.42 | The missing modules were rebuilt from the surviving check data. | The missing modules were rebuilt from the surviving check data. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 25 | 01:56.42-01:59.62 | Push the white patch to twenty percent of the area. | Push the white patch to twenty percent of the area. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 26 | 02:00.26-02:01.98 | This decoder now fails. | This decoder now fails. | narrated panel element or demo line | future results | pass | FAILED output visible and highlighted before fails spoken; fixed demo speed 1.3x, rechecked |
| 27 | 02:02.72-02:08.04 | The extra data has a budget, and this damage spends more than the budget allows. | The extra data has a budget, and this damage spends more than the budget allows. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 28 | 02:08.94-02:12.76 | Damage location matters as much as damage size. | Damage location matters as much as damage size. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 29 | 02:13.72-02:21.84 | Cover a finder pattern instead, and the scanner may never locate the grid, even when the data itself is mostly present. | Cover a finder pattern instead, and the scanner may never locate the grid, even when the data itself is mostly present. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 30 | 02:23.04-02:23.70 | Check the goal. | Check the goal. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 31 | 02:24.32-02:29.74 | Prediction: fifteen percent survived, twenty percent failed in this test. | Prediction: fifteen percent survived, twenty percent failed in this test. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 32 | 02:30.40-02:33.86 | The reason is check data, not a second copy. | The reason is check data, not a second copy. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |
| 33 | 02:34.64-02:39.44 | Try the same test at level L, and predict the result before decoding. | Try the same test at level L, and predict the result before decoding. | narrated panel element or demo line | future results | pass | frame sampled start/mid/end on final master |

## Defects found and fixes

List each fail, root cause, fix applied, and neighbour recheck result.

