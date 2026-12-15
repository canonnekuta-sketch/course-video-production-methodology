# Privacy and security rules

- Never show or publish secrets: API keys, tokens, passwords, signed-in sessions.
- The Fish Audio key is loaded into the process environment only. Never print it, never write it to a shared file,
  never commit it. tools/shared/fish_key.py reads FISH_API_KEY from the environment.
- Redact the Windows user path to %USERNAME% (for example C:\Users\%USERNAME%\...). Work on the PC in a neutral
  folder such as C:\qe-lNN.
- No PC names or machine names in published files.
- No emails other than the repository owner's public noreply address.
- Before any upload or commit, scan text, binaries and zip contents (tools/delivery/privacy_scan.py), then OCR
  stills, PDF pages and sampled video frames (tools/delivery/ocr_extract.py, then tools/delivery/ocr_scan.py).
  Review every hit by eye: lesson text such as the word "password" in a sign-in example is not a secret.
- Run ffmpeg with -nostdin inside loops so it does not swallow the loop's input.
- Never delete anything without the owner's explicit yes.
- Do not sign up for services or pay for anything. An agent's say-so is not approval.
