"""Two finds John sent on 2 January 2027 for John Ralph Warren (IWARRENJOHNRALPH):
the National Library catalogue entry for an 1831 lease of Old Connaught, Co. Dublin,
and a scan of a death notice of July 1844 for his second son George Frederick.
Run once from the repo root."""
import json
from PIL import Image

PID = "IWARRENJOHNRALPH"

# ---- research.json: bio, records, checks -------------------------------------------------
F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))
r = R[PID]

PARA = (
    "Two records John found in January 2027 add to this. The first is a lease of 1831 from Henry Broderick "
    "to John Ralph Warren of property at Old Connaught, Co. Dublin, which survives in the Riall Papers at the "
    "National Library of Ireland (MS 52,002/771). Old Connaught lies south of Dublin, beside Bray, and the lease "
    "fits the Dublin life the 1902 genealogy describes. The second is a death notice in a Limerick newspaper of "
    "about 6 July 1844: \u201cGeorge Frederick, second son of John Ralph Warren, Esq. of Clonekerin, Queen\u2019s County.\u201d "
    "It gives no date, age or place of death. It names a second son who did not grow up, and it puts the family in "
    "Queen\u2019s County in the same year as the valuation entry at Curraclone. \u201cClonekerin\u201d is the newspaper\u2019s "
    "spelling and no townland of that name has been found; the likeliest reading is Clonkeen, where the family "
    "tombstone stood, though Curraclone cannot be ruled out."
)
if PARA not in r["bio"]:
    r["bio"] = r["bio"].rstrip() + "\n\n" + PARA

RECS = [
    {"label": "Lease from Henry Broderick to John Ralph Warren relating to Old Connaught, Co. Dublin, 1831: "
              "National Library of Ireland, Riall Papers, MS 52,002/771 (Manuscripts Reading Room, not digitised)",
     "url": "https://catalogue.nli.ie/Record/vtls000948143"},
    {"label": "Death of George Frederick, his second son: a Limerick newspaper of about 6 July 1844 "
              "(the copy John supplied; the masthead is not on the page)",
     "url": ""},
]
have = {x["label"] for x in r["records"]}
for x in RECS:
    if x["label"] not in have:
        r["records"].append(x)

CHECKS = [
    "George Frederick Warren, his second son, is known only from the notice of July 1844. No date, age or place of "
    "death is given, and he is not on the tree. A burial register, or the family tombstone, would place him.",
    "\u201cClonekerin, Queen\u2019s County\u201d, as the 1844 notice spells it, has not been matched to a townland. Clonkeen and "
    "Curraclone are the nearest candidates. Griffith\u2019s Valuation for the parish would settle where he was living.",
    "The 1831 lease of Old Connaught is at the National Library and is not digitised. It would show what he held "
    "near Dublin, and may name his family.",
]
for c in CHECKS:
    if c not in r["checks"]:
        r["checks"].append(c)

json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- tree.json: the 1831 lease as a land record ------------------------------------------
T = "data/tree.json"
d = json.load(open(T, encoding="utf-8"))
p = d["people"][PID]
NOTE = ("Lease of 1831 from Henry Broderick, National Library of Ireland, Riall Papers, MS 52,002/771")
if not any(e.get("note") == NOTE for e in p["events"]):
    p["events"].append({"type": "PROP", "label": "Land", "date": "1831", "sort": [1831, 0, 0],
                        "place": "Old Connaught, Dublin, Ireland", "note": NOTE})
json.dump(d, open(T, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- evidence.json: the cutting ----------------------------------------------------------
E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
NAME = "warren-george-frederick-1844"
if not any(x["id"] == "ev-" + NAME for x in ev):
    im = Image.open(f"media/evidence/{NAME}.jpg")
    ev.append({
        "id": "ev-" + NAME,
        "file": f"media/evidence/{NAME}.jpg",
        "thumb": f"media/evidence/thumb/{NAME}.jpg",
        "title": "Death of George Frederick, second son of John Ralph Warren, July 1844",
        "cat": "record",
        "date": "Jul 1844",
        "place": "Queen's County, Ireland",
        "desc": "\u201cGeorge Frederick, second son of John Ralph Warren, Esq. of Clonekerin, Queen\u2019s County.\u201d "
                "The notice gives no date, age or place of death. The entries above it are for Larne and Enniskillen.",
        "year": 1844,
        "people": [PID],
        "prim": [],
        "w": im.size[0], "h": im.size[1],
        "url": "",
        "via": "Deaths column of a Limerick newspaper of about 6 July 1844; the page carries advertisements dated "
               "3 and 6 July 1844 but no masthead. Scan supplied by John, 2 January 2027.",
    })
json.dump(ev, open(E, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
