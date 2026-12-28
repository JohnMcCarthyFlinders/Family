"""Write one-sided copies of the data for sharing a single line of the family.

data/paternal/ and data/maternal/ hold filtered copies of tree.json, research.json, pics.json,
media.json, evidence.json, religion.json and certainty.json. A side contains:
  - the home person and their full siblings (and their descendants),
  - the parent on that side, all of that parent's ancestors, and every descendant of those ancestors,
  - the spouses of everyone above (shown as a name only: their own parents are left out),
    except the home person's other parent, who belongs only to the other side.
The viewer loads these copies when the page is opened with ?side=paternal or ?side=maternal.
Run after gedcom2json.py, research.py and evidence.py.
"""
import json, os, re, sys

SIDES = {"paternal": "husb", "maternal": "wife"}
SHOW = {"FBRISCOEBARNES"}   # families of people who married in that relatives asked to see: their parents are kept
DROP = set()   # the other parent, removed from a side but blanked (not dropped) in the parents' family


def people_for(d, role):
    P, F = d["people"], d["families"]
    home = d["home"]
    par = [F[f][role] for f in P[home]["famc"] if F[f][role]]
    anc, stack = set(par), list(par)
    while stack:
        i = stack.pop()
        for f in P[i]["famc"]:
            for x in (F[f]["husb"], F[f]["wife"]):
                if x and x not in anc:
                    anc.add(x); stack.append(x)
    keep, stack = set(anc) | {home}, list(anc) + [home]
    while stack:                       # all descendants of the ancestors (and of the home person)
        i = stack.pop()
        for f in P[i]["fams"]:
            for c in F[f]["chil"]:
                if c not in keep:
                    keep.add(c); stack.append(c)
    blood = set(keep)
    for i in blood:                    # spouses, without their own ancestry
        for f in P[i]["fams"]:
            for x in (F[f]["husb"], F[f]["wife"]):
                if x:
                    keep.add(x)
    other = "wife" if role == "husb" else "husb"
    for f in P[home]["famc"]:            # the other parent appears only on their own side
        x = F[f][other]
        if x and x not in blood:
            keep.discard(x); DROP.add(x)
    for k in SHOW:
        if k in F and any(c in keep for c in F[k]["chil"]): keep |= {x for x in (F[k]["husb"], F[k]["wife"]) if x}
    return keep, blood


def filt(d, keep, blood):
    P, F = d["people"], d["families"]
    fams = {}
    for k, f in F.items():
        h, w = f["husb"], f["wife"]
        if h in DROP: h = None
        if w in DROP: w = None
        if (h in blood) or (w in blood) or any(c in blood for c in f["chil"]) or (k in SHOW and any(c in keep for c in f["chil"])):
            if (h in keep or not h) and (w in keep or not w):
                g = dict(f); g["husb"], g["wife"] = h, w
                if (h, w) != (f["husb"], f["wife"]): g["apart"] = True      # another parent is known, but belongs to the other side
                g["chil"] = [c for c in f["chil"] if c in keep]
                fams[k] = g
    ppl = {}
    for i in keep:
        p = dict(P[i])
        p["famc"] = [f for f in p["famc"] if f in fams and (i in blood or f in SHOW)]
        p["fams"] = [f for f in p["fams"] if f in fams]
        ppl[i] = p
    used = {c["s"] for p in ppl.values() for c in p.get("cites", []) if isinstance(c, dict) and "s" in c}
    for p in ppl.values():
        for e in p["events"]:
            for c in e.get("cites", []) or []:
                if isinstance(c, dict) and "s" in c:
                    used.add(c["s"])
    out = dict(d)
    out["people"], out["families"] = ppl, fams
    out["sources"] = {k: v for k, v in d["sources"].items() if k in used}
    out["notes"] = {k: v for k, v in d["notes"].items() if k in keep}
    out["merged"] = {k: v for k, v in d["merged"].items() if v in keep}
    out["corrections"] = [c for c in d["corrections"] if any(x in keep for x in re.findall(r"I\d{6,}|I[A-Z0-9]+\d{4}", c))]
    return out


def main(root="."):
    D = os.path.join(root, "data")
    d = json.load(open(os.path.join(D, "tree.json")))
    research = json.load(open(os.path.join(D, "research.json")))
    religion = json.load(open(os.path.join(D, "religion.json")))
    media = json.load(open(os.path.join(D, "media.json")))
    evid = json.load(open(os.path.join(D, "evidence.json")))
    pics = json.load(open(os.path.join(D, "pics.json"))) if os.path.exists(os.path.join(D, "pics.json")) else {}
    cert = json.load(open(os.path.join(D, "certainty.json"))) if os.path.exists(os.path.join(D, "certainty.json")) else {}
    essays = json.load(open(os.path.join(D, "essays.json"))) if os.path.exists(os.path.join(D, "essays.json")) else []
    for side, role in SIDES.items():
        DROP.clear()
        keep, blood = people_for(d, role)
        os.makedirs(os.path.join(D, side), exist_ok=True)
        t = filt(d, keep, blood)
        t["side"] = side
        def mfilt(lst):
            out = []
            for m in lst:
                ppl = [p for p in m.get("people", []) if p in keep]
                if ppl:
                    m2 = dict(m); m2["people"] = ppl; m2["prim"] = [p for p in m.get("prim", []) if p in keep]
                    out.append(m2)
            return out
        ev = mfilt(evid)             # plus records tagged to nobody, if an essay on this side shows them
        shown = json.dumps([e for e in essays if e.get("side") in (None, "", side)])
        have = {m["id"] for m in ev}
        extra = [m for m in evid if not m.get("people") and m["id"] not in have and '"%s"' % m["id"] in shown]
        order = {m["id"]: n for n, m in enumerate(evid)}
        ev = sorted(ev + extra, key=lambda m: order[m["id"]])
        files = {"tree.json": t,
                 "research.json": {k: v for k, v in research.items() if k in keep},
                 "religion.json": {k: v for k, v in religion.items() if k in keep},
                 "pics.json": {k: v for k, v in pics.items() if k in keep},
                 "media.json": mfilt(media), "evidence.json": ev,
                 "certainty.json": {k: v for k, v in cert.items() if all(x in t["people"] for x in k.split(">"))}}
        for name, obj in files.items():
            json.dump(obj, open(os.path.join(D, side, name), "w"), ensure_ascii=False, separators=(",", ":"))
        print(f"{side}: {len(t['people'])} people, {len(files['media.json'])} media, {len(files['evidence.json'])} records")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
