"""John sent the Find a Grave memorial for William Edward Daniel (1863-1898) on 2 January 2027.
He was already on the tree as a son of James Daniel and Anne Boyle. The memorial is added as a
record and his burial at Alberton is now an event. Run once from the repo root."""
import json

W = "I262553836720"
MEM = ("Find a Grave memorial 199436510: William Edward Daniel, Alberton, Victoria "
       "(the link John sent, 2 January 2027)")
URL = "https://www.findagrave.com/memorial/199436510/william-edward-daniel"

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))
r = R[W]

PARA = ("John sent the Find a Grave memorial for him in January 2027. It is memorial 199436510, at Alberton, "
        "and it matches what the Australian records already gave: the death at Alberton on 26 July 1898 and "
        "the grave there. The memorial page itself could not be opened from here, so the cemetery's full name, "
        "the wording on the stone and any photograph on it have still to be read.")
if PARA not in r["bio"]:
    r["bio"] = r["bio"].rstrip() + "\n\n" + PARA
if not any(x.get("label") == MEM for x in r["records"]):
    r["records"].append({"label": MEM, "url": URL})
for c in [
    "Read the Find a Grave memorial for the cemetery's name, the inscription and any photograph, and for the "
    "other Daniels buried beside him. Find a Grave turns this browser away, so it needs opening by hand.",
    "He died at thirty-five, unmarried so far as the tree knows, and left a will proved in Victoria in October "
    "1898. The probate file would say what he was doing in Gippsland and who got his estate.",
]:
    if c not in r["checks"]:
        r["checks"].append(c)
json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

T = "data/tree.json"
d = json.load(open(T, encoding="utf-8"))
p = d["people"][W]
NOTE = ("Find a Grave memorial 199436510, and the gravestone photograph index; the cemetery's full name has "
        "still to be read from the memorial")
if not any(e["type"] == "BURI" for e in p["events"]):
    p["events"].append({"type": "BURI", "label": "Burial", "date": "", "sort": None,
                        "place": "Alberton, Victoria, Australia", "note": NOTE})
json.dump(d, open(T, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
