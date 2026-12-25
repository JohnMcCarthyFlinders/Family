"""Publish the password-protected copy of the site to the gh-pages branch.

The working repo (main) keeps the plain data and all research files. The repo is PUBLIC (checked 25 Dec 2026).
GitHub Pages serves only the gh-pages branch, which this script rebuilds from scratch:
  index.html, media/, robots.txt, and every data/**/*.json encrypted as *.json.enc.
  oak/, kennington/ and mccarthy/ (the illustrated site: the whole tree, and each family's own) with the data as three small files,
  oak/data/{all,paternal,maternal}.bin: the same JSON, compressed and then encrypted.
Encryption: AES-256-GCM with a key from the family password (PBKDF2-SHA256), as the
browser code in index.html expects. data/crypt.json holds the salt and iteration count;
data/check.enc lets the page test a password.

Usage (from the repo root):  python3 tools/publish.py [--push]
The script asks for the family password (typed twice, hidden). SITE_PASSWORD=... still works
for scripted runs, but typing it at the prompt keeps it out of the shell history.
The password is John McCarthy's choice; ask him for it. It is never written to the repo.
"""
import base64, getpass, gzip, json, os, shutil, subprocess, sys
from cryptography.hazmat.primitives.ciphers.aead import AESGCM
from cryptography.hazmat.primitives.kdf.pbkdf2 import PBKDF2HMAC
from cryptography.hazmat.primitives import hashes

ITER = 310000
REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
OUT = os.path.join(REPO, ".site")


def main():
    pw = os.environ.get("SITE_PASSWORD", "").strip()
    if not pw:
        if not sys.stdin.isatty():
            sys.exit("Set SITE_PASSWORD or run this in a terminal (ask John McCarthy for the password).")
        pw = getpass.getpass("Family password: ").strip()
        if pw != getpass.getpass("Same again: ").strip():
            sys.exit("The two passwords differ; nothing was published.")
    if not pw:
        sys.exit("No password given; nothing was published.")
    if len(pw) < 12:
        print("Warning: the published files can be tested against password guesses offline, so a password "
              "of 12 or more characters (or four unrelated words) is much safer.", file=sys.stderr)
    shutil.rmtree(OUT, ignore_errors=True)
    os.makedirs(OUT + "/data")
    salt = os.urandom(16)
    key = PBKDF2HMAC(algorithm=hashes.SHA256(), length=32, salt=salt, iterations=ITER).derive(pw.encode())
    aes = AESGCM(key)

    def enc(data, dst):
        iv = os.urandom(12)
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        open(dst, "wb").write(iv + aes.encrypt(iv, data, None))

    json.dump({"salt": base64.b64encode(salt).decode(), "iter": ITER}, open(OUT + "/data/crypt.json", "w"))
    enc(b"ok", OUT + "/data/check.enc")
    n = 0
    for root, _, files in os.walk(os.path.join(REPO, "data")):
        for f in files:
            if f.endswith(".json"):
                src = os.path.join(root, f)
                rel = os.path.relpath(src, REPO)
                enc(open(src, "rb").read(), os.path.join(OUT, rel + ".enc")); n += 1
    # The address behind "Add what you know" comes from a secret, because the repository is public.
    contact = os.environ.get("CONTACT_EMAIL", "").strip()
    if contact:
        enc(json.dumps({"email": contact}).encode(), OUT + "/data/contact.json.enc")
    else:
        print('Note: CONTACT_EMAIL is not set, so the "Add what you know" button will not appear.', file=sys.stderr)
    shutil.copy(os.path.join(REPO, "index.html"), OUT)
    shutil.copytree(os.path.join(REPO, "media"), OUT + "/media")
    # The oak: the same data and media, so the two sites can never disagree.
    oak = os.path.join(REPO, "oak")
    if os.path.isdir(oak):
        shutil.copytree(oak, OUT + "/oak", ignore=shutil.ignore_patterns("data"))
        read = lambda *p: json.load(open(os.path.join(REPO, "data", *p), encoding="utf-8"))
        whole = {k: read(k + ".json") for k in ("places", "geo", "essays")}
        for side in ("", "paternal", "maternal"):
            d = {k: read(side, k + ".json") for k in ("tree", "research", "media", "religion", "evidence", "pics", "certainty")}
            if side:      # a family's own file says nothing about the other family
                spots = {(e.get("place") or "") for p in d["tree"]["people"].values() for e in p["events"]} | {(e.get("place") or "") for f in d["tree"]["families"].values() for e in f["events"]}
                low = " | ".join(spots).lower()
                d.update(essays=[e for e in whole["essays"] if e.get("side") in (None, "", side)], places=[p for p in whole["places"] if any(m in low for m in p["match"])],
                         geo={k: v for k, v in whole["geo"].items() if k in {s.strip() for s in spots}})
                d["tree"]["name"] = {"paternal": "The Irish McCarthy Family Tree", "maternal": "The Irish Kennington Family Tree"}[side]
            blob = json.dumps({**whole, **d}, ensure_ascii=False, separators=(",", ":")).encode()
            enc(gzip.compress(blob, 9), f"{OUT}/oak/data/{side or 'all'}.bin")
        for family in ("kennington", "mccarthy"):      # one small page each; everything else is shared with oak/
            shutil.copytree(os.path.join(REPO, family), os.path.join(OUT, family))
    open(OUT + "/robots.txt", "w").write("User-agent: *\nDisallow: /\n")
    open(OUT + "/.nojekyll", "w").write("")
    # Nothing readable may leave: the only plain JSON allowed is crypt.json (salt and iteration count).
    plain = [os.path.relpath(os.path.join(r, f), OUT) for r, _, fs in os.walk(OUT + "/data") for f in fs
             if not f.endswith(".enc") and f != "crypt.json"]
    plain += [os.path.relpath(os.path.join(r, f), OUT) for r, _, fs in os.walk(OUT + "/oak") for f in fs if f.endswith((".json", ".gz", ".ged"))]
    if plain:
        sys.exit(f"Refusing to publish: unencrypted files in the output: {plain}")
    chk = open(OUT + "/data/check.enc", "rb").read()
    if aes.decrypt(chk[:12], chk[12:], None) != b"ok":
        sys.exit("Refusing to publish: the check file does not decrypt.")
    print(f"{n} data files encrypted into {OUT}")
    if "--push" in sys.argv:
        g = lambda *a: subprocess.run(["git", "-C", OUT, *a], check=True, capture_output=True, text=True)
        url = subprocess.run(["git", "-C", REPO, "remote", "get-url", "origin"], check=True, capture_output=True, text=True).stdout.strip()
        email = subprocess.run(["git", "-C", REPO, "log", "-1", "--format=%ae"], capture_output=True, text=True).stdout.strip()
        g("init", "-q", "-b", "gh-pages"); g("add", "-A")
        g("-c", "user.name=John McCarthy", "-c", f"user.email={email}", "commit", "-q", "-m", "Publish encrypted site")
        subprocess.run(["git", "-C", OUT, "-c", "push.negotiate=true", "push", "-q", "-f", url, "gh-pages"], check=True)
        print("pushed gh-pages")


if __name__ == "__main__":
    main()
