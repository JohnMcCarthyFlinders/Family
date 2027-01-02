"""The headstone photograph of William Edward Daniel at Alberton, sent by John on 2 January 2027 from the
Find a Grave memorial, with the wording corrected from the stone itself. Run once from the repo root."""
import json

W = "I262553836720"
INS = ("In sacred memory of William Edward, beloved son of the late James Daniel, Kilkenny, Ireland, who "
       "departed this life 26th July 1898, aged 34 years. \u201cThy will be done.\u201d")

E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
EID = "ev-daniel-william-edward-headstone-alberton"
if not any(x["id"] == EID for x in ev):
    ev.append({
        "id": EID,
        "file": "media/evidence/daniel-william-edward-headstone-alberton.jpg",
        "thumb": "media/evidence/thumb/daniel-william-edward-headstone-alberton.jpg",
        "title": "The headstone of William Edward Daniel, Alberton Cemetery",
        "cat": "grave",
        "date": "",
        "place": "Alberton Cemetery, Alberton, Wellington Shire, Victoria, Australia",
        "desc": (INS + " The last figure of the year is worn in the photograph and can be read as 1896, but "
                 "the death was registered in Victoria on 26 July 1898 and his will was proved that October."),
        "year": 1898,
        "people": [W],
        "prim": [W],
        "w": 250,
        "h": 375,
        "url": "https://www.findagrave.com/memorial/199436510/william-edward-daniel",
        "via": ("Photograph from Find a Grave memorial 199436510, Alberton Cemetery, taken by one of the "
                "memorial's contributors."),
    })
json.dump(ev, open(E, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

d = json.load(open("data/tree.json", encoding="utf-8"))
p = d["people"][W]
for e in p["events"]:
    if e["type"] == "BURI":
        e["note"] = "Find a Grave memorial 199436510: C.E. private section 1. The stone reads: \u201c" + INS[:-1].split("In sacred memory of ", 1)[1] + "\u201d"
        e["note"] = ("Find a Grave memorial 199436510, C.E. private section 1. The stone reads: \u201c" + INS + "\u201d")
json.dump(d, open("data/tree.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))
r = R[W]
r["bio"] = r["bio"].replace(
    "and the stone reads: \u201cIn sacred memory of William Edward, beloved son of the late James Daniel, "
    "Kilkenny, Ireland, who died on the 26th July 1898, aged 34 years. Thy will be done.\u201d",
    "and the stone reads: \u201c" + INS + "\u201d")
r["bio"] = r["bio"].replace(
    "Four photographs of the grave are on the memorial, taken by its contributors, and the memorial itself "
    "was made by yvonne in May 2019.",
    "John sent the photograph of the stone in January 2027. The last figure of the year is worn and can be "
    "read as 1896, but the Victorian registration and the probate both put his death in 1898.")
json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
