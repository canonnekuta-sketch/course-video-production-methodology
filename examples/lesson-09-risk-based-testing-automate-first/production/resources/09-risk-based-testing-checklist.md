# Lesson resource: the risk-based testing checklist

Video 09, "Risk-Based Testing: What Should You Automate First?". This is the full checklist that the video summarises. Every command is PowerShell on a Windows computer. Every expected result was recorded on 13 Dec 2026 on a Windows PC with Python 3.13.14, Gradle 8.9, Temurin JDK 21.0.11 and an Android 14 (API 34) emulator named qe_api34, in a clean folder, C:\qe-l9, holding a copy of the course repository. Every rating below is invented for teaching. None is measured.

## Prerequisites

- Python 3 (the model needs nothing else)
- For the QE Lab check: a JDK, Gradle (or the project's wrapper), the Android SDK with platform tools (adb) and one running emulator
- The course repository, with the Android project in native\android
- Set variables for the current window only. If Gradle stops with "Several environment variables ... different paths to the SDK", point both at the same folder for this window only: $env:ANDROID_SDK_ROOT=$env:ANDROID_HOME

## Five terms

- **Risk**: a failure that might happen, such as sign-in rejecting a correct password.
- **Impact**: how bad the failure would be, rated 1 (minor) to 5 (severe).
- **Likelihood**: how probable the failure is, rated 1 (unlikely) to 5 (very likely), on a scale the team chooses.
- **Ordinal score**: a rating whose order means something and whose gaps do not. 4 is higher than 3, not a measured third more likely.
- **Risk-based testing**: planning tests so that the choice and priority of test activities follow risk types and risk levels. This is a paraphrase of the ISTQB Glossary entry, https://glossary.istqb.org/en_US/term/risk-based-testing.

## The nine steps

### 1. Check the Python version

~~~powershell
py -3 --version
~~~

Expected: Python 3.13.14 on the lesson PC. Any Python 3 runs the model.

### 2. Open a clean folder that holds the lesson files

demo.py is in the lesson 9 folder of the course repository. Work in a copy so that the repository stays unchanged.

### 3. Read the inputs and the rule in demo.py

~~~python
"""Bounded teaching model, not a native mobile test."""
risks=[("playback",5,4),("login",5,3),("colour preference",1,2)]
for name,impact,likelihood in sorted(risks,key=lambda r:r[1]*r[2],reverse=True):
    print(name,impact,"x",likelihood,"=",impact*likelihood)
~~~

Line 2 is a list of three tuples: name, impact, likelihood. Line 3 loops over the list sorted by the key r[1]*r[2], impact times likelihood, largest first. Line 4 prints each row.

### 4. Write down a prediction

Which behaviour ranks highest, and what is its score? Write it before you run anything.

### 5. Run the model and record the output and the exit status

~~~powershell
py -3 demo.py
$LASTEXITCODE
~~~

Expected (three PC runs and three studio box runs printed the same lines):

~~~text
playback 5 x 4 = 20
login 5 x 3 = 15
colour preference 1 x 2 = 2
0
~~~

### 6. Explain every line from the code

The ratings in line 2 were typed by a person. The model multiplied and sorted, nothing else. The score is ordinal: 20 against 15 says that playback ranks higher, not that it fails a third more often.

### 7. Compare the result with the goal and the prediction

A risk score here is impact times likelihood, both chosen by judgment. It orders work and measures nothing.

Lab copy with two more rows (lab-copies\severity\demo.py, one changed line): button flicker 2, 4 and saved data lost 5, 1.

~~~text
playback 5 x 4 = 20
login 5 x 3 = 15
button flicker 2 x 4 = 8
saved data lost 5 x 1 = 5
colour preference 1 x 2 = 2
~~~

Saved data lost ranks fourth with 5, below button flicker at 8. A rare, severe failure (5 x 1) and a frequent, trivial one (1 x 5) both score 5.

### 8. Choose a level and a cadence for each behaviour, and give every impact 5 behaviour a check

The model covers the fourth of five steps: identify journeys, rate likelihood, rate impact, rank, then choose a test level and a cadence. A level is where a test sits; a cadence is how often it runs.

- Android's testing strategies guide (page last updated 8 Oct 2026): many small tests, relatively few big tests, and the lowest layer of the pyramid that gives the right feedback. Its sign-in example: the email check is a unit test; a complete sign-in on a device against a staging server is a release candidate test. It calls these baselines, not strict rules.
- Reasons to move a test up or down a layer: infrastructure cost, flakiness (different results on the same code) and long test times.
- Add a rule that the model does not compute: any behaviour with impact 5 gets a check, whatever its product. The check need not be an automated UI test. A unit test or a manual test before each release can do.

For the QE Lab check, run one test with am instrument and ask what defect it would miss:

~~~powershell
gradle :app:assembleDebug :app:assembleDebugAndroidTest --console=plain
$LASTEXITCODE
adb devices
adb install -r -t app-debug.apk
adb install -r -t app-debug-androidTest.apk
adb shell am instrument -w -e class org.example.qelab.LabTest#validLogin org.example.qelab.test/androidx.test.runner.AndroidJUnitRunner
~~~

-r replaces an installed copy, -t allows a test app to install, -w waits for the results, and -e passes one setting to the runner. Expected on the lesson PC: BUILD SUCCESSFUL, exit status 0, two files (app-debug-androidTest.apk, 1,708,741 bytes; app-debug.apk, 836,148 bytes), Success twice, then:

~~~text
org.example.qelab.LabTest:.
OK (1 test)
~~~

Two hand-edited copies of MainActivity.kt, one changed line each, rebuilt with the same commands:

~~~diff
copy A:  pw.text.toString()=="demo"   becomes   pw.text.toString()=="demo2"
copy B:  the password comparison is removed; student alone signs in
~~~

Expected: validLogin fails on copy A (Expected "Home", Got "Invalid credentials", FAILURES!!!, Tests run: 1, Failures: 1) and passes on copy B (OK (1 test)). Typing the user name student and the password wrongpass with adb input gave Home on copy B and Invalid credentials on the original app. adb printed exit status 0 on every run, including the failing one, so read the printed result.

If the app install fails with a signature mismatch, the copy on the emulator was signed with another key. Keep a copy of the original APK before you uninstall it, and reinstall that copy when you finish.

### 9. State the limits

See the limits below.

## Practice

1. In a copy of demo.py, change the login likelihood from 3 to 5. Predict the order, then run it. Expected: login 5 x 5 = 25, playback 5 x 4 = 20, colour preference 1 x 2 = 2.
2. Set login back to 3, then change the playback likelihood from 4 to 3. Predict, then run. Expected: playback 5 x 3 = 15 and login 5 x 3 = 15 tie, and playback prints first because Python keeps tied items in list order. The model cannot break a tie by risk. A person must.

Then restore the original value, rerun, and expect the first output exactly.

## Limits

1. The ratings are invented ordinal judgments, not measured probabilities. The product only orders them.
2. The Python model is arithmetic. It runs no test.
3. The QE Lab runs used one emulator, qe_api34, one test and two copies with one edited line each. They show what that test catches, not how risky QE Lab is.
4. Playback, the top row of the model, has no counterpart in QE Lab and was not tested.
5. The Android guide is a baseline in its own words, read on 13 Dec 2026.

## Sources (read 13 Dec 2026)

- ISTQB Glossary, risk-based testing: https://glossary.istqb.org/en_US/term/risk-based-testing
- Android Developers, Testing strategies (page last updated 8 Oct 2026); Android command-line testing and AndroidJUnitRunner (developer.android.com)
- Course repository: lessons/09 (demo.py, lab-copies) and native\android (LabTest.kt, MainActivity.kt)
