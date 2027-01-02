"""The Find a Grave memorial for William Edward Daniel (199436510), read on 2 January 2027 once John
approved opening it. It gives the cemetery, the plot and the inscription. Run once from the repo root."""
import json

W = "I262553836720"
PLACE = "Alberton Cemetery, Alberton, Wellington Shire, Victoria, Australia"

g = json.load(open("data/geo.json", encoding="utf-8"))
g.setdefault(PLACE, {"lat": -38.6353888, "lon": 146.6736364, "approx": False, "q": PLACE})
json.dump(g, open("data/geo.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

d = json.load(open("data/tree.json", encoding="utf-8"))
p = d["people"][W]
for e in p["events"]:
    if e["type"] == "BURI":
        e["place"] = PLACE
        e["note"] = ("Find a Grave memorial 199436510: C.E. private section 1. The stone reads \u201cIn sacred "
                     "memory of William Edward, beloved son of the late James Daniel, Kilkenny, Ireland, who "
                     "died on the 26th July 1898, aged 34 years. Thy will be done.\u201d")
json.dump(d, open("data/tree.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))
r = R[W]
OLD = ("The memorial page itself could not be opened from here, so the cemetery's full name, "
       "the wording on the stone and any photograph on it have still to be read.")
NEW = ("The memorial was read on 2 January 2027. He lies in Alberton Cemetery, in the private Church of "
       "Ireland section 1, and the stone reads: \u201cIn sacred memory of William Edward, beloved son of the "
       "late James Daniel, Kilkenny, Ireland, who died on the 26th July 1898, aged 34 years. Thy will be "
       "done.\u201d The stone is worth more than its words: it names his father and the county he came from, "
       "and it was cut after James had died in 1893, so someone in Gippsland still knew where the family "
       "belonged. Its age makes him born in 1863 or 1864, a year adrift of the birth of 10 January 1863 that "
       "the family notes give; a stone's age is often a year out, and the earlier date is the better of the "
       "two. Four photographs of the grave are on the memorial, taken by its contributors, and the memorial "
       "itself was made by yvonne in May 2019.")
if OLD in r["bio"]:
    r["bio"] = r["bio"].replace(OLD, NEW)
for old, new in [
    ("Read the Find a Grave memorial for the cemetery's name, the inscription and any photograph, and for the "
     "other Daniels buried beside him. Find a Grave turns this browser away, so it needs opening by hand.",
     "Look at the other Daniel graves in Alberton Cemetery: he was the first of his family there, and whoever "
     "raised the stone to him may lie close by."),
]:
    r["checks"] = [new if c == old else c for c in r["checks"]]
json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
