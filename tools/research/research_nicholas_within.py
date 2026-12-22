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

A Catherine Kennington was born in the parish on 13 March 1690, a month after Deborah's burial. She was very probably his as well, and she is not among the burials up to 1699. In May 1694 he was appointed to new parishes in Kerry.

**A Dublin wedding in 1700?** In April 1700 Captain Charles Monck and Madam Deborah Godfrey were married in Dublin by "Mr Isaac Kennington, minister". No Isaac Kennington is otherwise known. A Deborah was the wife of William Godfrey of Bushfield, the big house in Josias's own Kerry parish. If this bride was William's widow, the minister was probably Josias, with his name misread. That is likely but not proved.""",
 "I262558352597": """**Was he a son of Josias?** Josias was in Dublin when Ralph was born, burying five children there between 1689 and 1694. But the dates are awkward. Ralph's age at death puts his birth between late 1689 and late 1690, and a Catherine who was probably Josias's daughter was born on 13 March 1690. Unless they were twins, or Ralph's age was out by a year or more, he does not fit. The baptism register may settle it."""}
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
    for k, t in B.items():
        if t not in Q[k]["bio"]: Q[k]["bio"] = (Q[k]["bio"].strip() + "\n\n" + t).strip()
    dump(E, "evidence.json"); dump(X, "research.json")
