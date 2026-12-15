# How a QR code survives damage

1. A QR code can lose a visible chunk and still give back the exact same message. Our goal is to explain why, then test the limit ourselves. Success means predicting when damage is survivable, and when it is not.
2. A common guess is that the code simply stores the message twice. That guess is wrong. Before any test, make a prediction. Cover fifteen percent of the centre. Does the message survive?
3. Start with the building blocks. Each small square is a module, one cell in the grid. The three large squares are finder patterns. They tell a scanner where the code is, and which way up it sits.
4. Now generate one code at the strongest correction level, called H. The message is a short web address. Decoding the clean image returns that address exactly, so the test starts from a known good code.
5. The protection comes from extra mathematical check data, built with Reed Solomon error correction. Think of each row in a puzzle carrying a checksum. Missing pieces can be rebuilt when enough equations survive.
6. Correction level H can rebuild roughly thirty percent of the codewords. A codeword is a small group of modules carrying data. Thirty percent of codewords is not the same as thirty percent of the printed area.
7. Cover fifteen percent of the centre with white. The finder patterns stay intact, and the decoder still returns the full address. The missing modules were rebuilt from the surviving check data.
8. Push the white patch to twenty percent of the area. This decoder now fails. The extra data has a budget, and this damage spends more than the budget allows.
9. Damage location matters as much as damage size. Cover a finder pattern instead, and the scanner may never locate the grid, even when the data itself is mostly present.
10. Check the goal. Prediction: fifteen percent survived, twenty percent failed in this test. The reason is check data, not a second copy. Try the same test at level L, and predict the result before decoding.
