# Feasibility, lesson 9 (13 Dec 2026)

Box only: Linux studio box, Python 3.13.5, no GPU, no JDK, no Android SDK, no emulator. The owner's PC (<owner-windows-pc>) and its emulator were not touched. <excluded-build-host> and <excluded-windows-pc> were not used. Nothing was installed, signed up for, paid for, published, committed or pushed.

- python-runs/demo.orig.py: lessons/09/demo.py copy. run1 to run3 (.out): three runs, all exit 0, identical output (md5 of the three outputs equal), matching the repo's reference_run.json.
- Exercise variants (each with .py and .out): ex1_login_likelihood5 (login 25, playback 20, colour preference 2), ex2_playback_likelihood3 (tie at 15, playback printed first), ex2b_tie_swapped_order (login first in the list: login printed first, so a tie follows list order), severity (lab copy with button flicker 2 x 4 = 8 and saved data lost 5 x 1 = 5; saved data lost prints fourth). lab-copies/severity/ holds demo.py and change.diff as the PC copy will.
- sources/SOURCES.md: Android testing strategies (page updated 2026-10-08), Android command-line test page (am instrument, class#method), ISTQB definition (mirror, to check), repo and chapter basis, QE Lab source lines.
- Not done on the box: any Gradle build or device run (E2 to E5 on the PC with tools already installed by lessons 4 to 7). The expected outcomes in ../teaching/FALLBACK.md come from reading the source, not from a run.
