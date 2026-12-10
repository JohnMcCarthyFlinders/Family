#!/usr/bin/env python3
"""Convert an Ancestry GEDCOM export into data/tree.json for the viewer.

Usage: python3 tools/gedcom2json.py "McCarthy Family Tree.ged" data/tree.json
"""
import html
import os
import json
import re
import sys
from collections import Counter

EVENT_LABELS = {
    "BIRT": "Birth", "CHR": "Christening", "BAPM": "Baptism", "RESI": "Residence",
    "MARR": "Marriage", "DIV": "Divorce", "DEAT": "Death", "BURI": "Burial",
    "CREM": "Cremation", "PROB": "Probate", "OCCU": "Occupation", "EMIG": "Emigration",
    "IMMI": "Immigration", "NATU": "Naturalisation", "CENS": "Census", "EDUC": "Education",
    "RELI": "Religion", "EVEN": "Event", "WILL": "Will", "GRAD": "Graduation",
    "RETI": "Retirement", "ENGA": "Engagement", "MARB": "Marriage banns",
}
MONTHS = {m: i for i, m in enumerate(
    ["JAN", "FEB", "MAR", "APR", "MAY", "JUN", "JUL", "AUG", "SEP", "OCT", "NOV", "DEC"], 1)}


def parse_lines(path):
    root = {"tag": "ROOT", "value": "", "children": []}
    stack = [(-1, root)]
    with open(path, encoding="utf-8-sig") as fh:
        for raw in fh:
            line = raw.rstrip("\r\n")
            if not line.strip():
                continue
            m = re.match(r"^\s*(\d+)\s+(@[^@]+@\s+)?(\S+)(?:\s(.*))?$", line)
            if not m:
                continue
            level = int(m.group(1))
            xref = (m.group(2) or "").strip() or None
            node = {"tag": m.group(3), "value": m.group(4) or "", "xref": xref, "children": []}
            if node["tag"] in ("CONT", "CONC") and stack:
                parent = stack[-1][1] if stack[-1][0] == level - 1 else None
                if parent is not None:
                    parent["value"] += ("\n" if node["tag"] == "CONT" else "") + node["value"]
                    continue
            while stack and stack[-1][0] >= level:
                stack.pop()
            stack[-1][1]["children"].append(node)
            stack.append((level, node))
    return root["children"]


def kids(node, tag=None):
    return [c for c in node["children"] if tag is None or c["tag"] == tag]


def first(node, tag, default=""):
    for c in node["children"]:
        if c["tag"] == tag:
            return c["value"]
    return default


def clean(text):
    text = html.unescape(text or "")
    text = re.sub(r"<[^>]+>", "", text)
    return re.sub(r"[ \t]+", " ", text).strip()


def date_sort(d):
    """Return (year, month, day) or None for a GEDCOM date string."""
    if not d:
        return None
    s = d.upper()
    years = re.findall(r"\b(\d{3,4})\b", s)
    if not years:
        return None
    year = int(years[0])
    month = 0
    day = 0
    m = re.search(r"(?:(\d{1,2})\s+)?(JAN|FEB|MAR|APR|MAY|JUN|JUL|AUG|SEP|OCT|NOV|DEC)\w*\s+" + years[0], s)
    if m:
        month = MONTHS[m.group(2)]
        day = int(m.group(1) or 0)
    return [year, month, day]


def citations(node):
    out = []
    for s in kids(node, "SOUR"):
        ref = s["value"].strip()
        if not ref.startswith("@"):
            continue
        cite = {"s": ref.strip("@")}
        page = clean(first(s, "PAGE"))
        if page:
            cite["page"] = page
        for d in kids(s, "DATA"):
            www = first(d, "WWW")
            if www:
                cite["url"] = www.strip()
        key = (cite["s"], cite.get("page", ""))
        if key not in {(c["s"], c.get("page", "")) for c in out}:
            out.append(cite)
    return out


def event(node):
    ev = {"type": node["tag"], "label": EVENT_LABELS.get(node["tag"], node["tag"].title())}
    if node["tag"] == "EVEN":
        t = first(node, "TYPE")
        if t:
            ev["label"] = clean(t)
    val = clean(node["value"])
    if val and val.upper() != "Y":
        ev["value"] = val
    date = clean(first(node, "DATE"))
    if date:
        ev["date"] = date
        ds = date_sort(date)
        if ds:
            ev["sort"] = ds
    plac = clean(first(node, "PLAC"))
    if plac:
        ev["place"] = plac
    desc = clean(first(node, "_DSCR"))
    if desc:
        ev["desc"] = desc
    note = clean(first(node, "NOTE"))
    if note and not note.startswith("@"):
        ev["note"] = note
    cites = citations(node)
    if cites:
        ev["cites"] = cites
    return ev


def main(src, dst):
    records = parse_lines(src)
    tree_name = "Family Tree"
    exported = ""
    for r in records:
        if r["tag"] == "HEAD":
            for s in kids(r, "SOUR"):
                tree_name = first(s, "_TREE", tree_name) or tree_name
            exported = first(r, "DATE")

    sources, media, people, families = {}, {}, {}, {}
    for r in records:
        x = (r.get("xref") or "").strip("@")
        if r["tag"] == "SOUR" and x:
            sources[x] = {k: v for k, v in {
                "title": clean(first(r, "TITL")),
                "author": clean(first(r, "AUTH")),
                "pub": clean(first(r, "PUBL")),
                "note": clean(first(r, "NOTE")),
            }.items() if v}
        elif r["tag"] == "OBJE" and x:
            title = ""
            kind = ""
            for f in kids(r, "FILE"):
                title = clean(first(f, "TITL"))
                for fm in kids(f, "FORM"):
                    kind = first(fm, "_MTYPE") or first(fm, "TYPE")
            media[x] = {"title": title or "Untitled", "kind": kind}

    for r in records:
        x = (r.get("xref") or "").strip("@")
        if r["tag"] == "INDI" and x:
            names = []
            for n in kids(r, "NAME"):
                given = clean(first(n, "GIVN"))
                surname = clean(first(n, "SURN"))
                if not given and not surname:
                    m = re.match(r"^(.*?)/(.*?)/(.*)$", n["value"])
                    if m:
                        given, surname = clean(m.group(1)), clean(m.group(2))
                    else:
                        given = clean(n["value"])
                names.append({"given": given, "surname": surname})
            if not names:
                names = [{"given": "", "surname": ""}]
            events = [event(c) for c in r["children"] if c["tag"] in EVENT_LABELS]
            p = {
                "id": x,
                "given": names[0]["given"],
                "surname": names[0]["surname"],
                "sex": first(r, "SEX") or "U",
                "famc": [c["value"].strip("@") for c in kids(r, "FAMC")],
                "fams": [c["value"].strip("@") for c in kids(r, "FAMS")],
                "events": events,
                "media": [media[c["value"].strip("@")]["title"] for c in kids(r, "OBJE")
                          if c["value"].strip("@") in media],
            }
            alts = []
            for n in names[1:]:
                full = " ".join(v for v in (n["given"], n["surname"]) if v)
                primary = " ".join(v for v in (p["given"], p["surname"]) if v)
                if full and full != primary and full not in alts:
                    alts.append(full)
            if alts:
                p["aka"] = alts
            cites = citations(r)
            for n in kids(r, "NAME"):
                cites += [c for c in citations(n) if c not in cites]
            if cites:
                p["cites"] = cites
            people[x] = p
        elif r["tag"] == "FAM" and x:
            families[x] = {
                "id": x,
                "husb": first(r, "HUSB").strip("@") or None,
                "wife": first(r, "WIFE").strip("@") or None,
                "chil": [c["value"].strip("@") for c in kids(r, "CHIL")],
                "events": [event(c) for c in r["children"] if c["tag"] in EVENT_LABELS],
            }

    # Make family links consistent in both directions.
    for f in families.values():
        for role in ("husb", "wife"):
            pid = f[role]
            if pid in people and f["id"] not in people[pid]["fams"]:
                people[pid]["fams"].append(f["id"])
        for c in f["chil"]:
            if c in people and f["id"] not in people[c]["famc"]:
                people[c]["famc"].append(f["id"])

    # Home person: first individual in the file (Ancestry writes the home person first).
    home = next((r["xref"].strip("@") for r in records if r["tag"] == "INDI"), None)

    data = {
        "people": people,
        "families": families,
        "sources": sources,
        "home": home,
    }
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import corrections
    corrections.apply(data)
    people, families = data["people"], data["families"]
    data = {
        "name": tree_name,
        "exported": exported,
        "home": home,
        "people": people,
        "families": families,
        "sources": sources,
        "notes": data["notes"],
        "corrections": data["corrections"],
        "merged": data.get("merged", {}),
    }
    with open(dst, "w", encoding="utf-8") as fh:
        json.dump(data, fh, ensure_ascii=False, separators=(",", ":"))
    print(f"{len(people)} people, {len(families)} families, {len(sources)} sources -> {dst}")
    print("Top surnames:", Counter(p["surname"] for p in people.values()).most_common(8))
    import religion
    religion.main(dst, os.path.join(os.path.dirname(dst), "religion.json"))


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
