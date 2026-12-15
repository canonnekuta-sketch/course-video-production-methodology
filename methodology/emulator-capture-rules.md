# Emulator and PC capture rules

Used when a lesson needs a real Android emulator run (lessons 4 to 9 planned these in teaching/FALLBACK.md).

- Record emulator content only. The emulator runs headless; control it with adb only; capture from inside the
  emulator (adb screencap or screenrecord), never the Windows desktop.
- No admin steps. No permanent PATH or environment changes. Session-only setup is allowed.
- Only one emulator job runs at a time.
- Keep the original app APK and check its sha256 before and after.
- Afterwards restore: reinstall the original APK if it was removed and check its sha256, reset size, density and
  font, then rotation (fixed-to-user-rotation default before user_rotation 0). Read the state back and compare
  with the E0 baseline. Leave the emulator running.
- Save every command and its output (emulator/pc-runs/E0..., E1...) and write emulator/REPORT.md.
- Rerun outputs at recording and compare (mistakes register M13). Report a failed run as failed.
- Never claim native execution for a Python model.
- Plan template: templates/FALLBACK-emulator-plan-template.md. Lesson 09 example: examples/lesson-09-risk-based-testing-automate-first/teaching/FALLBACK.md.

Lesson 09 demo panels are typeset copies of real PC output, labelled "Real output, PC, 13 Dec 2026", not screen
recordings. QC records this under G13 as "Pass with disclosure".
