"""Scans from the PDF of John's register 'Rice and Tierney, Register 06' (sent 2 Jan 2027):
four captures for Richard Rice's entry, and the readings they settle. Run once from the repo root."""
import json
from PIL import Image
P = "IRICERICHARD1770"
F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))
r = R[P]
OLD = ("The deed scans in the PDF that goes with John's register (pages 25 to 29) have not reached the site. "
       "The FamilySearch images are shown instead.")
NEW = ("John sent the PDF of his register on 2 January 2027. Its scans of Shelly's pages, the Maxtown land index "
       "and the 1780 lease are now on this page; the 1742 and 1758 leases are shown from FamilySearch. Nothing in "
       "the scans changes the findings or the conflict over the two Margarets. Two readings corrected from them: "
       "the 1780 memorial is no. 224643 (the next entry is 224644), not 224673, and its rent for the first nine "
       "years appears to read forty-five pounds, not forty-four, the same as the later rent in the 1758 lease. "
       "The 1780 memorial names no lives or relatives.")
r["checks"] = [NEW if c == OLD else c for c in r["checks"]]
if NEW not in r["checks"]:
    r["checks"].append(NEW)
for x in r["records"]:
    if x["label"].startswith("Lease of Maxtown and Corbally by Rev. Hamilton Cuffe"):
        x["label"] = ("Lease of Maxtown and Corbally by Rev. Hamilton Cuffe to Daniel Tearney, farmer, 26 July 1780 "
                      "(registered 27 July 1780): book 336, pages 232-3, memorial 224643 (film 008093702, images 124-125)")
json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
VIA = " From John's research register, 2 January 2027."
ITEMS = [
    dict(n="tearney-stone-shelly-1877", title="The Tearney gravestone in Callan, as printed by Thomas Shelly in the 1870s",
         date="1777", year=1777, place="Callan, Kilkenny, Ireland",
         desc="'Here lies the body of John Tearney of Westcourt, who parted this life, 14th March, aged 60 years. Also "
              "his children, Thomas, Mary, and Margaret Tearney. Erected by his wife, Margaret Tearney, and William "
              "Tearney, his son, A.D. 1777.' Shelly calls it 'the humble monument of the grand parents and maternal "
              "relations' of Edmund Rice, and says the slab was later moved to lie over the graves of the Rices of "
              "Westcourt. The stone itself does not name Edmund.",
         via="T. Shelly, 'Transcripts from the monuments in Callan church', Transactions of the Ossory Archaeological "
             "Society 1 (1874-79), pages 288-9." + VIA,
         url="https://sources.nli.ie/Record/PS_UR_090269"),
    dict(n="tearney-maxtown-land-index", title="Registry of Deeds land index, Maxtown: the three Tearney leases",
         date="", year=1780, place="Maxtown, Callan, Kilkenny, Ireland",
         desc="'Maxtown ... O'Brien to Tearny book 141 page 532 No. 98386. O'Brien to Tearney b. 213 p. 586 No. 143420. "
              "Cuffe to Tearney b. 336 p. 232 No. 2246[?]3 ...' (the memorial itself reads 224643), followed by Lord Desart to Cuffe and Cuff to Davis. "
              "The index led to the 1742, 1758 and 1780 leases on this page.",
         via="Registry of Deeds, county land index, Kilkenny 1739-1810 (FamilySearch film 008076911, Maxtown section, "
             "about images 113-120)." + VIA,
         url="https://familysearch.org/search/film/008076911?cat=185720&i=112"),
    dict(n="tearney-maxtown-lease-1780-p232", title="Lease of Maxtown and Corbally to Daniel Tearney, farmer, 1780",
         date="26 Jul 1780", year=1780, place="Maxtown, Callan, Kilkenny, Ireland",
         desc="'No. 224643 ... A Memorial of an Indented Deed of Lease bearing date the Twenty sixth day of July one "
              "thousand seven hundred and eighty and made between the Honble and Revd Hamilton Cuffe of the County of "
              "Meath of the one part and Daniel Tearney of Maxtown in the County of Kilkenny farmer of the other part ... "
              "All that and those the Town and Lands of Maxtown and Corbally together with the Lott of ground formerly "
              "held by Edmund Cox and Thomas Grace which said Lands and premises are now in the possession of the said "
              "Daniel Tearney ... for the Term of one hundred years provided the lives mentioned in said lease or any of "
              "them shall so long live at the yearly rent of forty five [?] pounds Sterling for the first nine years ... "
              "and for the remainder ... Eighteen Shillings for each and every acre ...' Registered 27 July 1780.",
         via="Registry of Deeds, book 336, page 232, memorial 224643 (FamilySearch film 008093702, image 124)." + VIA,
         url="https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSJW-P9MC-M"),
    dict(n="tearney-maxtown-lease-1780-p233", title="Lease of Maxtown to Daniel Tearney, 1780: execution",
         date="27 Jul 1780", year=1780, place="Maxtown, Callan, Kilkenny, Ireland",
         desc="'... Daniel Tearney (seal). Signed and sealed in the presence of us John Smith, James Smyth ... he saw the "
              "said Deed and Memorial duly executed by the above named Daniel Tearney ...' James Smyth, a Dublin "
              "attorney, swore to it on 27 July 1780. No lives or relatives are named.",
         via="Registry of Deeds, book 336, page 233, memorial 224643 (FamilySearch film 008093702, image 125)." + VIA,
         url="https://www.familysearch.org/search/film/008093702?cat=185720&i=124"),
]
have = {x["id"] for x in ev}
for it in ITEMS:
    i = "ev-" + it["n"]
    if i in have:
        continue
    im = Image.open(f"media/evidence/{it['n']}.jpg")
    ev.append({"id": i, "file": f"media/evidence/{it['n']}.jpg", "thumb": f"media/evidence/thumb/{it['n']}.jpg",
               "title": it["title"], "cat": "record", "date": it["date"], "place": it["place"], "desc": it["desc"],
               "year": it["year"], "people": [P], "prim": [], "w": im.size[0], "h": im.size[1],
               "url": it["url"], "via": it["via"]})
json.dump(ev, open(E, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
