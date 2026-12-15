# FALLBACK and emulator check plan, lesson NN

Decide first: does a real emulator run teach something the lesson claims? If not, a box-only demo is fine; say why.

## Rules for the owner's PC and emulator
- Emulator headless; control it with adb only; capture from inside the emulator only (adb screencap or screenrecord), never the desktop.
- No admin steps. No permanent PATH or environment changes. Session-only setup is allowed.
- Only one emulator job at a time. Leave the emulator running afterwards.
- Work in a neutral folder such as C:\qe-lNN. Redact the Windows user path to %USERNAME% in anything saved. Never show secrets.
- At the end: reinstall the original APK if it was removed and check its sha256, reset size, density and font, then rotation (fixed-to-user-rotation default before user_rotation 0), and read the state back.

## Checks
| Id | Check (exact commands) | Fills | Expected from source, not a result |
|---|---|---|---|
| E0 | Baseline, read only: adb devices; wm size; wm density; font_scale; rotation; installed APK sha256 | restore target | |
| E1 | <run> | [E1_RESULT] | |
| ... | | | |
| E-last | Restore and read-back | | |

## Branch rules
- If a run fails, report it as failed with the message, never as passed.

Script placeholders look like [E1_RESULT] and are filled only from the saved run output.
