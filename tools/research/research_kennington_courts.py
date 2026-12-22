#!/usr/bin/env python3
"""Kenningtons in the Irish Chancery and Exchequer bill books (images read 22 Dec 2026).
Safe to run again. Run: python3 tools/research/research_kennington_courts.py"""
import json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
load = lambda n: json.load(open(os.path.join(D, "data", n)))
def dump(o, n): json.dump(o, open(os.path.join(D, "data", n), "w"), indent=1, ensure_ascii=False)
T, J, R = "I262558356274", "I262558356155", "I262558352597"
A = "https://www.ancestry.com.au/search/collections/"
IE = "Dublin, Ireland"
C = [
 ("court-draper-kennington-1658", "62070/records/772470", "11 May 1658", "Thomas Kennington and Arthur Weldon sued in Chancery, 11 May 1658", "Bill by Mathew Draper, Esq., against Arthur Weldon, Thomas Kennington, Edmond Leach, Joseph Fish, Nicholas and John Coddington and John Doughty.", [T]),
 ("court-jane-kennington-1679", "62071/records/260439", "5 Feb 1680", "Jane Kennington sues Thomas Palmer in the Exchequer, 5 February 1679/80", "Palmer had followed the Rev. Thomas Kennington at Kenmare. Jane may be Thomas's widow. The suit was still running in July 1685.", [T, J]),
 ("court-lock-kennington-1698", "62070/records/94272", "11 May 1698", "Richard Lock and Josias Kennington in Chancery, 11 May 1698", "Against Patrick and Daniel Byrne, Thady Kegan, Francis Meronagh, Edmond Kinsallagh and three Cartans.", [J]),
 ("court-weldon-kennington-1701", "62070/records/102881", "30 Oct 1701", "Robert Weldon against Walter Weldon, Josias Kennington and others in Chancery, 30 October 1701", "The Weldons were of Rahinderry in Queen's County, near Carlow. Josias answered on 4 March following.", [J]),
 ("court-kennington-clerk-1704", "62070/records/110188", "22 Jan 1705", "Josias and Thomas Kennington sued in Chancery, 22 January 1704/5", "Bill by John Richards, clerk, against Josias Kennington, two Sullivans, Jeffry Conell, Thomas Kennington and others.", [J]),
 ("court-kennington-richards-1705", "62070/records/111899", "6 Nov 1705", "Josiah Kennington, clerk, in Chancery, 6 November 1705", "Against John Richards, William Morgan, Mary Palmer, widow, Thomas Palmer, Edmond Conway and others: his reply to the suit of the January before.", [J]),
]
B = {
 T: """**The Weldon connection: was the merchant the minister?** In October 1657 Thomas Kennington, merchant of Belturbet, leased land from Arthur Weldon of Athy. In May 1658 Mathew Draper sued Arthur Weldon, Thomas Kennington and five others in Chancery, and in June Thomas sued Draper and John Crocker in return. This must be the Belturbet man. Until now nothing joined him to the minister. But in 1701 the minister's son Josias was a defendant in a quarrel inside the same Weldon family, over 40 years later. The simplest explanation is that the merchant and the minister were one man, or close kin, and that Josias inherited the business. It is not proof.

**In the courts from Kerry.** On 18 June 1669 Thomas Kennington sued Edward Spring and David Ready in Chancery. The Springs were a Kerry family, so this is probably the minister.

**A second wife called Jane?** On 5 February 1679/80, six or seven years after Thomas died, a Jane Kennington sued Thomas Palmer, his successor at Kenmare. She may have been his widow, claiming income from the parish, although the tree calls his wife Ann. The bill book does not say.""",
 J: """**A life at law.** The bill books of the Chancery and Exchequer show Josias in at least a dozen suits between 1684 and 1707.
- Some were about his Kerry parishes, against the Palmers and John Richards, another clergyman.
- In 1686 Cornelius Donoghue sued him, and in 1694 an attorney, Thomas Connor, did the same.
- With his partner Richard Lock he was sued in 1695 and 1707. In 1698 the two of them sued a group of Byrnes, Cartans and a Kinsallagh, which are names of Carlow, Wicklow and north Wexford.
- In 1701 he was a defendant in a quarrel among the Weldons of Rahinderry, Queen's County, beside the Barrow near Carlow. Celia, another defendant, was the widow of Walter Weldon and had married Adam Kidder.

So although his parishes were in Kerry, some of his money and business was in Leinster. That matters because the family next appears in Waterford and south Kilkenny. It does not prove a link to Ralph.

**Thomas Kennington.** In January 1704/5 Josias and a Thomas Kennington were sued together, with several Kerry men. Thomas was probably a relative, perhaps the Thomas of Faranagatt known in 1717.""",
}
if __name__ == "__main__":
    E = load("evidence.json"); have = {x["id"] for x in E}; P = load("tree.json")["people"]
    X = load("research.json"); Q = X.get("people", X)
    for n, u, date, title, desc, who in C:
        for w in who: assert w in P, w
        if "ev-" + n not in have:
            f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
            E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": title, "cat": "record", "date": date, "place": IE, "desc": desc, "year": int(date[-4:]), "people": who, "prim": [], "w": w, "h": h, "url": A + u, "via": ("Chancery" if "62070" in u else "Exchequer") + " Bill Books, National Archives of Ireland, via Ancestry (read 22 Dec 2026)"})
        for k in who:
            r = Q.setdefault(k, {"bio": "", "records": [], "checks": []}); r.setdefault("records", [])
            if not any(x.get("url") == A + u for x in r["records"]): r["records"].append({"label": title, "url": A + u})
    for k, t in B.items():
        if t not in Q[k]["bio"]: Q[k]["bio"] = (Q[k]["bio"].strip() + "\n\n" + t).strip()
    dump(E, "evidence.json"); dump(X, "research.json")
