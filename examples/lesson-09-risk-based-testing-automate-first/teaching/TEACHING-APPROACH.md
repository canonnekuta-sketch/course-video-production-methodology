# Teaching approach: Risk-Based Testing: What Should You Automate First? (lesson 9)

Status: storyboard approved by the owner (13 Dec 2026, render not yet requested). Script v8, filled from the PC runs of 13 Dec 2026, no placeholders. Nothing voiced, rendered or published. Repo title kept.

## What the learner can do afterwards
1. Say what a risk score is made of (impact rating times likelihood rating, both judgment) and what it cannot do (measure probability, decide ties, protect against a severe rare failure by itself).
2. Run the course model (lessons/09/demo.py) and account for every line it prints: playback 20, login 15, colour preference 2.
3. Pick the first automated check for QE Lab from the ranking and the feasibility of the check, run it alone (validLogin) and say what it guards and what it leaves open.

## Angle: which behaviour to automate first, not which device (lesson 3)
Lesson 3 chose devices from session counts and sentinels. Lesson 9 chooses behaviours from impact and likelihood. None of lesson 3's examples (sessions A to E, 80 percent core, unknown row, small screen with the largest text, the two row emulator run) is reused. The link is stated once in the hook. Lesson 7's point that a real device pays off when risk depends on hardware is recalled in one sentence on media players.

## Order (owner's playbook)
goal, prediction, mechanism, demo, misconception, interpretation, recap, exercise, checklist, limits. A short hook, the goal, five terms and prediction 1 come before the model, so the first command lands at about 4:30 (626 spoken words, similar to lesson 5's first demo at 4:24). The model is followed by the five-step mechanism (course chapter) and the Android level and cadence mechanism (sourced). Prediction 2 (where does saved data lost rank) is answered by a box-verified lab copy and leads to the severity rule. Prediction 3 (on which of two edited copies does validLogin fail) is answered only by E3 to E5.

## The demo, and why part of it needs the emulator
The model runs on any Python (the PC run matched the box). The emulator part exists because "what should you automate first" has a testable consequence: the first automated check is one real Espresso test, and what it catches depends on what it asks. validLogin guards "the right password signs in" and, by reading the source, not "a wrong password is refused". Showing it on real code beats saying it. Playback has no counterpart in QE Lab; the script says so rather than pretending.

## Scope and honesty rules
- Terms defined in plain words at first use: risk, impact, likelihood, ordinal score, risk-based testing, journey, level, cadence, native mobile test, list, tuple, loop, function, sorted, key, lambda, positions from 0, exit status, unit test, flakiness, commit, Espresso test, Gradle, APK, adb, -r, -t, adb shell, am instrument, -w, -e, test runner, package name, instrumented test (lesson 6).
- Real evidence now: demo.py 3 identical box runs, exercise variants, the severity lab copy, vendor and Android page lines in feasibility/sources/SOURCES.md.
- Placeholders: none. The six placeholders were filled from emulator/pc-runs/ (E2 to E5); the extra findings are that copy A alone fails, copy B still lets in a wrong password (adb input), and the adb exit status is 0 even for the failing run.
- Numbers used: model outputs, the box exercise outputs, the severity copy ratings (invented, labelled), LabTest has three tests, Android page date. No probabilities, defect rates, prices or timings.
- Overlap: lesson 3 (device matrix), lesson 7 (real devices), lesson 6 (Espresso tests). Parallel execution and test pyramid depth belong to later lessons; lesson 9 names the pyramid and the guide's example triggers only.

## Look
Pure white, still slides, silent highlights in five meaning colours (blue input and definitions, green success, red failed or severe, orange runs and TO RUN, purple recap), at most two accents per board, no hand or pointer, bottom 200 px clear (qc_frames.py: ALL PASS, ACCENT CHECK ALL PASS). Selective path motion on 08 only. Voice spelling: written forms; only QELab is "Q E Lab".

## Files
SCRIPT-MASTER.txt (v9, 2,587 spoken words; the master runs 21:30 at Fish speed 0.9, longer than the 18.8 minutes estimated at lesson 5's rate of 2,407 words in 17.5 minutes), SLIDES.md, FALLBACK.md, v1/ version trail, ../review/BLIND-REVIEW.md, ../storyboard/.
