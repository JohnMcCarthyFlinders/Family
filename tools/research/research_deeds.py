#!/usr/bin/env python3
"""Deeds found through FamilySearch full-text search (22 Dec 2026). Safe to run again."""
import json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
load = lambda n: json.load(open(os.path.join(D, "data", n)))
def dump(o, n): json.dump(o, open(os.path.join(D, "data", n), "w"), indent=1, ensure_ascii=False)
R, T, E_, RK = "I262558352597", "I262558356274", "IGAMBLEELIZA1845", "IKENRICHARD1843"
U = "https://www.familysearch.org/ark:/61903/3:1:"
C = [
 ("deed-ralph-milltown-1748", "3Q9M-CSNH-WG2Z", "28 Jun 1748", "Milltown, Knocktopher, Kilkenny, Ireland", "Milltown, 'lately held by Ralph Kennington': lease of 28 June 1748", "George Nixon leases 612 plantation acres at Milltown and Mocully to John Tovey. Nixon and Ralph Kennington had been sued together in 1733.", [R], "Registry of Deeds"),
 ("deed-captain-thomas-1657", "3Q9M-CSL4-2QJH-W", "13 Jun 1657", "Cremorne, Monaghan, Ireland", "Captain Thomas Kennington sells 400 acres to Edmond Leach, 13 June 1657", "Land given for his service in Colonel John Foulkes's regiment, sold for £330. Recited in a deed of 1662.", [T], "Irish land records 1661-1690"),
 ("deed-gamble-kennington-1875", "3Q9M-CSK3-4SXL-4", "25 Jan 1875", "Cullinagh, Kilmeaden, Waterford, Ireland", "Gamble settlement naming Richard and Elizabeth Kennington, 25 January 1875", "William Gamble settles Cullinagh on his marriage. Richard Kennington of Bessborough, farmer and blacksmith, is a party with his wife, and a trustee.", [E_, RK, "IGAMBLEWILLIAM1874"], "Registry of Deeds"),
]
B = {
 R: """**A large farm at Milltown.** A lease of June 1748 shows what sort of man Ralph probably was. George Nixon, a Wexford landowner, let the townlands of Milltown and Mocully in the barony of Knocktopher, 'as the same was lately held by Ralph Kennington', for £90 a year. The lease puts it at 612 plantation acres. Other deeds show that much of that was rough ground: in 1703 and 1761 it is given as 170 acres of land with 200 acres of common. The estate had belonged to James II, and was sold in 1703 to John Langrish of Knocktopher. Nixon and Ralph had been sued together in the Exchequer in 1733. If this is our Ralph, he was a substantial tenant, not a tradesman like his descendants.

**A trail to Wexford?** Ralph's landlord was described in 1728 as George Nixon 'of the Town of Wexford'. In 1697 a Thomas Kennington and his wife Hannah had been at law with Samuel Carpenter and Cadwalader Edwards, and Cadwalader Edwards was a Wexford man too, with an estate at Ballyhire. So there was probably a Kennington family in or near Wexford when Ralph was a boy. Thomas and Hannah are the right age to be his parents. That is only a guess, but it is the first alternative to the Kerry clergy.

**His wife's family.** The Norringtons were victuallers in Waterford city. Philip and Aaron Norrington leased Morgan's Garden in St Patrick's parish in 1713, the year Frances married Ralph. Which of them was her father is not known.""",
 T: """**The captain and the merchant.** A deed copied into the land records of the 1660s names the captain as Thomas. On 13 June 1657 Captain Thomas Kennington, of Colonel John Foulkes's regiment, sold 400 acres in Co. Monaghan to Edmond Leach for £330. Part was his own reward for service, and part he had bought up from other soldiers. Four months later Thomas Kennington, merchant of Belturbet, leased land from Arthur Weldon, and the next May he, Leach and Weldon were sued together. So the captain and the merchant were very probably the same man.""",
 "IGAMBLEFRANCIS": """Francis farmed at Cullinagh, and in 1855 he, Stephen and Richard Gamble were joint grantees of the townland from Lord Doneraile. He was probably Richard's brother or cousin. He left everything to his son William, and died on 3 May 1874. His daughter Eliza had married Richard Kennington, the blacksmith of The Avenue, in 1867, so two Gamble women married into the Kennington forge. In 1876 the Waterford, Dungarvan and Lismore Railway took a strip of William's land for the line and paid £124 18s.""",
 E_: """**Her brother's settlement.** In January 1875, eight months after her father died, her brother William settled the Cullinagh farm on his marriage to Jane Thompson. Eliza and Richard were parties to the deed, and Richard was one of the two trustees. Richard Power of the Black Bog and his wife Anne signed too. Anne was probably Eliza's sister. This may be the Blackbog that Percy Kennington, John's grandfather, later farmed.""",
}
if __name__ == "__main__":
    E = load("evidence.json"); have = {x["id"] for x in E}; P = load("tree.json")["people"]; X = load("research.json"); Q = X.get("people", X)
    for n, a, date, place, title, desc, who, via in C:
        for w in who: assert w in P, w
        if "ev-" + n not in have:
            f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
            E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": title, "cat": "record", "date": date, "place": place, "desc": desc, "year": int(date[-4:]), "people": who, "prim": [], "w": w, "h": h, "url": U + a, "via": via + ", via FamilySearch (read 22 Dec 2026)"})
        for k in who:
            r = Q.setdefault(k, {"bio": "", "records": [], "checks": []}); r.setdefault("records", [])
            if not any(x.get("url") == U + a for x in r["records"]): r["records"].append({"label": title, "url": U + a})
    for k, t in B.items():
        r = Q.setdefault(k, {"bio": "", "records": [], "checks": []})
        if t not in (r.get("bio") or ""): r["bio"] = ((r.get("bio") or "") + "\n\n" + t).strip()
    dump(E, "evidence.json"); dump(X, "research.json")
