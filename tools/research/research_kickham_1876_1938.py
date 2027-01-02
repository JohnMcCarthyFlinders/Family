"""Two more cuttings from John, 2 January 2027, both past the site's 70-year rule so the images are kept:
 - The Nation, 11 March 1876, page 11: the Mullinahone deputation at Kilmoganny, headed by Thomas Kickham,
   brother of Charles J. Kickham.
 - Irish Press, 19 March 1938, page 9: the death of Rev. Thomas Kickham C.M., a kinsman of the novelist.
Run once from the repo root."""
import json
from PIL import Image

DOVEY = "I262557483289"   # Thomas P. 'The Dovey' Kickham, 1836-1895, the novelist's brother
NOV = "I262557483291"     # Charles J. Kickham, 1828-1882
UNCLE = "I262557482029"   # Thomas P. Kickham of Clonagoose, 1800-1876

N1876 = "The Nation, 11 March 1876, page 11 (Irish News Archive)"
U1876 = "https://irishnewsarchive.com/?a=d&d=NAT18760311.1.11"
P1938 = "Irish Press, 19 March 1938, page 9 (Irish News Archive)"
U1938 = "https://irishnewsarchive.com/?a=d&d=IPR19380319.1.9"

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))

R.setdefault(DOVEY, {"bio": "", "records": [], "checks": [], "refs": [], "searched": []})
r = R[DOVEY]
BIO = (
    "Thomas P. Kickham, known in the family as 'The Dovey', was born at Mullinahone on 21 April 1836, a son "
    "of John Kickham and Anne Teresa Mahony, and a younger brother of Charles J. Kickham the novelist. He "
    "died at Clonagoose on 13 March 1895.\n\n"
    "The Nation of 11 March 1876 shows him in public life. At a meeting at Kilmoganny, Co. Kilkenny, where a "
    "platform had been put up beside the chapel and the local band met the visitors outside the village, the "
    "deputations arrived shortly before one o'clock: one from Carrick headed by Mr P. Quirk, solicitor, and "
    "then, in the paper's words, 'another deputation from Mullinahone, at whose head was none other than Mr. "
    "Thomas Kickham, brother to the popular and well-beloved patriot and writer\u2014Charles J. Kickham'. The "
    "part of the report John sent does not say what the meeting was called for.\n\n"
    "He is not the Thomas Kickham of Clonagoose whose cattle were seized for rent in 1850: that was his "
    "uncle, born about 1800, who died on 23 March 1876, twelve days after this meeting."
)
if BIO not in r["bio"]:
    r["bio"] = (r["bio"].rstrip() + "\n\n" + BIO).strip()
if not any(x["label"] == N1876 for x in r["records"]):
    r["records"].append({"label": N1876 + ": the Mullinahone deputation at Kilmoganny", "url": U1876})
for c in ["What the Kilmoganny meeting of March 1876 was for is not in the part of the report supplied. The "
          "rest of the column, and the Kilkenny papers of that week, would say.",
          "Nothing else of his life is on this page: his marriage, his family and his holding at Clonagoose "
          "are all still to be found."]:
    if c not in r["checks"]:
        r["checks"].append(c)

ru = R[UNCLE]
C = ("The Thomas Kickham who headed the Mullinahone deputation at Kilmoganny on 11 March 1876 was the "
     "novelist's brother, not this man: The Nation names him as Charles J. Kickham's brother, and this Thomas "
     "died twelve days later, on 23 March 1876.")
if C not in ru["checks"]:
    ru["checks"].append(C)

rn = R[NOV]
P = ("Two later cuttings keep his name in the papers. The Nation of 11 March 1876 reported his brother Thomas "
     "heading the Mullinahone deputation to a meeting at Kilmoganny, and the Irish Press of 19 March 1938 "
     "announced the death in a Dublin nursing home of Rev. Thomas Kickham C.M., a native of Mullinahone and "
     "'a kinsman of Charles Kickham, the patriot author of Knocknagow'. The priest was formerly superior at "
     "St Peter's, Phibsborough; he studied at Mount Melleray and All Hallows, entered the Vincentian novitiate "
     "at St Joseph's, Blackrock, in 1892, was ordained in 1896, and gave missions and retreats in Lanark, "
     "Sheffield, Cork and Dublin. How he was related is not stated, and he is not on this tree.")
if P not in rn["bio"]:
    rn["bio"] = rn["bio"].rstrip() + "\n\n" + P
for x in ({"label": N1876 + ": his brother Thomas at Kilmoganny", "url": U1876},
          {"label": P1938 + ": death of Rev. Thomas Kickham C.M., a kinsman", "url": U1938}):
    if not any(y["label"] == x["label"] for y in rn["records"]):
        rn["records"].append(x)
c = ("Rev. Thomas Kickham C.M. (died 1938) is called a kinsman but not placed. He was a native of Mullinahone "
     "and entered the novitiate in 1892, so he was probably born in the early 1870s: the Mullinahone baptisms "
     "of those years, and the Vincentian records, would name his parents.")
if c not in rn["checks"]:
    rn["checks"].append(c)

json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
ITEMS = [
    dict(n="kickham-kilmoganny-deputation-1876", who=DOVEY,
         title="The Mullinahone deputation at Kilmoganny, headed by Thomas Kickham, 1876",
         date="Mar 1876", year=1876, place="Kilmoganny, Kilkenny, Ireland",
         desc="'Shortly before one o'clock a deputation headed by Mr. P. Quirk, solicitor, arrived from "
              "Carrick, and immediately after another deputation from Mullinahone, at whose head was none "
              "other than Mr. Thomas Kickham, brother to the popular and well-beloved patriot and writer"
              "\u2014Charles J. Kickham, the history of whose life endears him to the hearts ...' The paper's "
              "own words settle which Thomas Kickham this is.",
         via=N1876 + ". Link supplied by John, 2 January 2027.", url=U1876),
    dict(n="kickham-rev-thomas-1938", who=NOV,
         title="Death of Rev. Thomas Kickham C.M., a kinsman of the novelist, 1938",
         date="19 Mar 1938", year=1938, place="Dublin, Ireland",
         desc="'KINSMAN OF FAMOUS PATRIOT AND AUTHOR. The death has occurred in a Dublin nursing home of Rev. "
              "Thomas Kickham, C.M., formerly superior at St. Peter's, Phibsborough, Dublin ... A native of "
              "Mullinahone, Co. Tipperary, he was a kinsman of Charles Kickham, the patriot author of "
              "\u201cKnocknagow\u201d ... Mount Melleray Seminary and All Hallows College, entering the "
              "Vincentian Order Novitiate in 1892, St. Joseph's, Blackrock. He was ordained in 1896 ... "
              "successively in Lanark, Sheffield, Cork and Dublin.' With his photograph. How he was related is "
              "not stated, and he is not on this tree; the cutting is kept on Charles's page because it is "
              "Charles the notice names.",
         via=P1938 + ". Link supplied by John, 2 January 2027.", url=U1938),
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
