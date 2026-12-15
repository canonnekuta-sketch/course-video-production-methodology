import os, re, sys, pathlib
root = pathlib.Path(sys.argv[1])
def names(var):
    return [x.strip() for x in os.environ.get(var, "").split(",") if x.strip()]
hosts, priv = names("SYNC_HOST_NAMES"), names("SYNC_PRIVATE_WORDS")
pc = os.environ.get("SYNC_PC_OWNER", "").strip()
skill = root / "skills" / "technical-tutorial-production"
for n in hosts:
    a = skill / "references" / (n.lower() + "-grokbot-recording-adapter.md")
    b = skill / "scripts" / ("import_" + n.lower() + "_recording.py")
    if a.exists(): a.rename(skill / "references" / "recording-host-grokbot-recording-adapter.md")
    if b.exists(): b.rename(skill / "scripts" / "import_recording_host_recording.py")
for p in root.rglob("*"):
    if not p.is_file(): continue
    try: t = p.read_text(encoding="utf-8")
    except Exception: continue
    o = t
    for n in hosts:
        nl = n.lower(); nu = nl.capitalize()
        t = re.sub(re.escape(nl) + r"-grokbot", "recording-host-grokbot", t, flags=re.I)
        t = re.sub("import_" + re.escape(nl) + "_recording", "import_recording_host_recording", t, flags=re.I)
        t = re.sub(r"\b" + re.escape(nu) + r"\b", "Recording host", t)
        t = re.sub(r"\b" + re.escape(nl) + r"\b", "recording-host", t)
    if pc: t = t.replace(pc, "<owner-windows-pc>")
    t = re.sub(r"DESKTOP-[A-Z0-9]+", "<windows-pc>", t)
    for n in priv:
        t = re.sub(r"\b" + re.escape(n) + r"\b", "<excluded-build-host>", t, flags=re.I)
    if t != o: p.write_text(t, encoding="utf-8")
