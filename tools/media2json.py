#!/usr/bin/env python3
"""Build media/ and data/media.json from an Ancestry media zip plus the GEDCOM.

Usage: python3 tools/media2json.py "McCarthy Family Tree.ged" photos.zip
The zip holds media/<object-id>.jpg and meta.json (title, category, date, place, description, origin).
"""
import hashlib, io, json, os, re, sys, zipfile
from collections import defaultdict
from PIL import Image

# Not family material: a church logo and screenshots of other websites' database/tree pages.
EXCLUDE = {
    "368c3e6f-6cf9-41c6-8741-8d41450d7f22": "Church of England logo, not a family image",
    "727ed28e-3b86-4fa4-84a9-6b44f5633b29": "screenshot of another site's database entry",
    "86b1c343-ffb5-4657-a1df-152bd6dff2c7": "screenshot of another website's family tree",
}
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def gedcom_links(path):
    lines = open(path, encoding="utf-8-sig").read().split("\n")
    obj_oid, oid_type, links, prim = {}, {}, defaultdict(list), defaultdict(list)
    cur = indi = last_obj = None
    for l in lines:
        m = re.match(r"0 @(\w+)@ (\w+)", l)
        if m:
            cur, kind = m.group(1), m.group(2)
            indi = cur if kind == "INDI" else None
            continue
        if l.startswith("0 "):
            cur = indi = None
            continue
        if cur and not indi:
            mm = re.match(r"1 _OID (\S+)", l)
            if mm: obj_oid[cur] = mm.group(1)
            mm = re.match(r"3 _MTYPE (\S+)", l)
            if mm: oid_type[cur] = mm.group(1)
        if indi:
            mm = re.match(r"1 OBJE @(\w+)@", l)
            if mm:
                last_obj = mm.group(1); links[last_obj].append(indi); continue
            if l.startswith("2 _PRIM Y") and last_obj:
                prim[last_obj].append(indi)
            if l.startswith("1 "): last_obj = None
    return obj_oid, oid_type, links, prim

def main(ged, zpath):
    tree = json.load(open(os.path.join(ROOT, "data/tree.json")))
    merged, P = tree.get("merged", {}), tree["people"]
    obj_oid, oid_type, links, prim = gedcom_links(ged)
    by_oid = {v: k for k, v in obj_oid.items()}
    z = zipfile.ZipFile(zpath)
    meta = json.loads(z.read("meta.json"))
    os.makedirs(os.path.join(ROOT, "media/thumb"), exist_ok=True)
    out, skipped, seen_hash = [], [], {}
    for oid, m in meta.items():
        if oid in EXCLUDE:
            skipped.append((m.get("title"), EXCLUDE[oid])); continue
        if "findagrave" in (m.get("origin") or "").lower():
            skipped.append((m.get("title"), "photo taken from Find a Grave, not a family photo")); continue
        name = f"media/{oid}.jpg"
        if name not in z.namelist():
            continue
        obj = by_oid.get(oid)
        people = [merged.get(i, i) for i in links.get(obj, [])]
        people = [p for p in dict.fromkeys(people) if p in P]
        if not people:
            skipped.append((m.get("title"), "not linked to anyone in the tree")); continue
        raw = z.read(name)
        digest = hashlib.md5(raw).hexdigest()
        if digest in seen_hash:
            first = seen_hash[digest]
            first["people"] = list(dict.fromkeys(first["people"] + people))
            first["prim"] = list(dict.fromkeys(first["prim"] + [merged.get(i, i) for i in prim.get(obj, [])]))
            continue
        img = Image.open(io.BytesIO(raw))
        img = img.convert("RGB")
        img.thumbnail((1400, 1400))
        img.save(os.path.join(ROOT, name), "JPEG", quality=82, optimize=True, progressive=True)
        t = img.copy(); t.thumbnail((360, 360))
        t.save(os.path.join(ROOT, f"media/thumb/{oid}.jpg"), "JPEG", quality=78, optimize=True)
        cat = (m.get("category") or "").lower()
        gt = (oid_type.get(obj) or "").lower()
        if gt in ("portrait", "headstone", "document"): cat = gt
        if cat not in ("photo", "portrait", "document", "headstone"): cat = "other" if cat else "photo"
        title = (m.get("title") or "").strip()
        if re.fullmatch(r"[0-9A-F-]{36}", title, re.I) or re.match(r"(Android Photo|Screenshot)", title, re.I):
            title = {"photo": "Photograph", "portrait": "Portrait", "document": "Document", "headstone": "Headstone"}.get(cat, "Image")
        code = re.fullmatch(r"\d+\.?\s*([a-z ]+?)\s*(\d{4})([a-d]?)", title, re.I)
        if code:
            who = P[people[0]]
            title = f"{' '.join(x for x in (who['given'], who['surname']) if x)}: record, {code.group(2)}"
        yr = re.search(r"\b(1[5-9]\d\d|20[0-2]\d)\b", (m.get("date") or "") + " " + (m.get("title") or ""))
        item = {"id": oid, "file": name, "thumb": f"media/thumb/{oid}.jpg", "title": title, "cat": cat,
                    "date": m.get("date") or "", "place": m.get("location") or "", "desc": (m.get("description") or "").strip(),
                    "year": int(yr.group(1)) if yr else None, "people": people,
                    "prim": [merged.get(i, i) for i in prim.get(obj, [])], "w": img.width, "h": img.height}
        seen_hash[digest] = item
        out.append(item)
    json.dump(out, open(os.path.join(ROOT, "data/media.json"), "w"), ensure_ascii=False, indent=0)
    print(len(out), "media items;", len(skipped), "skipped")
    for s in skipped: print("  skipped:", *s)

if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
