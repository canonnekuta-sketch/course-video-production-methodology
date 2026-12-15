# Slides: Risk-Based Testing: What Should You Automate First?

25 frames (1920x1080 PNG, pure white). Contact sheet: ../storyboard/contact-sheet.png. Frames: ../storyboard/frames/. Panel data: ../storyboard/boards/risk-based-testing-automate-first.json. Status: approved, render_allowed false.

| Id | Kind | Title | Content | Script paragraph |
|---|---|---|---|---|
| 01 | board | Which behaviour gets a test first? | three behaviour cards, link to lesson 3 | 1 |
| 02 | board | Goal | Say, Run, Choose | 2 |
| 03 | board | Five terms | risk, impact, likelihood, ordinal score, risk-based testing | 3 |
| 04 | board | Prediction 1 | rating table, rule, question | 4 |
| 05 | demo | Environment and code walk | demo.py lines 1 to 4, Python version | 5, 6, 7 |
| 06 | demo | The run | three lines, exit 0 (3 identical box runs) | 8 |
| 07 | board | Playback ranks first with 20 | bars, ordinal claim | 9 |
| 08 | board | Risk-based testing in five steps | repo board.dot map, model covers ranking only | 10 |
| 09 | board | Lowest layer that gives the right feedback | pyramid, sign-in example, source date | 11 |
| 10 | board | Feasibility and cadence | cost, flakiness, long tests; example triggers; media players | 12 |
| 11 | board | Prediction 2 | lab copy diff, two rows, question | 13 |
| 12 | demo | The lab copy run | five lines, saved data lost fourth (box) | 13 |
| 13 | board | Saved data lost ranks fourth | ranked list, same-score note, severity rule | 14 |
| 14 | board | QE Lab first check, prediction 3 | journeys, validLogin steps, copy A and B | 15 |
| 15 | demo | Build the two files | PC: BUILD SUCCESSFUL, two APKs | 16 |
| 16 | demo | Install both, run the one test | PC: Success x2, OK (1 test) | 16 |
| 17 | demo | Copy A | PC: validLogin fails, Got Invalid credentials | 17 |
| 18 | demo | Copy B | PC: OK (1 test); wrong password gives Home | 17 |
| 19 | board | What one passing test proves | three results, interpretation, exit status note | 18 |
| 20 | board | Two common beliefs | belief and correction pairs | 19 |
| 21 | board | Goal check | all three parts shown | 20 |
| 22 | board | Practice | two exercises, box-verified | 21 |
| 23a | board | Checklist, part 1 | steps 1 to 5 | 22 |
| 23b | board | Checklist, part 2 | steps 6 to 9 | 22 |
| 24 | board | Limits | four limits | 23 |

Kind demo: 05, 06, 12 and 15 to 18 are real PC captures from 13 Dec 2026 (emulator/pc-runs/). No placeholders remain. The recording reruns every command and compares (M13). Panel 18 and 19 also use the off-script adb input cross-check (E5x), which the recording should rerun.
