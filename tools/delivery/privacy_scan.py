# Privacy scan for a folder about to be published (copied from drive-upload/l0409/scan.py; key now read from env).
# Usage: python3 privacy_scan.py <folder> [more folders or files] > scan.json
# Exit code 1 when any hit is found. Optional: PRIVACY_NAMES="name1,name2" adds private names or machine names to flag.
import os, sys, zipfile, io, re, json
K = os.environ.get("FISH_API_KEY", "").encode()  # optional: when set, every file is also checked for the key itself
EXTRA_NAMES = [x.strip() for x in os.environ.get("PRIVACY_NAMES", "").split(",") if x.strip()]
roots = sys.argv[1:]
if not roots: raise SystemExit(__doc__ or "usage: privacy_scan.py <folder>")
BS = b"\\"
pats = {
 "win_user_path": re.compile(rb"[A-Za-z]:" + BS + rb"{1,4}Users" + BS + rb"{1,4}[^\\/\s\"']+", re.I),
 "users_name": re.compile(rb"Users[\\/]+(?!%USERNAME%)[^\\/\s\"']+", re.I),
 "box_home": re.compile(rb"/home/box"),
 "workspace": re.compile(rb"/workspace/"),
 "token_like": re.compile(rb"(ghp_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-[A-Za-z0-9]{20,}|ya29\.[A-Za-z0-9_-]{20,}|AKIA[0-9A-Z]{16}|xox[bap]-)"),
 "bearer_value": re.compile(rb"Bearer\s+[A-Za-z0-9_\-\.]{16,}"),
 "email": re.compile(rb"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}"),
}
KV = [K, K.decode().encode("utf-16-le"), K.decode().encode("utf-16-be")] if K else []
if EXTRA_NAMES:
    pats["private_name"] = re.compile(b"|".join(re.escape(n.encode()) for n in EXTRA_NAMES), re.I)
hits = {}
def scan(name, data):
    found = {}
    for v in KV:
        if v in data: found["fish_key"] = found.get("fish_key", 0) + data.count(v)
    for pn, p in pats.items():
        ms = [m.group(0) for m in p.finditer(data)]
        if ms:
            if pn in ("win_user_path", "username", "users_name", "email", "token_like"):
                found[pn] = {"n": len(ms), "vals": sorted(set(m.decode("latin1") for m in ms))[:6]}
            else:
                found[pn] = len(ms)
    if "C:\\Users".encode("utf-16-le") in data: found["win_user_path_utf16"] = 1
    if found: hits[name] = found
def walk_zip(name, data, depth=0):
    try:
        z = zipfile.ZipFile(io.BytesIO(data))
    except Exception as e:
        hits[name] = {"zip_error": str(e)}; return
    for i in z.infolist():
        if i.is_dir(): continue
        d = z.read(i)
        n = name + "!" + i.filename
        scan(n, d)
        if i.filename.lower().endswith(".zip") and depth < 3: walk_zip(n, d, depth + 1)
def files_of(root):
    if os.path.isfile(root):
        yield root, os.path.basename(root); return
    for dp, dn, fn in os.walk(root):
        if ".git" in dp.split(os.sep): continue
        for f in fn: yield os.path.join(dp, f), os.path.relpath(os.path.join(dp, f), root)
for root in roots:
  for p, rel in files_of(root):
        low = os.path.basename(p).lower()
        if low.startswith(".env") or re.search(r"credential|secret|\.pem$|\.key$|id_rsa", low):
            hits.setdefault(rel, {})["suspicious_filename"] = 1
        d = open(p, "rb").read()
        scan(rel, d)
        if low.endswith(".zip"): walk_zip(rel, d)
print(json.dumps(hits, indent=1))
sys.exit(1 if hits else 0)
