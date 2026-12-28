"""Checks run before the site is published, so a damaged or half-built tree can never
replace a good live site. Nothing here writes anything; it only refuses.

Run by .github/workflows/publish.yml. Set ALLOW_SHRINK=1 to override the size guard,
which is the only check meant to be overridable by a human who knows why.
"""
import json, os, subprocess, sys

FAIL = []
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
os.chdir(REPO)


def die(msg):
    FAIL.append(msg)


# 1. Every data file must be valid JSON. A truncated write would otherwise publish fine
#    and leave the site unreadable.
data_files = []
for root, _, files in os.walk("data"):
    for f in files:
        if f.endswith(".json"):
            p = os.path.join(root, f)
            data_files.append(p)
            try:
                json.load(open(p, encoding="utf-8"))
            except Exception as e:
                die(f"{p} is not valid JSON: {e}")

# 2. The tree must actually hold a tree.
try:
    tree = json.load(open("data/tree.json", encoding="utf-8"))
    people, fams = len(tree.get("people", {})), len(tree.get("families", {}))
    print(f"tree.json: {people} people, {fams} families")
    if people < 300:
        die(f"tree.json has only {people} people; it held well over 400. Refusing to publish.")
    if fams < 100:
        die(f"tree.json has only {fams} families. Refusing to publish.")
except FileNotFoundError:
    die("data/tree.json is missing.")
except Exception as e:
    die(f"data/tree.json could not be read: {e}")

# 3. Every image referenced by evidence.json must exist, so the site never publishes
#    broken record images.
try:
    ev = json.load(open("data/evidence.json", encoding="utf-8"))
    missing = [e["file"] for e in ev if not e.get("held") and not os.path.exists(e.get("file", ""))]
    missing += [e["thumb"] for e in ev if not e.get("held") and not os.path.exists(e.get("thumb", ""))]
    print(f"evidence.json: {len(ev)} records, {len(missing)} missing images")
    if missing:
        die(f"evidence.json points at files that are not in the repo: {missing[:5]}")
except FileNotFoundError:
    pass
except Exception as e:
    die(f"data/evidence.json could not be read: {e}")

# 3a. The 70-year rule: no newspaper picture less than 70 years old may be published.
_r = subprocess.run([sys.executable, "-I", "tools/newsprint_rule.py", "--check"], capture_output=True, text=True)
print(_r.stdout.strip() or _r.stderr.strip())
if _r.returncode:
    die(_r.stderr.strip())

# 3b. Essays: every picture and every quoted record must exist.
try:
    evid = {e["id"] for e in json.load(open("data/evidence.json", encoding="utf-8")) if not e.get("held")}
    essays = json.load(open("data/essays.json", encoding="utf-8"))
    bad = [b.get("file") or b.get("ev") for x in essays for b in x["blocks"]
           if (b["t"] == "fig" and not os.path.exists(b["file"])) or (b["t"] == "ev" and b["ev"] not in evid)]
    print(f"essays.json: {len(essays)} essays, {len(bad)} missing pictures")
    if bad:
        die(f"essays.json points at pictures that are not in the repo: {bad[:5]}")
except FileNotFoundError:
    pass
except Exception as e:
    die(f"data/essays.json could not be read: {e}")

# 3c. The oak (second site) must be whole.
if os.path.isdir("oak"):
    need = ["index.html", "style.css", "app.js", "core.js", "oak.js", "world.js", "shade.js", "lands.js", "minis.js", "post.js", "weave.js", "chart.js", "atlas.js", "tidy.js", "layout.js", "maps.js", "initials.js",
            "lib/three.min.js", "lib/leaflet.js", "lib/leaflet.css", "audio/opening.mp3", "../kennington/index.html", "../mccarthy/index.html"]
    need += [f"land/{n}{k}" for n in ("kennington", "mccarthy", "both") for k in (".webp", "-sat.webp", "-sat-s.webp", "-shape.webp", "-mask.webp", "-h.png")]
    gone = [f for f in need if not os.path.exists("oak/" + f)]
    print(f"oak: {len(need) - len(gone)} of {len(need)} files present")
    if gone:
        die(f"the oak site is missing files: {gone}")

# 4. The new site must not be dramatically smaller than the one already live.
#    This is the guard against publishing a half-built or wrongly-checked-out tree.
media = sum(len(fs) for _, _, fs in os.walk("media"))
print(f"working tree: {media} media files, {len(data_files)} data files")
try:
    subprocess.run(["git", "fetch", "-q", "origin", "gh-pages"], check=True, capture_output=True)
    live = subprocess.run(["git", "ls-tree", "-r", "--name-only", "FETCH_HEAD"],
                          check=True, capture_output=True, text=True).stdout.split()
    live_media = sum(1 for p in live if p.startswith("media/"))
    live_data = sum(1 for p in live if p.endswith(".enc"))
    print(f"live site:    {live_media} media files, {live_data} data files")
    shrank = []
    if live_media and media < live_media * 0.9:
        shrank.append(f"media {live_media} -> {media}")
    if live_data and len(data_files) < live_data * 0.9:
        shrank.append(f"data {live_data} -> {len(data_files)}")
    if shrank:
        if os.environ.get("ALLOW_SHRINK") == "1":
            print(f"WARNING: the site shrank ({'; '.join(shrank)}), publishing anyway as requested.")
        else:
            die("The new site is much smaller than the live one (" + "; ".join(shrank) +
                "). If that is deliberate, re-run with 'Publish even if the site shrinks' ticked.")
except subprocess.CalledProcessError:
    print("No gh-pages branch yet; skipping the size comparison.")

if FAIL:
    print("\nNothing was published. Problems found:")
    for m in FAIL:
        print(f"  - {m}")
    sys.exit(1)
print("\nPre-flight checks passed.")
