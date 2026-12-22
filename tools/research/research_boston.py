#!/usr/bin/env python3
"""The O'Neill brothers in Massachusetts (22 Dec 2026): record images into evidence.json, stories into research.json.
Safe to run again. Run: python3 tools/research/research_boston.py"""
import json, os
from PIL import Image
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")
load = lambda n: json.load(open(os.path.join(D, "data", n)))
def dump(o, n): json.dump(o, open(os.path.join(D, "data", n), "w"), indent=1, ensure_ascii=False)
J, T, ED, MM = "IONEILLJOHN_BOSTON", "IONEILLTHOMAS1842", "IONEILLEDMUND", "IMCCARTHYMARY_ON"
A = "https://www.ancestry.com.au/search/collections/"
C = [
 ("boston-john-death-1877", "2101/records/5522992", "6 Oct 1877", "South Boston, Massachusetts, USA", "John O'Neil: Boston death register, 6 October 1877", "Storekeeper of 543 First Street, aged 36 years 6 months, son of Edmond and Mary. Proves the Boston Fenian was Kate O'Neill's brother.", [J, ED, MM], "Massachusetts death records"),
 ("boston-john-marriage-1869", "2511/records/6884132", "21 Sep 1869", "Boston, Massachusetts, USA", "John O'Neill and Ellen O'Connor: Boston marriage register, 21 September 1869", "A stone cutter aged 28, son of Edmund and Mary; she was 29, daughter of William and Joanna.", [J, "IOCONNORELLEN"], "Massachusetts marriage records"),
 ("boston-thomas-marriage-1872", "2511/records/6435925", "18 Apr 1872", "Boston, Massachusetts, USA", "Thomas O'Neil and Honora Condon: Boston marriage register, 18 April 1872", "A labourer aged 28, son of Edmund and Mary; she was 25, daughter of Simon and Margaret.", [T, "ICONDONHONORA"], "Massachusetts marriage records"),
 ("boston-thomas-death-1909", "2101/records/2554154", "5 Nov 1909", "Somerville, Massachusetts, USA", "Thomas O'Neill: death return, Somerville, 5 November 1909", "Saw mill hand of 31 Kingston Street. Names his parents in full: Edmund O'Neill and Mary McCarthy.", [T, ED, MM, "ICONDONHONORA"], "Massachusetts death records"),
]
B = {
 J: """John was born about April 1841, a son of Edmund O'Neill and Mary McCarthy of Killeagh, and a brother of Philip the Head Centre and of Kate, the ancestor. His own baptism has not been found.

**The rising.** In March 1867 he was with Peter O'Neill Crowley and the American officer John McClure, the party that was cornered at Kilclooney Wood, where Crowley was killed. A nephew said in 1933 that two of his uncles had survived Kilclooney.

**South Boston.** He got away to America. On 21 September 1869 he married Ellen O'Connor in Boston, giving his trade as stone cutter. He later kept a store, and lived at 543 First Street, South Boston. He died there on 6 October 1877, aged only 36. The Irish World of New York printed a tribute, which the Cork Examiner copied under the heading 'Death of an Irish Fenian'. The city register is blunter: it puts his death down to alcoholism and pleurisy. He left Ellen with four children, who have not yet been traced.""",
 T: """Thomas was baptised at Killeagh on 13 December 1842. He followed his brother John to Boston, and on 18 April 1872 he married Honora Condon there, a daughter of Simon and Margaret Condon. In 1880 they were at 126 Broadway, South Boston, not far from where John had lived, and Thomas was working as a carpenter. Their five known children were Margaret, Edward Philip, James, Thomas and Catherine. Edward Philip seems to be named after his grandfather Edmund, who is sometimes written Edward, and his uncle Philip the Fenian.

He died suddenly of heart disease on 5 November 1909 at 31 Kingston Street, Somerville, and was buried at St Paul's Cemetery, Arlington. He was then a saw mill hand, still working at 66. His wife Nora gave the names of his parents in full, Edmund O'Neill and Mary McCarthy, and that is how he was found.""",
 ED: """**Two sons in Boston.** John, the Fenian, settled in South Boston and died there in 1877. Thomas, baptised at Killeagh in 1842, followed him, and died at Somerville in 1909. Massachusetts registers name Edmund and Mary as the parents of both.""",
}
OLD = " Another John O'Neill of Killeagh, who died in South Boston in 1877, had been with Peter O'Neill Crowley that year and may also have been his son. Crowley, of Ballymacoda, was killed at Kilclooney Wood."
NEW = " Another son, John, was with Peter O'Neill Crowley that year. Crowley, of Ballymacoda, was killed at Kilclooney Wood."
if __name__ == "__main__":
    E = load("evidence.json"); have = {x["id"] for x in E}; P = load("tree.json")["people"]
    for x in E:
        if x["id"] == "ev-news-oneill-john-1877":
            x["desc"] = "Companion-in-arms of Peter O'Neill Crowley in 1867; died in South Boston. Philip's and Kate's brother."
    R = load("research.json"); Q = R.get("people", R)
    for n, u, date, place, title, desc, who, via in C:
        for w in who: assert w in P, w
        if "ev-" + n not in have:
            f = f"media/evidence/{n}.jpg"; w, h = Image.open(os.path.join(D, f)).size
            E.append({"id": "ev-" + n, "file": f, "thumb": f"media/evidence/thumb/{n}.jpg", "title": title, "cat": "record", "date": date, "place": place, "desc": desc, "year": int(date[-4:]), "people": who, "prim": [], "w": w, "h": h, "url": A + u, "via": via + ", Ancestry (read 22 Dec 2026)"})
        for k in who:
            if k in B:
                r = Q.setdefault(k, {"bio": "", "records": [], "checks": []}); r.setdefault("records", [])
                if not any(x.get("url") == A + u for x in r["records"]): r["records"].append({"label": title, "url": A + u})
    Q[ED]["bio"] = Q[ED]["bio"].replace(OLD, NEW)
    for k, t in B.items():
        r = Q[k]
        if t not in r["bio"]: r["bio"] = (r["bio"] + "\n\n" + t).strip()
    dump(E, "evidence.json"); dump(R, "research.json")
