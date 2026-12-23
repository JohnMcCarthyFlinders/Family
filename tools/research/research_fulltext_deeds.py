#!/usr/bin/env python3
"""Will calendars of 1905 and 1912, and deeds of 1826, 1908 and 1910 (23 Dec 2026). Safe to run again."""
import json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
load = lambda n: json.load(open(os.path.join(D, "data", n)))
def dump(o, n): json.dump(o, open(os.path.join(D, "data", n), "w"), indent=1, ensure_ascii=False)
A = "https://www.familysearch.org/ark:/61903/3:1:"
RA, RI, RO, JO, HA = "I262557081310", "IKENRICHARD1843", "I262557289518", "I262557103933", "IPOWERANNEHANNAH"
C = [("probate-1905-ralph-kennington", A + "33SQ-GTMX-DP4", "27 Oct 1905", "Probate of the will of Ralph Kennington of Corloughan, 27 October 1905", "Died 21 September 1905. Granted to the Revds Thomas E. Winder and George W. Greene; effects £455 7s 11d.", "Corloughan, Fiddown, Kilkenny, Ireland", [RA]),
 ("administration-1912-richard-kennington", A + "33S7-9TMC-T2V", "4 Jul 1912", "Administration of the estate of Richard Kennington, blacksmith, 4 July 1912", "Granted to Ralph Kennington, blacksmith; effects £72.", "Ballyglassoon, Fiddown, Kilkenny, Ireland", [RI, "IKENRALPH1870_BG"]),
 ("lease-1826-robert-kennington-witness", A + "3Q9M-CSJW-496S-V", "13 Mar 1826", "Lease from Daniel Osborne of Kilmoliver, witnessed by Robert Kennington, 13 March 1826", "Possibly this Robert. The memorial was sworn in February 1829.", "Kilmoliver, Kilkenny, Ireland", [RO]),
 ("charge-1908-john-kennington-ballygown", A + "3Q9M-CS5H-9SMZ-D", "11 Jul 1908", "John Kennington of Ballygown charges his farms with a debt of £68, 11 July 1908", "41 acres at Ballygown and nearly 6 at Dowling, held from the Earl of Bessborough.", "Ballygowan, Fiddown, Kilkenny, Ireland", [JO]),
 ("deed-1910-hannah-kennington", A + "3Q9M-CSJ4-KS3D-3", "13 Jan 1910", "Deed of Hannah Kennington of Ballygown and Robert Power, 13 January 1910", "The trustees were her father-in-law Ralph's two executors.", "Ballygowan, Fiddown, Kilkenny, Ireland", [HA, JO])]
B = {RA: """**His will.** The will calendar for 1905 says that Ralph died on 21 September 1905, two days before his burial. He left effects of £455 7s 11d, a good sum for a tenant farmer. His executors were two Church of Ireland clergymen, the Rev. Thomas E. Winder and the Rev. George W. Greene. In 1910 the same two men were trustees in a deed with his daughter-in-law Hannah at Ballygown.""",
 JO: """**The farm at Ballygown.** Two deeds describe the farm. In July 1908 John owed £68 to James Walsh junior, a merchant of Templeorum, and pledged his land for it: 41 acres at Ballygown and nearly 6 at Dowling, held from the Earl of Bessborough. In January 1910 Hannah and Robert Power, probably her brother, charged the same lands with £50 to two trustees, who had been the executors of John's father."""}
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
