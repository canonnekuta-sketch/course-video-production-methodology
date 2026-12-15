# Blind review, lesson 9 script

Method (same as lessons 5 to 7). A reader with only the script text, the playbook rules and a list of the real evidence (repo lesson 9 files, the box runs, the Android page lines, the QE Lab source) was asked, paragraph by paragraph, whether a term is used before it is defined, whether a claim lacks a source and whether a prediction is answered early; then whole-script questions on contradictions, banned phrases, order, cold jumps, invented results and native claims. The reader was a context-isolated decision-model call, not a human. It is noisy, so each flag was traced by hand and kept or dropped.
Limit: this is not a fresh human or full-context agent critic. One such pass is still recommended before the voice is generated, as for lessons 5 to 7.

## Round 1 (v2 humanized, 2,389 words with placeholders)
Unsupported-claim flag: paragraph 5 at 0.35 (traced: the PC Python version 3.13.14 is lesson 5's E0 value, rechecked at E1; kept). Undefined-term flag: paragraph 6, the code walk, at 0.42 (traced: function, sorted and the split into names were used without a plain definition; fixed in v3).
Whole script: contradiction 0.15, banned phrase or production talk 0.04, order 0.09, cold jump 0.11, invented result 0.10, native claim 0.01. Prediction answered early: highest paragraph score 0.11.

## Round 2 (v3)
Paragraph 5 unsupported 0.45 (same Python version point; kept). Paragraph 6 undefined 0.46 (dense line 3 explanation). Fix in v4: the code walk is split in two paragraphs at line 3 so each carries fewer terms.
Whole script: contradiction 0.20 (traced: the model read "Third prediction" and the second lab prediction as a numbering clash; fixed with "Second prediction" in v3), banned 0.03, order 0.08, cold jump 0.15, invented 0.11, native claim 0.02.

## Round 3 (v4) and Round 4 (v5)
Code walk paragraphs 6 and 7 stay at 0.41 to 0.50 on every pass. Hand trace of every term in them: list, tuple, loop, function, sorted, key, lambda, positions from 0, reverse and splitting into names are each defined in plain words in the paragraph where they first appear, and v5 adds "which would run on a phone or an emulator" for "native mobile test" and a reminder that line 3 loops over the tuples of the list. Kept. This is the same kind of flag lesson 7 kept for its loop paragraph; a learner-view check of the pace at recording is still advised.
Paragraph 5 unsupported 0.35 (same trace). All other paragraphs: undefined at or below 0.34, unsupported at or below 0.13, answer given away at or below 0.12.
Whole script (v5): contradiction 0.15, banned 0.04, order 0.09, cold jump 0.11, invented 0.07, native claim 0.01.

## Full-context hand review (author)
| Finding | Fix |
|---|---|
| "Two people typed the ratings" was wrong (one author) | "A person typed the ratings" |
| "dozens of behaviours" and "two weeks" were invented numbers for the imaginary team | "many behaviours", "little time" |
| Banned words in the script: "here is" (in "a risk score here is"), "camera" (production word) | "in this model a risk score is"; media players only |
| Android page names media players and camera apps | Script keeps media players only (the model's top row is playback) |
| "Third prediction" without a second | Lab-copy paragraph now says "Second prediction." |
| Claim that copy B accepts any password cannot be shown by validLogin | Script says the edit removes the comparison; FALLBACK E5 branch rule: shown from change.diff, no wrong-password run claimed; the interpretation names the missing negative test as the next check |
| Playback, the top row of the model, has no QE Lab counterpart | Said in paragraph 15 and in Limits; no claim that QE Lab was ranked from data |
| Possible echo of lesson 3 | No session counts, 80 percent core, unknown row or small screen with the largest text; lesson 3 is named once in the hook |
| ISTQB wording read on a mirror (official page needs JavaScript) | Paraphrased, not quoted; check on glossary.istqb.org before voice |
| Release candidate "nightly" and "pre-release" in the Android page differ slightly | Script says "nightly ... and on many more devices before a release", the page's own bullets |

## Automatic checks (review/check_script.py on teaching/SCRIPT-MASTER.txt v5)
words 2435 (with six placeholders), paragraphs 23, dashes 0, spaced hyphens 0, ", so" links 8. The "[1] [2]" in the placeholder list are the spoken r[1] and r[2] of the code walk, not placeholders. Banned phrases (welcome, in this lesson, let us, here is, as you can see, notice, and production words such as video, slide, board, recording, highlight, camera): none.
Humanize pass (unslop): rules 7, 9, 13, 23, 27, 29, 32 applied. Figurative phrases replaced ("pulls the product down" became "makes its product 5"; "shows a way to order work, it does not forecast anything" became "orders work. It forecasts nothing."), one name per thing kept (behaviour, rating, score, product, check), no em dashes.
Version trail: teaching/v1/ (v1 first draft, v2 humanized, v3 post blind pass 1, v4 post blind pass 2, v5 final pre-emulator) and review/SCRIPT-MASTER.humanized.txt (copy of v2).

## After the PC runs (v6 to v8, 13 Dec 2026)
Placeholders filled from emulator/pc-runs/ (v6: 2,771 words, about 20.2 minutes). The owner asked to keep about 18.5 minutes, so v7 and v8 trim about 190 words from paragraphs 1, 3, 5, 9, 10, 11, 12, 14, 19, 21, 22 and 23 and shorten the filled paragraphs 16 to 18 (v8: 2,584 words, about 18.8 minutes). No new terms were added; "exit status stays 0 for a failing instrument run" and "adb can also type into the emulator" are each stated in the paragraph that uses them.
Re-run of the paragraph reader on the changed paragraphs (v8): undefined-term flags 0.12 to 0.28, unsupported 0.04 to 0.23 (paragraph 4, the PC Python version, now confirmed by E0), prediction given away 0.05 to 0.19, contradiction 0.02 to 0.06. Paragraph 18 (the interpretation) 0.23 undefined, 0.17 giveaway; traced: every result sentence quotes a captured line.
Automatic checks (v8): words 2584, paragraphs 23, no placeholders, dashes 0, spaced hyphens 0, ", so" links 10, no banned phrases.
Honesty check: copy A and copy B behaved as the source predicted. The script says so only after the runs, quotes the printed lines, and states the adb exit status 0 for the failing run.

Production critic pass (13 Dec 2026, v9): one full-context re-read before voicing. Two real fixes: the ISTQB sentence now reads "In ISTQB terms, it is a test approach in which ..." (paraphrase kept; the owner verified the official entry), and UI is spelled out as user interface automation at first use in paragraph 20. Words 2,587. The voiced master runs 21:30, not 18.8 minutes: speed 0.9 speech is near 120 words per minute.
