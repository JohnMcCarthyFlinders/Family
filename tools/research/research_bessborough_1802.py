#!/usr/bin/env python3
"""Bessborough settlement of 1802 and marriage licence index pages (23 Dec 2026). Safe to run again."""
import json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
load = lambda n: json.load(open(os.path.join(D, "data", n)))
def dump(o, n): json.dump(o, open(os.path.join(D, "data", n), "w"), indent=1, ensure_ascii=False)
A = "https://www.familysearch.org/ark:/61903/3:1:"
M, W = "I262557289512", "I262557289513"
C = [("bessborough-1802-moses-kennington", A + "3Q9M-CSJW-XJ2F", "9 Dec 1802", "'The Representative of Moses Kennington', Bessborough estate, 1802", "A tenant at £16 4s a year, dead by December 1802. From the family settlement of Frederick, Earl of Bessborough.", "Bessborough estate, Kilkenny, Ireland", [M]),
 ("bessborough-1802-lyndon-brownrigg", A + "3Q9M-CSJW-XJ2F", "9 Dec 1802", "The Representatives of John Lyndon and Henry Brownrigg, Bessborough estate, 1802", "John Lyndon's rent was £43 a year and Henry Brownrigg's £37 0s 3d. Both were dead by December 1802. Deacon, Oates, Furness and Norwood are in the same list.", "Bessborough estate, Kilkenny, Ireland", [W, "ILYNDONTHOMAS1811"]),
 ("licence-1825-moses-kennington-rose-deacon", A + "3QS7-L94X-BR7G", "1825", "Marriage licence index: Moses Kennington and Rose Deacon, 1825", "Diocese of Ossory.", "Diocese of Ossory, Kilkenny, Ireland", ["I262553185312", "I262553185313"]),
 ("licence-1810-henry-kenington-margaret-lindon", A + "3QS7-994X-B538", "1810", "Marriage licence index: Henry Kenington and Margaret Lindon, 1810", "Diocese of Ossory.", "Diocese of Ossory, Kilkenny, Ireland", ["I262557289522", "ILINDONMARGARET1810"]),
 ("licence-1812-john-kennington-ann-mathews", A + "3QS7-994X-YRDN", "1812", "Marriage licence index: John Kennington and Ann Mathews, 1812", "Diocese of Waterford and Lismore. Probably John the blacksmith.", "Diocese of Waterford and Lismore, Ireland", ["I262557289516"]),
 ("settlement-1904-daniel-kennington", A + "3Q9M-CSK3-99NB-K", "28 Sep 1904", "Marriage settlement of Richard Daniel and Eliza Kennington, 28 September 1904", "The Daniel farm at Dowling and a house in Carrick-on-Suir, put in trust with Ralph and James Kennington of Corloughan.", "Dowling, Fiddown, Kilkenny, Ireland", ["IDANIELRICHARD1904", "I262557103919", "IDANIELRICHARDSR", "IDANIELMARGARET_DW", "I262557081310"])]
B = {M: """**The first record of him.** Until December 2026 this Moses was known only from the family's own notes. He now has a record. On 9 December 1802 Frederick, Earl of Bessborough, and his son Lord Duncannon made a family settlement of their estates, and it lists the tenants. Among them is "the Representative of Moses Kennington at the yearly rent of £16:4".

A tenant's representative was his heir or executor, so Moses had died by then, as the family notes say. His neighbours in the list include Deacon, Oates, Furness and Norwood, all names that later married into the family. "The Representative of Henry Brownrigg" is there too, which gives some support to the name of Moses's wife. The deed does not say which townland was his, or who his parents and children were.""",
 "ILYNDONTHOMAS1811": """**A John Lyndon before 1802.** The Earl of Bessborough's settlement of 9 December 1802 lists "the Representative of Jno Lyndon" as a tenant at £43 a year. So a John Lyndon had held a good farm on the estate and had died by then. He may have been Thomas's father or grandfather, but the deed does not say.""",
 "I262557103919": """**The marriage settlement.** On 28 September 1904, eight days before the wedding, Richard's parents put their property into trust for the marriage. It was the farm at Dowling, a little over 64 acres, held from Viscount Duncannon at £38 a year, and a house and yard in New Street, Carrick-on-Suir. The trustees were Ralph and James Kennington of Corloughan."""}
if __name__ == "__main__":
    E = load("evidence.json"); have = {x["id"] for x in E}; P = load("tree.json")["people"]; X = load("research.json"); Q = X.get("people", X)
    for n, u, date, title, desc, place, who in C:
        for w in who: assert w in P, w
        if "ev-" + n not in have:
            f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
            E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": title, "cat": "record", "date": date, "place": place, "desc": desc, "year": int(date[-4:]), "people": who, "prim": [], "w": w, "h": h, "url": u, "via": "FamilySearch full-text search (read 23 Dec 2026)"})
        for p in who:
            r = Q.setdefault(p, {"bio": "", "records": [], "checks": []}); r.setdefault("records", [])
            if not any(x.get("label") == title for x in r["records"]): r["records"].append({"label": title, "url": u})
    for k, t in B.items():
        r = Q.setdefault(k, {"bio": "", "records": [], "checks": []})
        if t not in r["bio"]: r["bio"] = (r["bio"].strip() + "\n\n" + t).strip()
    dump(E, "evidence.json"); dump(X, "research.json")
