"""The two Ancestry hints John asked to be followed up, 2 January 2027:
 - Ireland, Encumbered Estates 1850-1885: Thomas P Kickham, Killaghy, 1857. It is a Landed Estates
   Court rental of the estate of Alexander F. Kickham, Mullinahone.
 - Ireland, Catholic Parish Registers: the baptism of Charles J. Kickham, 5 May 1828, at Cashel.
Both accepted on Ancestry the same day. Run once from the repo root."""
import json
from PIL import Image

TH = "I262557482029"    # Thomas P. Kickham of Clonagoose, 1800-1876
NOV = "I262557483291"   # Charles J. Kickham, 1828-1882
ALEX = "I262557483287"  # Alexander Kickham, 1834-1884, the novelist's brother

RENTAL = ("Landed Estates Court rental and particulars of sale, 1858: the estate of Alexander F. Kickham, "
          "Mullinahone (Ireland, Encumbered Estates, 1850-1885, from the Landed Estate Records at the "
          "National Archives of Ireland)")
U_RENTAL = "https://www.ancestry.com.au/search/collections/61939/records/244952"
BAPT = ("Baptism of Charles Kickham, 5 May 1828, Cashel: Catholic parish register, National Library of "
        "Ireland microfilm 02501/02, image 181 (Ireland, Catholic Parish Registers, 1655-1915)")
U_BAPT = "https://www.ancestry.com.au/imageviewer/collections/61039/images/02501_02_0181"

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))

# ---- Thomas P. Kickham -------------------------------------------------------------------
r = R[TH]
P1 = (
    "The Encumbered Estates hint, followed up in January 2027, turned out to be a Landed Estates Court "
    "rental. In 1858 the court put up for sale, in one lot before Judge Flanagan at Inns' Quay, the estate "
    "of Alexander F. Kickham, on the petition of John Thomas Hinds: four fee-farm rents issuing out of "
    "houses in Killaghy Street and Fethard Street, Mullinahone, together with part of the lands of Killaghy. "
    "Lot 8 of the rental is \u201cThomas P. Kickham, rep. of Mr. Meagher\u201d, paying \u00a35 a year, on 1 May and 1 "
    "November, for a house and premises of sixteen perches in Killaghy Street, held under a fee-farm grant "
    "of 20 November 1857 from the Rev. James Wm. Despard to John Meagher. The grant reserved the mines and "
    "minerals and barred underletting or building without the lessor's consent.\n\n"
    "It does not answer who seized his cattle in 1850. That was Mr Drought, a receiver under the Court of "
    "Chancery, on the lands of Clonagoose; this is a house in the village. What it does show is the family "
    "holding village property, which is what the 1982 lecture was counting when it gave the Kickhams "
    "buildings in Mullinahone worth \u00a377 of the village's \u00a3410."
)
if P1 not in r["bio"]:
    r["bio"] = r["bio"].rstrip() + "\n\n" + P1
if not any(x["label"] == RENTAL for x in r["records"]):
    r["records"].append({"label": RENTAL, "url": U_RENTAL})
for c in [
    "The Killaghy Street house is taken to be his, and the hint was accepted on Ancestry on that footing, "
    "but the novelist's brother was a Thomas P. Kickham too. He was twenty-one in 1857, and a man described "
    "as another's representative is more likely the elder of the two. Probable, not certain.",
    "Who was Alexander F. Kickham, whose estate was sold in 1858, and how did a Kickham come to own "
    "fee-farm rents out of his neighbours' houses? The novelist's brother Alexander (1834-1884) is the only "
    "Alexander on this tree. The court's own papers, and the deeds behind the four rents, would say.",
]:
    if c not in r["checks"]:
        r["checks"].append(c)

# ---- Charles J. Kickham ------------------------------------------------------------------
rn = R[NOV]
P2 = (
    "His baptism is now on the page. The register of Cashel, copied from Father Patrick Murphy's book, has "
    "under 5 May 1828: \u201cCharles of John Kickham, Cashel, & Anne Mahoney. Spons: Patrick Mahony & Anne "
    "Mahony\u201d, the sponsors being his mother's people. That is four days before 9 May 1828, the birth date "
    "the family and his biographers give, so one of the two is out; a baptism four days after a birth is "
    "ordinary, a baptism four days before it is not."
)
if P2 not in rn["bio"]:
    rn["bio"] = rn["bio"].rstrip() + "\n\n" + P2
if not any(x["label"] == BAPT for x in rn["records"]):
    rn["records"].append({"label": BAPT, "url": U_BAPT})
c = ("The baptism of 5 May 1828 and the birth of 9 May 1828 cannot both be right. The register is the older "
     "and better witness, so the birth date probably needs moving; Normoyle and the Kickham biographies "
     "would show where 9 May came from.")
if c not in rn["checks"]:
    rn["checks"].append(c)

# ---- Alexander Kickham -------------------------------------------------------------------
R.setdefault(ALEX, {"bio": "", "records": [], "checks": [], "refs": [], "searched": []})
ra = R[ALEX]
P3 = ("Alexander Kickham was born at Mullinahone in 1834, a son of John Kickham and Anne Teresa Mahony and a "
      "younger brother of Charles J. Kickham the novelist. He died at New Ross, Co. Wexford, on 3 May 1884.\n\n"
      "In 1858 the Landed Estates Court sold the estate of an Alexander F. Kickham: four fee-farm rents out "
      "of houses in Killaghy Street and Fethard Street, Mullinahone, with part of the lands of Killaghy. "
      "He is the only Alexander Kickham on this tree, and he would have been twenty-four, which is young to "
      "be selling an estate. Whether the two are the same man is an open question.")
if P3 not in ra["bio"]:
    ra["bio"] = (ra["bio"].rstrip() + "\n\n" + P3).strip()
if not any(x["label"] == RENTAL for x in ra["records"]):
    ra["records"].append({"label": RENTAL + " (the owner's name; the identification is untested)", "url": U_RENTAL})
for c in ["Was the Alexander F. Kickham whose estate was sold in 1858 this man? The rental's own papers, and "
          "the four deeds it recites, would settle it.",
          "Nothing else of his life is here: his work, his family and why he was at New Ross are all to be found."]:
    if c not in ra["checks"]:
        ra["checks"].append(c)

json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- tree.json ---------------------------------------------------------------------------
T = "data/tree.json"
d = json.load(open(T, encoding="utf-8"))
p = d["people"][TH]
NOTE = ("Landed Estates Court rental of 1858, lot 8: 'Thomas P. Kickham, rep. of Mr. Meagher', a house and "
        "premises of 16 perches at \u00a35 a year, under a fee-farm grant of 20 Nov 1857 from the Rev. James Wm. "
        "Despard to John Meagher")
if not any(e.get("note") == NOTE for e in p["events"]):
    p["events"].append({"type": "RESI", "label": "Residence", "date": "1857", "sort": [1857, 0, 0],
                        "place": "Killaghy Street, Mullinahone, Tipperary, Ireland", "note": NOTE})
n = d["people"][NOV]
NOTE2 = ("Cashel register, copied from Father Patrick Murphy's book: 'Charles of John Kickham, Cashel, & Anne "
         "Mahoney. Spons: Patrick Mahony & Anne Mahony'. Four days before the birth date of 9 May 1828 that "
         "the family gives")
if not any(e["type"] == "BAPM" for e in n["events"]):
    n["events"].append({"type": "BAPM", "label": "Baptism", "date": "5 May 1828", "sort": [1828, 5, 5],
                        "place": "Cashel, Tipperary, Ireland", "note": NOTE2})
json.dump(d, open(T, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- evidence.json -----------------------------------------------------------------------
E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
ITEMS = [
    dict(n="kickham-killaghy-rental-1858-title", who=TH,
         title="Landed Estates Court: the sale of Alexander F. Kickham's Mullinahone rents, 1858",
         date="1858", year=1858, place="Mullinahone, Tipperary, Ireland",
         desc="'In the Landed Estates Court, Ireland. COUNTY OF TIPPERARY. In the Matter of the Estate of "
              "ALEXANDER F. KICKHAM, Owner; Exparte - JOHN THOMAS HINDS, Petitioner. Rental and Particulars "
              "of Sale of a Fee-farm Rent of \u00a35 ... out of the House and Grounds formerly in the possession "
              "of Benjamin Wright ... in Killaghy Street, Mullinahone ... a Fee-farm Rent of \u00a35 10s. 0d. "
              "created by Indenture dated the 1st day of September, 1857 ... a Fee-farm Rent of \u00a35, created "
              "by Indenture, dated the 20th day of November, 1857 ... And a Fee-farm Rent of \u00a35 10s. 0d., "
              "created by Indenture, dated the 17th October, 1855, issuing out of Houses and Gardens in the "
              "possession of John Kickham ... in Fethard Street, Mullinahone ... Part of the Lands of "
              "Killaghy ... TO BE SOLD BY AUCTION, IN ONE LOT, BEFORE THE RIGHT HONORABLE JUDGE FLANAGAN, "
              "AT HIS COURT, AT THE LANDED ESTATES COURT, INNS'-QUAY, IN THE CITY OF DUBLIN.'",
         via=RENTAL + ". Read on Ancestry, 2 January 2027.", url=U_RENTAL),
    dict(n="kickham-killaghy-rental-1858-lot8", who=TH,
         title="Thomas P. Kickham's house in Killaghy Street, in the 1858 rental",
         date="1857", year=1858, place="Killaghy Street, Mullinahone, Tipperary, Ireland",
         desc="Lot 8: 'Thomas P. Kickham, rep. of Mr. Meagher', gale days 1st May and 1st November, yearly "
              "rent \u00a35, quantity 0a 0r 16p. 'Fee-farm Grant, dated the 20th November, 1857, made between "
              "the Rev. James Wm. Despard of the one part, and John Meagher of the other part. It demises "
              "all that and those the houses and premises, situate in Killaghy-street, Mullinahone, "
              "containing in front to said street 51 feet, in the rere 36 feet, and from front to rere 105 "
              "feet 6 inches, in the barony of Slieveardagh and county of Tipperary, as described on map "
              "annexed ...' Observations: 'This lease reserves mines and minerals, and contains a covenant "
              "by the lessee not to underlet or assign nor to erect any dwelling-house thereon, without the "
              "consent of the lessor.'",
         via=RENTAL + ". Read on Ancestry, 2 January 2027.", url=U_RENTAL),
    dict(n="kickham-charles-baptism-1828", who=NOV,
         title="Baptism of Charles Kickham, 5 May 1828",
         date="5 May 1828", year=1828, place="Cashel, Tipperary, Ireland",
         desc="'1828. Copied from the Rev. Patrick Murphy's Register ... 5th: Charles of John Kickham, "
              "Cashel, & Anne Mahoney. Spons: Patrick Mahony & Anne Mahony.' The entries above it are for "
              "Ellen Ryan on 4 May and Anne Usher on the 5th.",
         via=BAPT + ". Read on Ancestry, 2 January 2027.", url=U_BAPT),
]
have = {x["id"] for x in ev}
for it in ITEMS:
    i = "ev-" + it["n"]
    if i in have:
        continue
    im = Image.open(f"media/evidence/{it['n']}.jpg")
    ev.append({"id": i, "file": f"media/evidence/{it['n']}.jpg",
               "thumb": f"media/evidence/thumb/{it['n']}.jpg",
               "title": it["title"], "cat": "record", "date": it["date"], "place": it["place"],
               "desc": it["desc"], "year": it["year"], "people": [it["who"]], "prim": [],
               "w": im.size[0], "h": im.size[1], "url": it["url"], "via": it["via"]})
json.dump(ev, open(E, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
