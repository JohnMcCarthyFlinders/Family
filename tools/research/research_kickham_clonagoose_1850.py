"""Two more cuttings from John, 2 January 2027:
 - The Nationalist & Munster Times, 17 April 1982: Dr William Nolan's lecture 'The Geography of
   Knocknagow' (inside the 70-year rule, so cited in the text, no image).
 - Cork Constitution, Saturday 27 July 1850, page 2, quoting the Clonmel Chronicle: 'Distress for
   rent, and rescue' at Clonagoose (out of copyright, so the cutting goes on Thomas Kickham's entry).
Run once from the repo root."""
import json
from PIL import Image

TH = "I262557482029"   # Thomas P. Kickham of Clonagoose, 1800-1876
ED = "I262557482024"   # Edmund Kickham of Coolquill, b. 1775
MI = "I262557482012"   # Michael Kickham, 1775-1850
NOV = "I262557483291"  # Charles J. Kickham the novelist

LECT = ("The Nationalist & Munster Times, 17 April 1982: report of Dr William Nolan's lecture 'The Geography "
        "of Knocknagow' to the Tipperary Association in Dublin (copy supplied by John, 2 January 2027)")
PAPER = ("Cork Constitution, Saturday 27 July 1850, page 2, quoting the Clonmel Chronicle of Wednesday: "
         "'Distress for rent, and rescue'")

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))

DATENOTE = ("The Chronicle's 'Friday, the 17th inst.' does not fit July 1850, when the 17th was a Wednesday; "
            "the Friday before its issue of Wednesday 24 July was the 19th.")

R.setdefault(TH, {"bio": "", "records": [], "checks": [], "refs": [], "searched": []})
r = R[TH]
BIO = (
    "Thomas Kickham farmed at Clonagoose, beside Mullinahone, Co. Tipperary, where he was born about 1800 "
    "and died on 23 March 1876. He was a son of Charles Joseph Kickham and Mary Clancy of Killusty, and so "
    "an uncle of Charles J. Kickham the novelist. In a lecture on the geography of Knocknagow, reported in "
    "The Nationalist of 17 April 1982, Dr William Nolan put the family in what he called the middle element "
    "of that society: Thomas held ninety-two acres at Clonagoose, an Edmund and a Michael Kickham held "
    "forty-five and thirty-nine acres in Kilvemnon, and Kickhams occupied or leased buildings in Mullinahone "
    "village valued at 77 pounds out of the village's 410.\n\n"
    "In the summer of 1850 his cattle were seized for rent. The Clonmel Chronicle, quoted in the Cork "
    "Constitution of 27 July, reported that Mr Drought, a receiver under the Court of Chancery, came to "
    "Clonagoose on a Friday and distrained eleven cows and two horses belonging to him. Thomas locked the "
    "gates of his farmyard, and the keepers could not get the cattle out to the pound. They swore "
    "informations, and Head Constable Williams and six men came, but the police went away at eight that "
    "evening with nothing, the people having gathered in numbers and put up barricades. Next morning Mr "
    "Drought came back with John Millet, J.P., broke the locks and recovered one cow. The crowd in the "
    "village pelted Millet and Drought with stones and dirt, threw a can of filthy water over the head "
    "constable, and beat the driver, Michael Hogan, who was left under the care of Dr Going of Mullinahone. "
    "The novelist was then twenty-two and living in the village. " + DATENOTE
)
if BIO not in r["bio"]:
    r["bio"] = (r["bio"].rstrip() + "\n\n" + BIO).strip()
for x in ({"label": PAPER, "url": ""}, {"label": LECT, "url": ""}):
    if not any(y["label"] == x["label"] for y in r["records"]):
        r["records"].append(x)
for c in [
    "The ninety-two acres at Clonagoose come from the 1982 lecture, not from a record on this page. "
    "Griffith's Valuation for Mullinahone would confirm the holding and name the immediate lessor.",
    "Whose receiver was Mr Drought? A Chancery receivership means the landlord's estate was in court, and "
    "the Chancery papers or the Landed Estates Court rentals would name the estate and the tenants.",
    "No record of the rent, the outcome or any prosecution after the rescue of July 1850 has been looked "
    "for. The Clonmel Chronicle itself, and the petty sessions, would carry it.",
]:
    if c not in r["checks"]:
        r["checks"].append(c)

# Edmund of Coolquill: the Kilvemnon holding, with the caution
re_ = R[ED]
P1 = ("A lecture on the geography of Knocknagow, reported in The Nationalist of 17 April 1982, counted an "
      "Edmund and a Michael Kickham holding forty-five and thirty-nine acres in Kilvemnon in the valuation "
      "of about 1850. Whether that Edmund is this one is not settled: he was born in 1775, had made the "
      "Coolquill farm over to his son Thomas in 1821, and would have been seventy-five. Kickhams of the same "
      "names were thick on the ground in the parish.")
if P1 not in re_["bio"]:
    re_["bio"] = re_["bio"].rstrip() + "\n\n" + P1
if not any(y["label"] == LECT for y in re_["records"]):
    re_["records"].append({"label": LECT, "url": ""})
c = ("Griffith's Valuation for Kilvemnon would say which Edmund Kickham held the forty-five acres, and "
     "whether he was this man or a namesake.")
if c not in re_["checks"]:
    re_["checks"].append(c)

R.setdefault(MI, {"bio": "", "records": [], "checks": [], "refs": [], "searched": []})
rm = R[MI]
BIOM = ("Michael Kickham was born at Kilvemnon, Mullinahone, about 1775, a son of Thomas Kickham and Mary "
        "Elliot, and died in 1850. A lecture reported in The Nationalist of 17 April 1982 counted a Michael "
        "Kickham holding thirty-nine acres in Kilvemnon in the valuation of about 1850, which may be him or a "
        "namesake; the same count gave an Edmund Kickham forty-five acres there.")
if BIOM not in rm["bio"]:
    rm["bio"] = (rm["bio"].rstrip() + "\n\n" + BIOM).strip()
if not any(y["label"] == LECT for y in rm["records"]):
    rm["records"].append({"label": LECT, "url": ""})
for c in ["Nothing on this page comes from a record. His baptism, his death in 1850 and the Kilvemnon holding "
          "are all still to be found: the Mullinahone register, the civil death register and Griffith's Valuation."]:
    if c not in rm["checks"]:
        rm["checks"].append(c)

# The novelist: what the lecture said about Knocknagow
rn = R[NOV]
P2 = ("Dr William Nolan, lecturing on the geography of Knocknagow in 1982, said there is no such place: the "
      "book is about a community rather than a townland, and its setting is all or part of the Catholic "
      "parish of Mullinahone, whatever the likeness between the name and the townland of Knickeenagow near "
      "Mocklershill, where he was born. Nolan called the book a masterly analysis of class in nineteenth "
      "century Ireland, and put the author's own family in the middle element of it: his uncle Thomas held "
      "ninety-two acres at Clonagoose, and Kickhams held village buildings in Mullinahone valued at 77 "
      "pounds out of 410.")
if P2 not in rn["bio"]:
    rn["bio"] = rn["bio"].rstrip() + "\n\n" + P2
if not any(y["label"] == LECT for y in rn["records"]):
    rn["records"].append({"label": LECT, "url": ""})

json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- tree.json: the seizure as an event on Thomas's page ---------------------------------
T = "data/tree.json"
d = json.load(open(T, encoding="utf-8"))
p = d["people"][TH]
NOTE = ("Eleven cows and two horses distrained for rent by Mr Drought, receiver under the Court of Chancery; "
        "the cattle were kept in and the seizure resisted. " + PAPER + ". " + DATENOTE)
if not any(e.get("note") == NOTE for e in p["events"]):
    p["events"].append({"type": "EVEN", "label": "Cattle seized for rent", "date": "Jul 1850",
                        "sort": [1850, 7, 0], "place": "Clonagoose, Mullinahone, Tipperary, Ireland",
                        "note": NOTE})
json.dump(d, open(T, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- evidence.json: the 1850 cutting ------------------------------------------------------
E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
NAME = "kickham-clonagoose-distress-1850"
if not any(x["id"] == "ev-" + NAME for x in ev):
    im = Image.open(f"media/evidence/{NAME}.jpg")
    ev.append({
        "id": "ev-" + NAME, "file": f"media/evidence/{NAME}.jpg",
        "thumb": f"media/evidence/thumb/{NAME}.jpg",
        "title": "Cattle seized for rent at Clonagoose, and the rescue, 1850",
        "cat": "record", "date": "Jul 1850", "place": "Clonagoose, Mullinahone, Tipperary, Ireland",
        "desc": "'DISTRESS FOR RENT, AND RESCUE. On Friday, the 17th inst., Mr. Drought, who is receiver under "
                "the Court of Chancery, proceeded to the lands of Clonagoose, near the village of Mullinahone, "
                "and distrained 11 cows and 2 horses, the property of one of the tenants (Thomas Kickham), who "
                "locked the gates of his farm yard, and prevented the keepers from driving the cattle to pound "
                "... the police returned at 8 o'clock, p.m., without the cattle being impounded, the people "
                "having assembled in great numbers, had barricades erected ... On Saturday morning, Mr. Drought "
                "procured the assistance of John Millet, Esq., J.P. ... broke the locks, but only succeeded in "
                "recovering one cow. The people assembled in the village, and pelted Messrs. Millet and Drought "
                "with stones and dirt; a can of filthy water was thrown on Head Constable Williams; the driver, "
                "Michael Hogan, was severely beaten, and is now under the care of Dr. Going, of Mullinahone.' "
                + DATENOTE,
        "year": 1850, "people": [TH], "prim": [],
        "w": im.size[0], "h": im.size[1], "url": "",
        "via": PAPER + ". Copy supplied by John, 2 January 2027.",
    })
json.dump(ev, open(E, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
