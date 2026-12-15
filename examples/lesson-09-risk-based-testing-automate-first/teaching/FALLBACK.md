# FALLBACK and PC check plan, lesson 9 (13 Dec 2026)

**STATUS: E0 to E6 were run on the PC on 13 Dec 2026, 21:21 to 21:26 (Windhoek). Results and the restore read-back are in ../emulator/REPORT.md and ../emulator/pc-runs/. Both expectations below held: validLogin passed on the original app and on copy B, and failed on copy A. The plan text below is kept as written before the run.**

Nothing in this lesson has run on the PC yet. The owner's PC (<owner-windows-pc>) and its emulator were not touched while preparing this lesson (other jobs were using them). <excluded-build-host> and <excluded-windows-pc> were not used. No account was created and nothing was installed or paid for.

## Is the emulator needed? Yes, for part 3 of the goal only
Parts 1 and 2 (the model, the severity lab copy, the exercises) run on the box and on the PC's Python with no emulator. Part 3 asks what the first automated check for QE Lab protects. That question is only honestly answered by running the real Espresso test validLogin on the real app, once on the original code and once on each of two edited copies. A box-only substitute would be a Python story about a test, which the playbook forbids presenting as a native result. So part 3 uses the emulator, and the script holds six named placeholders until it has run. If the emulator is not available at recording, panels 15 to 19 stay as TO RUN and the script is cut after paragraph 15, with the goal reduced to parts 1 and 2 (paragraphs 16 to 18 and the third goal part removed).

Rules kept: M13 rerun every output at recording and compare; M20 no personal paths in captures (neutral folder C:\qe-l9, Windows user path redacted to %USERNAME% in anything saved); capture from inside the emulator only (adb screencap or screenrecord, headless), never the Windows desktop; only one job on the emulator at a time (queue behind lessons 4, 6 and 7 and coordinate with lesson 8); no timing run on <excluded-build-host>; leave the emulator qe_api34 running; keep the original QE Lab APK installed at the end (sha256 4b462dd07c2d986a8fc2c56e5ae21238f8168c1217b79a3b46fbe6957cf0b8d5); adb is not on PATH, so use a session-only alias (no permanent PATH or env changes, no admin steps).

## PC installs needed: none
Everything the checks use is already on the PC from lessons 4 to 7: JDK, Android SDK with adb, Gradle 8.9 (lesson 4 and 7 ran assembleDebug and assembleDebugAndroidTest), Python 3.13.14, git. No new emulator image (F13 and F14 are not needed). Session-only setup as in lesson 7: a junction C:\qe-l9\android-sdk pointing at the existing SDK (mklink /J, no admin), then $env:ANDROID_HOME and Set-Alias adb. If the Gradle cache lacks an androidTest dependency, Gradle downloads it into its cache (not an install; lessons 4 and 7 built the same versions).

## Box checks done (studio box, Linux, Python 3.13.5, no Android SDK, no JDK, no emulator)
| Id | Check | Actual result |
|---|---|---|
| P1 | lessons/09/demo.py x3 | identical three lines (playback 5 x 4 = 20, login 5 x 3 = 15, colour preference 1 x 2 = 2), exit 0; equals reference_run.json |
| P2 | exercise 1: login likelihood 5 | login 25, playback 20, colour preference 2, exit 0 |
| P3 | exercise 2: playback likelihood 3 | playback 15, login 15, colour preference 2 (tie, playback first), exit 0 |
| P4 | tie order: login first in the list, both likelihood 3 | login 15 printed before playback 15, so the list order breaks the tie |
| P5 | severity lab copy (button flicker 2 x 4, saved data lost 5 x 1) | playback 20, login 15, button flicker 8, saved data lost 5, colour preference 2, exit 0 |
| S1 | sources for every mechanism sentence | ../feasibility/sources/SOURCES.md |
| S2 | validLogin on defect copies, from source only | MainActivity.kt line 21 accepts when the user name equals student and the password equals demo. Copy A (demo to demo2): the correct password no longer matches. Copy B (password comparison removed): the test still types student and demo. Expectation only, not a result |

## PC and emulator checks still to run (in this order, one session, after the owner's OK and after the lesson 4, 6, 7 and 8 emulator jobs)
| Id | Check (exact) | Fills | Expected from source, not a result | Est. |
|---|---|---|---|---|
| E0 | Baseline, read only: adb devices; adb shell wm size; wm density; settings get system font_scale; user_rotation; accelerometer_rotation; cmd window fixed-to-user-rotation; settings get secure default_input_method; pm path org.example.qelab and sha256 of the pulled APK; adb pull that APK to C:\qe-l9\original\qelab-original.apk and check its sha256; pm list packages org.example.qelab.test; versions: py -3 --version, java -version, gradle --version, git --version | reset targets, a restore copy of the original APK | 1080x2400, 420, 1.0, rotation 0, fixed default, sha 4b462dd0...b8d5; Python 3.13.14 | 5 min |
| E1 | In C:\qe-l9: copy lessons\09\demo.py; py -3 demo.py x3 with $LASTEXITCODE; the severity copy (lab-copies\severity\demo.py plus change.diff via git diff --no-index); the exercise 1 and 2 copies | panels 05, 06, 12, 22 (PC capture), M13 compare with the box | same three lines, same five lines, exit 0 | 6 min |
| E2 | git clone the public repo into C:\qe-l9\repo, record the main commit. From native\android: gradle :app:assembleDebug :app:assembleDebugAndroidTest --console=plain; $LASTEXITCODE; Get-ChildItem -Recurse app\build\outputs\apk -Filter *.apk; Get-FileHash of both APKs; copy both APKs to C:\qe-l9\apk | [E2_BUILD_RESULT], panel 15 | BUILD SUCCESSFUL, exit 0, app-debug.apk and app-debug-androidTest.apk | 6 min |
| E3 | adb devices. adb install -r -t app-debug.apk; if INSTALL_FAILED_UPDATE_INCOMPATIBLE (original APK signed differently), keep that line, then adb uninstall org.example.qelab off camera and install again. adb install -r -t app-debug-androidTest.apk. Then adb shell am instrument -w -e class org.example.qelab.LabTest#validLogin org.example.qelab.test/androidx.test.runner.AndroidJUnitRunner. Save stdout. Cross-check (not in the script): the same command with -e class org.example.qelab.LabTest runs all 3 tests | [E3_PASS_RESULT], panel 16 | org.example.qelab.LabTest: then one dot, OK (1 test) | 6 min |
| E4 | Copy A. robocopy native\android C:\qe-l9\lab-copies\defect-a /E /XD build .gradle app\build. In defect-a\app\src\main\java\org\example\qelab\MainActivity.kt replace pw.text.toString()=="demo" with pw.text.toString()=="demo2" (PowerShell .Replace, then git diff --no-index against the repo copy, saved as change.diff). In defect-a: gradle :app:assembleDebug --console=plain. adb install -r -t app\build\outputs\apk\debug\app-debug.apk (the E3 test APK stays installed). Same am instrument command for validLogin. Save stdout | [E4_DEFECT_A_RESULT], panel 17 | FAILURES with an Espresso assertion that the status text does not match Home; the sign-in shows Invalid credentials | 8 min |
| E5 | Copy B. As E4 into C:\qe-l9\lab-copies\defect-b; remove the text " && pw.text.toString()=="demo"" from the sign-in line; change.diff; build; install -r -t; same am instrument command | [E5_DEFECT_B_RESULT], panel 18 | OK (1 test): validLogin types the correct password, so it cannot tell that the password is no longer checked | 8 min |
| E5x | Interpretation sentences from E3 to E5 (no run) | [E_INTERPRETATION], panel 19 | See "Expected readings" below | 0 |
| E5y | Goal check sentence from E2 to E5 (no run) | [E6_GOAL_CHECK], panel 21 | See below | 0 |
| E6 | Reset and read-back: adb uninstall org.example.qelab.test; adb uninstall org.example.qelab (debug build); adb install C:\qe-l9\original\qelab-original.apk and check sha256 4b462dd0...b8d5 with pm path and a pull; cmd window fixed-to-user-rotation default first, then settings put system user_rotation 0; restore size, density, font_scale and keyboard to E0; leave the emulator running at the launcher; close the window to drop the session alias | read-back table | every value equals E0 | 8 min |

## Expected readings (from source; write them only if the runs agree)
- [E_INTERPRETATION]: "On the original app and on copy B, validLogin passes. On copy A it fails, with Espresso's message that the status does not match Home. So the first automated check catches a sign-in that stops accepting the right password. It cannot catch a sign-in that accepts the wrong one, because the test only ever types the right password. A wrong password being let in has impact 5, and nothing checks it yet. The next check that the ranking asks for is a test that types a wrong password and expects Invalid credentials. One passing test proves only the behaviour it asks about."
- [E6_GOAL_CHECK]: "Third, the app and test APK built, and validLogin ran alone as one test: it passed on the original, failed on copy A and passed on copy B. That shows what the first automated check guards and what it leaves open. It does not show how risky QE Lab is."

## Branch rules
- E3: if validLogin fails on the clean build, report it as failed with the Espresso message, never as passed; check that the emulator was idle and unlocked, and rerun once. The lesson then changes: the clean failure is itself the finding.
- E4: if validLogin passes on copy A, stop: check change.diff applied and that the installed app is copy A (adb shell dumpsys package org.example.qelab, lastUpdateTime, and a fresh pull sha256 against the build output). If it still passes, rewrite paragraph 17 to say so, and the prediction answer changes.
- E5: if validLogin fails on copy B, check the edit removed only the password comparison; then report the failure and rewrite the interpretation. If copy B passes, the sentence "it still accepts any password" is shown from change.diff only. No wrong-password run is planned (the test would have to be added, which is the follow-up the script names), so the script says what the diff changed, not that a wrong password was observed signing in.
- E2: if the build fails, keep the log and investigate; no result is claimed.
- If run-as or adb shell am instrument -e class with # is refused by the runner, fall back to running the whole LabTest class and say which test the placeholder refers to; narrate only what ran.

## Other fallbacks
- If the emulator cannot run at recording, keep panels 15 to 18 as stored captures from earlier E runs and say so.
- Timestamps in device logs are UTC; convert to Windhoek (UTC+2) before quoting.
- Open before voice: check the ISTQB definition wording on glossary.istqb.org in a browser (the box fetch got an empty page, JavaScript needed).
