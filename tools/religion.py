"""Build data/religion.json: each person's religion and how we know it.

basis:
  recorded - a census return, a church marriage or a clerical post says so
  family   - taken from parents, children or a spouse whose religion is recorded
  period   - lived before the English Reformation

Religion is not shown for anyone who may be living, and is only inferred
(never recorded) for people born after the 1911 census.
"""
import json
import sys


RC, COI, COE, MIX = "rc", "coi", "coe", "mixed"

C1901RC = "1901 census"
C1911RC = "1911 census"
C1901CI = "1901 census"
C1911CI = "1911 census"

SEEDS = {
    # John's parents (stated by John McCarthy, 2026)
    "I262552052830": (RC, "stated by his son John"),
    "I262552052814": (COI, "stated by her son John"),
    # Catholic households (census)
    "I262552053966": (RC, C1901RC + " (Kilfinane)"),
    "I262552335782": (RC, C1901RC + " (Kilfinane)"),
    "I262552335905": (RC, C1901RC + " (Kilfinane)"),
    "I262552579584": (RC, C1901RC + " (Castlejohn)"),
    "I262552579585": (RC, C1901RC + " (Castlejohn)"),
    "I262552054140": (RC, C1911RC + " (Youghal)"),
    "I262552054143": (RC, C1911RC + " (Youghal)"),
    "I262553312930": (RC, C1911RC + " (Youghal)"),
    # Church of Ireland households (census)
    "I262553184620": (COI, C1901CI + " (Ballyglassoon)"),
    "I262552727415": (COI, C1901CI + " and 1911 (Ballyglassoon)"),
    "I262552727468": (COI, C1901CI + " and 1911"),
    "I262557654412": (COI, C1911CI + " (Ballyglassoon)"),
    "I262557081310": (COI, C1901CI + " (Corloughan)"),
    "I262557103916": (COI, C1901CI + " (Corloughan)"),
    "I262557103918": (COI, C1901CI + " (Corloughan)"),
    "I262557103920": (COI, C1901CI + " (Corloughan)"),
    "I262557103919": (COI, C1901CI + " (Corloughan)"),
    "I262557103922": (COI, C1901CI + " (Corloughan)"),
    "I262552053402": (COI, "1911 census ('Church of England' on the 1901 form)"),
    "I262552053123": (COI, "1911 census ('Church of England' on the 1901 form)"),
    "I262557103200": (COI, C1901CI + " (Cullenagh)"),
    # Married or served in Protestant churches
    "I262553185316": (COI, "married in Kilmeaden parish church, 1862"),
    "I262567801132": (COI, "married in Piltown Church, 1904"),
    "I262557480568": (COI, "married in Piltown Church, 1888"),
    "I262557103923": (COI, "married in Piltown Church, 1888"),
    "I262552729491": (COI, "married in Kilmoganny Church, 1853"),
    "I262553836810": (COI, "married in Kilmoganny Church, 1853"),
    "I262558352597": (COI, "married in Waterford Cathedral, 1713"),
    "I262558352598": (COI, "married in Waterford Cathedral, 1713"),
    "I262558357702": (COE, "vicar of Bonby, Lincolnshire, 1595–1649"),
    "I262558356274": (COE, "Church of England minister and army chaplain; later vicar in Kerry (Church of Ireland)"),
    "I262558356155": (COI, "clergyman in Kerry"),
    "I262558356156": (COI, "curate of Kilmore"),
    "I262552053010": (COI, "baptised 1912 (Piltown register)"),
    # Church of Ireland families who married in Catholic churches
    "I262552326770": (MIX, "brought up Church of Ireland; married in the Catholic church at Newmarket, 1924"),
    "I262552053399": (MIX, "brought up Church of Ireland; married in St Patrick's Catholic Church, Kilkenny, 1923"),
}

LABEL = {RC: "Catholic", COI: "Church of Ireland", COE: "Church of England", MIX: "Church of Ireland and Catholic"}


def year(p, kinds=("BIRT", "BAPM", "CHR")):
    for k in kinds:
        for e in p["events"]:
            if e["type"] == k and e.get("sort") and e["sort"][0]:
                return e["sort"][0]
    return None


def main(TREE="data/tree.json", OUT="data/religion.json"):
    d = json.load(open(TREE))
    P, F = d["people"], d["families"]
    died = lambda p: any(e["type"] in ("DEAT", "BURI") for e in p["events"])
    living = lambda p: not died(p) and (year(p) or 0) > 1925
    born = {i: year(p) for i, p in P.items()}

    R = {}
    for i, (r, why) in SEEDS.items():
        if i in P:
            R[i] = {"r": r, "b": "recorded", "why": why}
    for i, p in P.items():
        if i not in R and born[i] and born[i] < 1510:
            R[i] = {"r": "rc", "b": "period", "why": "born before the English Reformation of the 1530s"}

    def parents(i):
        return [x for f in P[i]["famc"] if f in F for x in (F[f]["husb"], F[f]["wife"]) if x and x in P]

    def children(i):
        return [c for f in P[i]["fams"] if f in F for c in F[f]["chil"] if c in P]

    def spouses(i):
        return [x for f in P[i]["fams"] if f in F for x in (F[f]["husb"], F[f]["wife"]) if x and x != i and x in P]

    def norm(r):
        return "prot" if r in (COI, COE) else r

    def pick(cands, era_ref):
        rs = [R[c]["r"] for c in cands if c in R and R[c]["r"] != MIX and R[c]["b"] != "period"]
        if not rs:
            return None
        if len({norm(r) for r in rs}) > 1:
            return MIX
        prot = [r for r in rs if r in (COI, COE)]
        if prot:
            # Church of England in England, Church of Ireland in Ireland
            return COE if (born.get(era_ref) or 9999) < 1690 and COE in prot else COI if COI in prot else COE
        return rs[0]

    for _ in range(12):
        changed = False
        for i, p in P.items():
            if i in R or living(p) or (born[i] or 0) > 1911:
                continue
            for how, cands, why in ((1, parents(i), "parents"), (2, children(i), "children"), (3, spouses(i), "husband or wife")):
                r = pick(cands, i)
                if r:
                    src = [c for c in cands if c in R and R[c]["b"] != "period" and R[c]["r"] != MIX]
                    R[i] = {"r": r, "b": "family", "why": f"from {why}"}
                    changed = True
                    break
        if not changed:
            break

    for i, p in P.items():
        pl = " ".join((e.get("place") or "") for e in p["events"])
        if i not in R and born[i] and 1534 <= born[i] < 1700 and ("England" in pl or "Lincoln" in pl or "York" in pl):
            R[i] = {"r": COE, "b": "period", "why": "lived in an English parish after the Reformation"}

    # English Kenningtons before about 1690 are Church of England, not Church of Ireland
    for i, v in R.items():
        if v["r"] == COI and v["b"] == "family" and (born[i] or 9999) < 1690:
            pl = " ".join((e.get("place") or "") for e in P[i]["events"])
            if "England" in pl or "Lincoln" in pl or "York" in pl:
                v["r"] = COE

    R = {i: v for i, v in R.items() if not living(P[i])}
    json.dump(R, open(OUT, "w"), ensure_ascii=False, separators=(",", ":"))
    from collections import Counter
    print(len(R), "people with religion;", Counter((v["r"], v["b"]) for v in R.values()))


if __name__ == "__main__":
    main(*sys.argv[1:3])
