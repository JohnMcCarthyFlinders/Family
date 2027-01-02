"""Blessed Edmund Rice's mother's family (Tearney of Maxtown and Westcourt), from John's
research register 'Rice and Tierney, Register 06' (2 Jan 2027), checked against the deed
images on FamilySearch, Walsh (1966) and the Kilkenny Archaeological Society transcripts.
The Tearneys are not on John's line, so they go in Richard Rice's entry, not on the tree.
Run once from the repo root."""
import json
F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))
P = "IRICERICHARD1770"
r = R[P]

ANCHOR = "That Richard farmed at Killaloe, near Callan, and his wife was Bridget Egan."
ADD = ("\n\n**Edmund's mother's family, the Tearneys.** Edmund's mother Margaret was a widow, Mrs Murphy, "
       "with two daughters, Joan and Jane, when she married Robert Rice in 1757. An article of 1966 says "
       "she was a daughter of John Tierney of Maxtown, a townland in Callan parish. Leases in the Registry "
       "of Deeds show a John Tearny of Maxtown, farmer, renting part of Maxtown from Brien O'Brien from "
       "1742 at £41 a year. In 1758 O'Brien let the whole of Maxtown and Corbally, nearly 88 plantation "
       "acres, to John and Daniel Tearney together, and in 1780 a new landlord let the same land to Daniel "
       "alone for a hundred years. No lease says how Daniel was related to John. A gravestone in St Mary's "
       "churchyard, Callan, put up in 1777 by his widow Margaret and his son William, remembers John Tearney "
       "of Westcourt, who died on 14 March aged 60 (the year is not given), and his children Thomas, Mary "
       "and Margaret. A writer of the 1870s called it the grave of Edmund Rice's grandparents, so John of "
       "Maxtown and John of Westcourt were **probably** one man. An older Tearney stone, for Daniel (died "
       "1727, aged 87) and his wife Margaret, stands at Tullamaine, where Richard farmed two generations "
       "later.\n\nThese Tearneys were Edmund's mother's people. Even if Richard was Edmund's first cousin, "
       "as his family believed, he would share only the Rice grandparents with him, so the Tearneys are not "
       "in Richard's line. They are here as part of the story of the Rices of Westcourt.")
if "Edmund's mother's family, the Tearneys" not in r["bio"]:
    assert r["bio"].count(ANCHOR) == 1
    r["bio"] = r["bio"].replace(ANCHOR, ANCHOR + ADD)

RECS = [
    ("Lease of part of Maxtown by Brien O'Brien to John Tearny, farmer, 1742 (registered 22 April 1751): "
     "Registry of Deeds book 141, pages 532-3, memorial 98386 (FamilySearch film 007906142, image 581)",
     "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSH3-7SSP"),
    ("Lease of Maxtown and Corbally by Brien O'Brien to John and Daniel Tearney, farmers, 24 October 1758 "
     "(registered 24 July 1762): book 213, page 586, memorial 143420 (film 008088412, image 307)",
     "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSN1-19PY-X"),
    ("Lease of Maxtown and Corbally by Rev. Hamilton Cuffe to Daniel Tearney, farmer, 26 July 1780 "
     "(registered 27 July 1780): book 336, pages 231-3 (film 008093702, images 124-125)",
     "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSJW-P9MC-M"),
    ("F. R. Walsh, 'Edmund Ignatius Rice', Old Kilkenny Review (1966): his mother a daughter of John "
     "Tierney of Maxtown, widow of a Murphy, married Robert Rice in 1757",
     "https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2021/03/OKR1966-71-Dr-F-R-Walsh-Edmund-Ignatius-Rice.pdf"),
    ("St Mary's churchyard, Callan (Harte and Phelan, 1974): tomb 67, John Tearney of Westcourt; "
     "tomb 66, burial place of Edmund Rice's parents",
     "https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2019/03/callan-st-marys-graveyard-kas.pdf"),
    ("T. Shelly, 'Transcripts from the monuments in Callan church', Transactions of the Ossory "
     "Archaeological Society 1 (1874-79), pages 288-9: the Tearney stone of 1777",
     "https://sources.nli.ie/Record/PS_UR_090269"),
]
have = {x["label"] for x in r["records"]}
for label, url in RECS:
    if label not in have:
        r["records"].append({"label": label, "url": url})

CHECKS = [
    "Edmund Rice's mother's family, checked on 2 January 2027 against John's research register of the same "
    "date. Readings corrected from the deed images: the 1742 lease calls John Tearny a farmer, not a tanner; "
    "the 1742 and 1758 leases were both witnessed by Nicholas ('Nich:') Keogh, smith, of Callan, not Michael; "
    "and the 1742 witness from West Court is 'Wm. Kearny', also a farmer (his initial matches the K of Keogh, "
    "not the T of Tearny). The 1758 memorial is on image 307 of film 008088412, not 302.",
    "Still open on the Tearney side: the maiden name of John Tearney's wife Margaret, and how Daniel Tearney "
    "of Maxtown (1758, 1780) was related to John. Daniel stays off the tree until a record says. Next: a "
    "Maxtown or Westcourt settlement, will or assignment naming Daniel with John, William or Margaret.",
    "A conflict to test: Robert Rice's will (21 September 1787) names his wife Margaret, so Edmund's mother "
    "was alive in 1787. The Callan stone of 1777 names a daughter Margaret among the children buried with "
    "John Tearney. So either John had two daughters called Margaret, or the children's names were cut later, "
    "or the link between the stone and Edmund's family, which comes from Shelly in the 1870s, is wrong.",
    "The 'no. 375' that Keogh (2007) gives for Robert Rice's will is the number of Betham's abstract "
    "(vol. 60, no. 375, found 29 December 2026), not a Registry of Deeds memorial. The Desart leases of 1757 "
    "and 1759 (memorials 133315 and 133316) were read the same day: to Edmond Rice of Callan, farmer, and to "
    "Patrick Rice of Callan, skinner.",
    "Searched 2 January 2027, FamilySearch full text: +Tearney +Maxtown; +Maxtown +Kilkenny and +Tearney "
    "+Callan, 1700s: only the 1742 and 1758 leases came up. +Tearny +Kilkenny did not run (site busy). "
    "Lead not followed up: the 1858 administration of Johanna Rice, widow, late of Maxtown, granted to "
    "Stephen Tierney of Maxtown, shows Rices and Tierneys still side by side there.",
    "The deed scans in the PDF that goes with John's register (pages 25 to 29) have not reached the site. "
    "The FamilySearch images are shown instead.",
]
for c in CHECKS:
    if c not in r["checks"]:
        r["checks"].append(c)

json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# Record captures on Richard's page (hand-added; evidence.py keeps them)
E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
from PIL import Image
NEW = [
    dict(id="ev-tearney-maxtown-lease-1742-p532", name="tearney-maxtown-lease-1742-p532",
         title="Lease of Maxtown to John Tearny, farmer, 1742 (opening)", date="1742", year=1742,
         desc="'No. 98386 ... A Memorial of a Lease dated the [1st?] day of Novr 1742 Whereby Brien O'Brien of "
              "Corbally in the Co. of Clare Gent Did Demise & set unto John Tearny of Maxtown in the Co. of "
              "Kilkenny Farmer All that & those that part of Maxtown then in his possession As also that other "
              "part of Maxtown aforesaid then in the possession of Thos Murphy, Danl Doolin & Den[is] Doolin ...' "
              "Probably the John Tierney of Maxtown named as Edmund Rice's grandfather, Edmund's mother's father. "
              "Not an ancestor of Richard Rice.",
         via="Registry of Deeds, book 141, page 532, memorial 98386, registered 22 April 1751 (FamilySearch film 007906142, image 581)",
         url="https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSH3-7SSP"),
    dict(id="ev-tearney-maxtown-lease-1742-p533", name="tearney-maxtown-lease-1742-p533",
         title="Lease of Maxtown to John Tearny, 1742: rent and witnesses", date="1742", year=1742,
         desc="'... The said John Tearny paying the yearly rent of Forty one pounds Ster payable half yearly Which "
              "said Lease is Witnessed by Nichs Keogh of Callen in the Co. Kilkenny Black smith & Wm. Kearny of "
              "West Court in the sd Co. Farmer & this Memorial is Witnessed by the sd Nichs Keogh & Michl Argent "
              "of Dublin Gent. John Tearny (seal) ...' The same Nicholas Keogh witnessed the 1758 lease.",
         via="Registry of Deeds, book 141, page 533, memorial 98386 (FamilySearch film 007906142, image 581)",
         url="https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSH3-7SSP"),
    dict(id="ev-tearney-maxtown-lease-1758", name="tearney-maxtown-lease-1758",
         title="Lease of Maxtown and Corbally to John and Daniel Tearney, farmers, 1758", date="24 Oct 1758", year=1758,
         desc="'No. 143420 ... A Memorial of a Lease dated the Twenty fourth day of October one thousand seven hundred "
              "and fifty eight Whereby Brien O'Brien of Ennis in the County of Clare Gent Demised and Sett unto John "
              "Tearney and Daniel Tearny both of Maxtown in the County of Kilkenny farmers All that and those the "
              "Towns and Lands of Maxtown and Corbally together with the Lot of Ground formerly held by Emond Cox and "
              "Thomas Grace ... Eighty seven Acres three Roods and Sixteen perches plantation measure ... in the "
              "parish of Callan ... for the Term of Thirty one years at the yearly Rent of Forty one pounds Ster for "
              "the first Twelve years ... and ... Forty five pounds ... Witnessed by Nichs Keogh of Callen ... Smith "
              "...' Daniel signed the memorial. The lease does not say how John and Daniel were related.",
         via="Registry of Deeds, book 213, page 586, memorial 143420, registered 24 July 1762 (FamilySearch film 008088412, image 307)",
         url="https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSN1-19PY-X"),
]
have = {x["id"] for x in ev}
for n in NEW:
    if n["id"] in have:
        continue
    im = Image.open(f"media/evidence/{n['name']}.jpg")
    ev.append({"id": n["id"], "file": f"media/evidence/{n['name']}.jpg", "thumb": f"media/evidence/thumb/{n['name']}.jpg",
               "title": n["title"], "cat": "record", "date": n["date"], "place": "Maxtown, Callan, Kilkenny, Ireland",
               "desc": n["desc"], "year": n["year"], "people": [P], "prim": [], "w": im.size[0], "h": im.size[1],
               "url": n["url"], "via": n["via"]})
json.dump(ev, open(E, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
