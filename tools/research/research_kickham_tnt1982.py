"""John's cutting of 4 September 1982 (The Nationalist, page 9: Peggy Hickey, 'Off the Cuff:
Retracing the Maid of Anner'), read 2 January 2027. It is inside the site's 70-year rule for
newsprint, so the image is not added; the article is cited in the text.
Adds: Edmond Kickham's age at death and a named daughter; first entries for Mary Clancy and for
Charles J. Kickham the novelist. Run once from the repo root."""
import json

CITE = ("The Nationalist (Clonmel), 4 September 1982, page 9: Peggy Hickey, 'Off the Cuff: Retracing the "
        "Maid of Anner' (copy supplied by John, 2 January 2027)")

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))

# ---- Edmond Kickham of Tarsna (1836 - about 1926) ---------------------------------------
E = "IKICKHAMEDMOND1836"
r = R[E]
PARA = (
    "A feature in The Nationalist of 4 September 1982 adds two things about him, both from a granddaughter "
    "who remembered him. He lived to be ninety, which would put his death about 1926; and one of his "
    "daughters was Josephine, who married a Mullally. The same piece repeats that Margaret Maher's brother "
    "James was the Bishop of Port Augusta, which his own entry already rests on. The article is a memory "
    "taken down nearly sixty years after his death, so the age is a family account and not a record."
)
if PARA not in r["bio"]:
    r["bio"] = r["bio"].rstrip() + "\n\n" + PARA
if not any(x["label"].startswith("The Nationalist (Clonmel), 4 September 1982") for x in r["records"]):
    r["records"].append({"label": CITE, "url": ""})
for c in [
    "His death is not yet found. The 1982 article says he lived to ninety, so look in the civil death "
    "registers for Edmond or Edward Kickham, Callan or Killenaule district, about 1924 to 1928, and in "
    "The Nationalist for a notice.",
    "Josephine Kickham, the daughter named in 1982, and her marriage to a Mullally: her baptism at "
    "Ballingarry or Crohane after 1875 would put her with Laurence and Patrick. The other daughter married "
    "P. Dillon of Mullinahone.",
]:
    if c not in r["checks"]:
        r["checks"].append(c)

# ---- Margaret Maher ----------------------------------------------------------------------
M = "IMAHERMARGARET_CQ"
rm = R[M]
if not any(x["label"].startswith("The Nationalist (Clonmel), 4 September 1982") for x in rm["records"]):
    rm["records"].append({"label": CITE + ": names her as the wife of Edmond Kickham and the bishop as "
                                         "her daughter Josephine's uncle", "url": ""})

# ---- Mary Clancy of Killusty (1755 - 1819) ------------------------------------------------
C = "I262557482026"
if C not in R:
    R[C] = {
        "bio": (
            "Mary Clancy came from Killusty, in the parish of Kiltinan, Co. Tipperary, and married Charles "
            "Joseph Kickham of Mullinahone. Their grandson was Charles J. Kickham the novelist, who knew "
            "Killusty well and fished the Anner there.\n\n"
            "A feature in The Nationalist of 4 September 1982 walked the village and described what was left "
            "of the family's place: the ruins of the Clancy house, by then blended into a neighbouring farm's "
            "buildings, the orchard beside it, and the corn mill the family owned. The same piece says that a "
            "Richard Clancy, a cousin of the novelist, built a two-storey house in the village for his sister "
            "Anne, who married a Carew; their daughter Catherine Carew was the Maid of Anner. Anne Carew died "
            "on 12 November 1863, aged 53, and her daughter Johanna put up the stone in the churchyard at "
            "Killusty. How those Clancys stood to Mary is not worked out: a newspaper's 'first cousin' covers "
            "a good deal of ground."
        ),
        "records": [{"label": CITE, "url": ""}],
        "checks": [
            "Mary Clancy's own parents and the Killusty mill are not in any record on this page. The Kiltinan "
            "registers, Tithe Applotment and the Registry of Deeds for Killusty would place the Clancys.",
            "Her marriage to Charles Joseph Kickham, about 1785, has not been found in a register.",
        ],
        "refs": [], "searched": [],
    }

# ---- Charles J. Kickham the novelist (1828 - 1882) ----------------------------------------
N = "I262557483291"
if N not in R:
    R[N] = {
        "bio": (
            "Charles Joseph Kickham, the novelist and poet, was a first cousin three times removed of John's "
            "great-great-grandfather John Kickham of Castlejohn: both descend from Thomas Kickham of "
            "Kilvemnon. He is best known for Knocknagow and for the song 'She Lived Beside the Anner'. He was "
            "born at his grandparents' house at Mocklershill in 1828 and died at Blackrock, Co. Dublin, on 22 "
            "August 1882.\n\n"
            "His grandmother was Mary Clancy of Killusty, and he went there to fish the Anner. A feature in "
            "The Nationalist of 4 September 1982, written for the centenary of his death, gives the local "
            "account of the girl in the song: Catherine Carew of Killusty, the Maid of Anner, a cousin he "
            "admired and visited. Her family disliked a match between second cousins and sent her to America, "
            "and when he went to look for her in New York he was told at the bar where she worked that she had "
            "died. Michael Cavanagh, who met him in New York in 1864, was shown her photograph. The article "
            "also reports that the brothers and sisters in the song are the poet's invention."
        ),
        "records": [{"label": CITE, "url": ""}],
        "checks": [
            "The Maid of Anner account comes from a 1982 newspaper feature and from James Maher's article in "
            "the Irish Independent of 21 August 1953, which it quotes. Neither is a record, and the Carews are "
            "not on this tree.",
        ],
        "refs": [], "searched": [],
    }

json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# ---- tree.json: Edmond's death, from the 1982 account -------------------------------------
T = "data/tree.json"
d = json.load(open(T, encoding="utf-8"))
p = d["people"][E]
NOTE = ("About 1926: The Nationalist, 4 September 1982, page 9, quoting a granddaughter, says he lived to be "
        "ninety. A family account, not a record; his death has not been found")
if not any(e["type"] == "DEAT" for e in p["events"]):
    p["events"].append({"type": "DEAT", "label": "Death", "date": "abt 1926", "sort": [1926, 0, 0],
                        "place": None, "note": NOTE})
json.dump(d, open(T, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
