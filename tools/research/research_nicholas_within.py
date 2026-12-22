#!/usr/bin/env python3
"""Josias Kennington's children, St Nicholas Within, Dublin (23 Dec 2026). Safe to run again."""
import json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
load = lambda n: json.load(open(os.path.join(D, "data", n)))
def dump(o, n): json.dump(o, open(os.path.join(D, "data", n), "w"), indent=1, ensure_ascii=False)
J = "I262558356155"; U = "https://www.irishgenealogy.ie/files/church/nicholaswithin-japmd11-bur-%s.pdf"
C = [("nicholas-within-burials-1689", "14", "7 Oct 1689", "Burials at St Nicholas Within, Dublin: Theobald and Deborah Kennington, 1689-90", "Theobald on 7 October 1689 and Deborah on 15 February following, children of the Rev. Josias Kennington. Found by John McCarthy.", [J, "IKENTHEOBALD1689", "IKENDEBORAH1690"]),
 ("nicholas-within-burials-1690", "15", "30 Jul 1690", "Burial at St Nicholas Within, Dublin: Jane Kennington, 30 July 1690", "The first of two daughters called Jane.", [J, "IKENJANE1690"]),
 ("nicholas-within-burials-1692", "16", "12 Jun 1692", "Burials at St Nicholas Within, Dublin: Jane and Thomas Kennington, 1692-94", "The second Jane on 12 June 1692 and Thomas on 21 January 1693/4.", [J, "IKENJANE1692", "IKENTHOMAS1694"])]
N = ("nicholas-without-marriage-1700", "Marriage by 'Mr Isaac Kennington, minister', Dublin, April 1700", "Captain Charles Monck and Madam Deborah Godfrey, St Nicholas Without. The minister may be Josias, with his name misread. Found by John McCarthy.", "https://archive.org/details/registerofstnich00dubl")
B = {J: """**Five small graves in Dublin.** The register of St Nicholas Within, beside Christ Church, shows that Josias was living in Dublin through the Williamite war, and what those years cost him.
- Theobald was buried on 7 October 1689.
- Deborah was buried on 15 February 1690.
- Jane was buried on 30 July 1690, four weeks after the Battle of the Boyne.
- A second Jane was buried on 12 June 1692.
- Thomas was buried on 21 January 1694.

All five were buried inside the church, not in the yard. Between those losses a daughter, Catherine, was born on 13 March 1691, 'between 4 and 5 in ye morning', and baptised a week later. She is not among the burials up to 1699.

A Mrs Jane Kennington was buried in the same church on 17 March 1712. She was probably Josias's wife, as two of his daughters were called Jane, but no record says so. In May 1694 he was appointed to new parishes in Kerry.

**A Dublin wedding in 1700?** In April 1700 Captain Charles Monck and Madam Deborah Godfrey were married in Dublin by "Mr Isaac Kennington, minister". No Isaac Kennington is otherwise known. A Deborah was the wife of William Godfrey of Bushfield, the big house in Josias's own Kerry parish. If this bride was William's widow, the minister was probably Josias, with his name misread. That is likely but not proved.""",
 "I262558352597": """**Was he a son of Josias?** Josias was in Dublin when Ralph was born, burying five children there between 1689 and 1694. Ralph's age at death puts his birth between late 1689 and late 1690. Josias's daughter Catherine was born on 13 March 1691, so Ralph would fit as her brother if he was born by about May 1690. He is not among the baptisms at Josias's Dublin church, but nor are Catherine's other brothers and sisters. So it is possible, and still not proved."""}
if __name__ == "__main__":
    E = load("evidence.json"); have = {x["id"] for x in E}; P = load("tree.json")["people"]; X = load("research.json"); Q = X.get("people", X)
    for n, k, date, title, desc, who in C:
        for w in who: assert w in P, w
        if "ev-" + n not in have:
            f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
            E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": title, "cat": "record", "date": date, "place": "St Nicholas Within, Dublin, Ireland", "desc": desc, "year": int(date[-4:]), "people": who, "prim": [], "w": w, "h": h, "url": U % k, "via": "Printed register, irishgenealogy.ie (read 23 Dec 2026)"})
        for p in who:
            r = Q.setdefault(p, {"bio": "", "records": [], "checks": []}); r.setdefault("records", [])
            if not any(x.get("url") == U % k for x in r["records"]): r["records"].append({"label": title, "url": U % k})
    n, t, ds, u = N
    if "ev-" + n not in have:
        f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
        E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": t, "cat": "record", "date": "Apr 1700", "place": "St Nicholas Without, Dublin, Ireland", "desc": ds, "year": 1700, "people": [J], "prim": [], "w": w, "h": h, "url": u, "via": "The Register of St Nicholas Without, Dublin (1912), p. 86, archive.org"})
    if not any(x.get("url") == u for x in Q[J]["records"]): Q[J]["records"].append({"label": t, "url": u})
    n = "catherine-kennington-baptism-1691"
    if "ev-" + n not in have:
        f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
        E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": "Baptism index entry: Catherine Kennington, St Nicholas Within, Dublin", "cat": "record", "date": "20 Mar 1691", "place": "St Nicholas Within, Dublin, Ireland", "desc": "Father 'Reverand Kennington'. Book 2, page 11, entry 30; record DU-CI-BA-155776. Found by John McCarthy.", "year": 1691, "people": ["IKENCATHERIN1690", J], "prim": [], "w": w, "h": h, "url": "https://www.irishgenealogy.ie/", "via": "irishgenealogy.ie church records"})
    BK = "https://www.familysearch.org/library/books/records/item/879027-the-parish-registers-of-st-nicholas-within-dublin-city-diocese-and-county-1671-1866"
    for n, t, date, y, ds, who in (
        ("catherine-kennington-1691-register", "Baptism of Catherine Kennington, St Nicholas Within, Dublin, 20 March 1691", "20 Mar 1691", 1691, "'Dau. of the Reverand Mr, born between 4 and 5 in ye morning of the 13th'. The last entry before April 1691.", ["IKENCATHERIN1690", J]),
        ("mrs-jane-kennington-burial-1712", "Burial of Mrs Jane Kennington, St Nicholas Within, Dublin, 17 March 1712", "17 Mar 1712", 1712, "Probably Josias's wife; not proved. The register gives the year as 1711, old style. Found by John McCarthy.", [J]),
        ("thomas-kennington-burial-1694-typed", "Burial of Thomas Kennington, January 1694: 'Mr Kennington's child ough to be hear'", "21 Jan 1694", 1694, "The clerk's note shows that Thomas's entry belonged under January. Found by John McCarthy.", ["IKENTHOMAS1694", J])):
        if "ev-" + n in have: continue
        f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
        E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": t, "cat": "record", "date": date, "place": "St Nicholas Within, Dublin, Ireland", "desc": ds, "year": y, "people": who, "prim": [], "w": w, "h": h, "url": BK, "via": "Typed register, FamilySearch digital library 879027"})
        for q in who:
            r = Q.setdefault(q, {"bio": "", "records": [], "checks": []}); r.setdefault("records", []).append({"label": t, "url": BK})
    for k, t in B.items():
        if t not in Q[k]["bio"]: Q[k]["bio"] = (Q[k]["bio"].strip() + "\n\n" + t).strip()
    dump(E, "evidence.json"); dump(X, "research.json")
