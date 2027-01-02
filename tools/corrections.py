"""Corrections applied on top of the Ancestry export.

Each fix records a plain-language note so the viewer can show what was changed
and why. Re-exporting from Ancestry and re-running gedcom2json.py re-applies them;
a fix whose people no longer exist is skipped quietly.
"""
import re

NOTES = {}   # person id -> list of notes shown on their page
LOG = []     # every fix, for the README / sources page


def note(pid, text):
    if text not in NOTES.setdefault(pid, []):
        NOTES[pid].append(text)


def _same_event(a, b):
    return a["type"] == b["type"] and a.get("date") == b.get("date") and a.get("place") == b.get("place")


def _merge_cites(dst, src):
    have = {(c["s"], c.get("page", "")) for c in dst.get("cites", [])}
    for c in src.get("cites", []):
        if (c["s"], c.get("page", "")) not in have:
            dst.setdefault("cites", []).append(c)


def merge_events(dst_events, src_events):
    for e in src_events:
        twin = next((x for x in dst_events if _same_event(x, e)), None)
        if twin:
            _merge_cites(twin, e)
        else:
            dst_events.append(e)


def merge_person(d, src, dst, why):
    P, F = d["people"], d["families"]
    if src not in P or dst not in P:
        return False
    a, b = P[src], P[dst]
    merge_events(b["events"], a["events"])
    _merge_cites(b, a)
    full = " ".join(x for x in (a["given"], a["surname"]) if x)
    mine = " ".join(x for x in (b["given"], b["surname"]) if x)
    aka = b.setdefault("aka", [])
    for n in [full] + a.get("aka", []):
        if n and n != mine and n not in aka:
            aka.append(n)
    if not aka:
        del b["aka"]
    b["media"] = list(dict.fromkeys(b.get("media", []) + a.get("media", [])))
    for f in F.values():
        if f["husb"] == src:
            f["husb"] = dst
        if f["wife"] == src:
            f["wife"] = dst
        f["chil"] = list(dict.fromkeys(dst if c == src else c for c in f["chil"]))
    b["famc"] = list(dict.fromkeys(b["famc"] + a["famc"]))
    b["fams"] = list(dict.fromkeys(b["fams"] + a["fams"]))
    del P[src]
    d.setdefault("merged", {})[src] = dst
    note(dst, why)
    LOG.append(f"Merged {full} ({src}) into {mine} ({dst}): {why}")
    return True


def merge_family(d, src, dst):
    P, F = d["people"], d["families"]
    if src not in F or dst not in F:
        return
    a, b = F[src], F[dst]
    for role in ("husb", "wife"):
        if not b[role] and a[role]:
            b[role] = a[role]
    b["chil"] = list(dict.fromkeys(b["chil"] + a["chil"]))
    merge_events(b["events"], a["events"])
    for p in P.values():
        p["famc"] = list(dict.fromkeys(dst if x == src else x for x in p["famc"]))
        p["fams"] = list(dict.fromkeys(dst if x == src else x for x in p["fams"]))
    del F[src]


def merge_duplicate_families(d):
    """After merging people, two families may now have the same couple."""
    F = d["families"]
    seen = {}
    for fid in list(F):
        f = F.get(fid)
        if not f or not (f["husb"] and f["wife"]):
            continue
        k = (f["husb"], f["wife"])
        if k in seen:
            merge_family(d, fid, seen[k])
        else:
            seen[k] = fid
    # A one-parent family whose parent and child already sit in a fuller family is a leftover half.
    for fid in list(F):
        f = F.get(fid)
        if not f or (f["husb"] and f["wife"]):
            continue
        parent = f["husb"] or f["wife"]
        for gid, g in list(F.items()):
            if gid != fid and parent in (g["husb"], g["wife"]) and set(f["chil"]) & set(g["chil"]):
                merge_family(d, fid, gid)
                break


def detach_child(d, child, fam, why):
    P, F = d["people"], d["families"]
    if fam in F and child in F[fam]["chil"]:
        F[fam]["chil"].remove(child)
        P[child]["famc"] = [x for x in P[child]["famc"] if x != fam]
        note(child, why)
        if why not in LOG:
            LOG.append(why)


def detach_spouse(d, pid, fam, why):
    P, F = d["people"], d["families"]
    if fam not in F:
        return
    for role in ("husb", "wife"):
        if F[fam][role] == pid:
            F[fam][role] = None
    P[pid]["fams"] = [x for x in P[pid]["fams"] if x != fam]
    note(pid, why)
    LOG.append(why)


def drop_sources(d, pid, pattern, why):
    P, S = d["people"], d["sources"]
    if pid not in P:
        return
    rx = re.compile(pattern, re.I)
    bad = lambda c: rx.search(S.get(c["s"], {}).get("title", ""))
    p = P[pid]
    n = 0
    for holder in [p] + p["events"]:
        before = len(holder.get("cites", []))
        holder["cites"] = [c for c in holder.get("cites", []) if not bad(c)]
        n += before - len(holder["cites"])
        if not holder["cites"]:
            holder.pop("cites", None)
    if n:
        note(pid, why)
        LOG.append(f"{p['given']} {p['surname']}: {why}")


def drop_event(d, pid, etype, date, why):
    P = d["people"]
    if pid in P:
        before = len(P[pid]["events"])
        P[pid]["events"] = [e for e in P[pid]["events"] if not (e["type"] == etype and e.get("date") == date)]
        if len(P[pid]["events"]) < before:
            note(pid, why)
            LOG.append(f"{P[pid]['given']} {P[pid]['surname']}: {why}")


def drop_unconnected(d):
    """Leave out anyone with no chain of parents, children or spouses joining them to the home person.
    Such islands are left over when an unproven link is cut; they stay in the GEDCOM but are not shown."""
    P, F = d["people"], d["families"]
    adj = {i: set() for i in P}
    for f in F.values():
        mem = [x for x in [f["husb"], f["wife"]] + f["chil"] if x and x in P]
        for a in mem:
            adj[a].update(m for m in mem if m != a)
    home = d.get("home")
    if home not in P:
        return
    seen, st = {home}, [home]
    while st:
        for j in adj[st.pop()]:
            if j not in seen:
                seen.add(j); st.append(j)
    gone = sorted(i for i in P if i not in seen)
    if not gone:
        return
    names = sorted({f"{P[i].get('given','')} {P[i].get('surname','')}".strip() for i in gone})
    for i in gone:
        del P[i]
        NOTES.pop(i, None)
    for k in list(F):
        f = F[k]
        if f["husb"] not in P: f["husb"] = None
        if f["wife"] not in P: f["wife"] = None
        f["chil"] = [c for c in f["chil"] if c in P]
        if not f["husb"] and not f["wife"] and not f["chil"]:
            del F[k]
    for p in P.values():
        p["famc"] = [x for x in p["famc"] if x in F]
        p["fams"] = [x for x in p["fams"] if x in F]
    LOG.append(f"{len(gone)} people with no known link to the rest of the family are left out of this viewer (they remain in the Ancestry export): "
               "the Kirkhams of Lancashire and the generations invented to join them to the Kickhams, and a few others whose link was cut as an error. "
               "Names: " + ", ".join(names) + ".")


def tidy(d):
    P, F = d["people"], d["families"]
    for p in P.values():
        for e in p["events"]:
            m = re.fullmatch(r"(\d{4})c", (e.get("date") or "").strip())
            if m:
                e["date"] = f"abt {m.group(1)}"
                e["sort"] = [int(m.group(1)), 0, 0]
        # Strip numbering such as "44. Norah" left by another tree's report.
        g = re.sub(r"^\d+\.\s*", "", p["given"] or "")
        if g != p["given"]:
            p["given"] = g
        p["surname"] = (p["surname"] or "").strip()
        p["given"] = re.sub(r"\s+", " ", p["given"]).strip()
        # Where an exact birth exists, fold approximate census-derived births into it.
        births = [e for e in p["events"] if e["type"] == "BIRT"]
        exact = [e for e in births if re.match(r"^\d{1,2}\s", e.get("date", ""))]
        if exact:
            keep = exact[0]
            for e in births:
                if e is not keep and (not e.get("date") or re.match(r"^(abt|about|c|est)", e["date"], re.I) or e.get("date") == keep.get("date")):
                    _merge_cites(keep, e)
                    if not keep.get("place") and e.get("place"):
                        keep["place"] = e["place"]
                    p["events"].remove(e)
    # Drop families left with nobody in them.
    for fid in list(F):
        f = F[fid]
        if not f["husb"] and not f["wife"] and not f["chil"]:
            del F[fid]
            for p in P.values():
                p["famc"] = [x for x in p["famc"] if x != fid]
                p["fams"] = [x for x in p["fams"] if x != fid]


def apply(d):
    # --- McCarthy, Kilfinane ---
    merge_person(d, "I262552335896", "I262552335905",
                 "Two copies of Kate McCarthy, drawn from the same 1901 census entry, were merged.")
    merge_person(d, "I262552337660", "I262553183440",
                 "A second Patrick (\"born about 1908, died 1904\") was the 1911 census entry for this Patrick "
                 "(aged 3) with an unsourced 1904 death added. The census details were moved here and the "
                 "impossible death dropped.")
    drop_event(d, "I262553183440", "DEAT", "1904", "Removed an unsourced 1904 death that conflicted with his 1907 birth.")

    # --- Fitzgerald, Ardpatrick ---
    merge_person(d, "I262552515920", "I262552326856",
                 "Two Maurice Fitzgeralds of Mortlestown/Ardpatrick, both born 1840–41 and both died 7 May 1895, "
                 "were one man and have been merged.")
    merge_person(d, "I262552515921", "I262552326857",
                 "Two copies of Kate Byrane, wife of Maurice Fitzgerald, were merged.")
    merge_person(d, "I262553311267", "I262552335782",
                 "A numbered duplicate (\"44. Norah Fitzgerald\") with the same birth date was merged.")
    merge_person(d, "I262553458988", "I262553311972",
                 "\"Maurice Fitzgerald\" (husband of Maria Gubbins) and \"Mauritius Fitzgerald\" (husband of Mary "
                 "Teresa Gubbins) were the same man — Mauritius is the Latin form used in Catholic registers.")
    merge_person(d, "I262553458989", "I262553311877",
                 "\"Maria Gubbins\" and \"Mary Teresa Gubbins\" were the same woman — Maria is the Latin register form.")
    for fam in ("F54", "F55"):
        detach_child(d, "I262552335782", fam,
                     "Norah was also attached as a child of John Fitzgerald and Johanna Walsh. Her parents are Maurice "
                     "Fitzgerald and Kate Byrane, so that link was removed.")
    merge_person(d, "I262552515797", "I262552515790", "Duplicate John Fitzgerald merged.")
    merge_person(d, "I262552515798", "I262552515791", "Duplicate Johanna Walsh merged.")
    for pid in ("I262552515790", "I262552515791"):
        note(pid, "This couple was attached to Norah Fitzgerald in error and is not currently connected to the rest of the tree. "
                  "They may be Maurice Fitzgerald's grandparents or belong to another Fitzgerald family.")

    # --- Kennington ---
    merge_person(d, "I262557654411", "I262552727468",
                 "A second \"Maggie Kennington\", wife of James and mother of Moses, was the same woman as "
                 "Margaret (Maggie) Kennington of Corloughan and has been merged.")
    merge_duplicate_families(d)
    # Percy was attached to James and to Maggie through two half-families.
    fam_jm = next((fid for fid, f in d["families"].items()
                   if f["husb"] == "I262552727415" and f["wife"] == "I262552727468"), None)
    if fam_jm:
        for fid in [fid for fid, f in d["families"].items() if fid != fam_jm and
                    "I262552053010" in f["chil"] and (f["husb"] in ("I262552727415", None)) and (f["wife"] in ("I262552727468", None))]:
            merge_family(d, fid, fam_jm)
        note("I262552053010", "His parents' family was split in two in the tree (one with James only, one with Maggie only); "
                              "it was rejoined to James and Maggie's family.")
    detach_spouse(d, "I262553185316", "F38",
                  "A 1858 marriage to William Godby was attached to this Jane, who was 13 at the time. It belongs to a "
                  "different Jane Gamble and was detached.")

    # --- Gamble ---
    for pid in ("I262557103200", "I262557103201"):
        drop_sources(d, pid, r"sydney|australia",
                     "Australian records (Sydney Anglican registers, Australian death index) were detached: this couple lived "
                     "and died in Co. Waterford, so those records belong to another Gamble family.")

    # --- Kickham ---
    merge_person(d, "I262552579572", "I262552579584", "Duplicate John Kickham (Patrick Joseph's father) merged.")
    merge_person(d, "I262552579573", "I262552579585", "Duplicate Mary Walsh (Patrick Joseph's mother) merged.")
    early = ("The 18th-century Kickham line of Kilvenmon, Mullinahone, appears in the tree twice with different parents. "
             "The copies have been combined, so the alternative parents both show. Neither version is backed by records; "
             "treat these generations as unproven.")
    for a, b in (("I262557481716", "I262557481718"), ("I262557482014", "I262557481717"),
                 ("I262557482019", "I262557480968"), ("I262594648866", "I262557482003"),
                 ("I262599093901", "I262594648856")):
        merge_person(d, a, b, early)

    # --- Fitzgerald siblings duplicated when the two Gubbins families were combined ---
    for a, b in (("I262562602008", "I262553312191"), ("I262562601961", "I262553312192"),
                 ("I262562602038", "I262553312197"), ("I262562601923", "I262553312198"),
                 ("I262562601993", "I262553312199")):
        merge_person(d, a, b, "Duplicate sibling created by the two copies of Mauritius Fitzgerald's family; merged.")

    # --- Other plain duplicates ---
    merge_person(d, "I262557654491", "I262552727415",
                 "A second James Kennington (born about 1874, from the 1911 census) was the same man and has been merged.")
    merge_person(d, "I262557654492", "I262557654412", "Duplicate Moses Kennington (born about 1907) merged.")
    merge_person(d, "I262599515952", "I262599515939", "Duplicate George Kirkham merged.")
    note("I262558357835", "Robert has two sets of parents in the tree (John Kennington with Margret, and John Kennington "
                          "with Margaerie Margerey). The 16th-century Kennington line rests on other members' trees and "
                          "these may be one couple.")

    merge_person(d, "I262558358430", "I262558358623",
                 "A second John Kennington, father of Robert (born 1543), was the same man and has been merged.")
    merge_person(d, "I262558358551", "I262558358624",
                 "\"Margret\", Robert's mother in a second copy of the family, is the same woman as Margaerie (Margerey) and has been merged.")
    # --- Early Kenningtons: events that belong to other men of the same name ---
    drop_event(d, "I262558357835", "BAPM", "20 Oct 1639",
               "Removed a 1639 baptism at Horsington. It is dated five years after Robert's own death and belongs to someone else.")
    drop_event(d, "I262558356274", "BAPM", "7 Jun 1671",
               "Removed a 1671 London baptism, which belongs to a different Thomas Kennington.")
    drop_event(d, "I262558356274", "BURI", None,
               "Removed a burial at Redbourne, Lincolnshire, taken from a Find a Grave entry for a different Thomas Kennington. This Thomas died in Kerry.")
    drop_event(d, "I262558356274", "DEAT", "28 April 1670",
               "Replaced a death date of 28 April 1670 (from the same Find a Grave entry) with 1673. Canon Leslie's clergy lists for Ardfert and Aghadoe record that he died in 1673 as vicar of Knockane and Kilgarvan and rector of Kenmare.")
    if "I262558356274" in d["people"] and not any(e["type"] == "DEAT" for e in d["people"]["I262558356274"]["events"]):
        d["people"]["I262558356274"]["events"].append({"type": "DEAT", "label": "Death", "date": "1673", "sort": [1673, 0, 0], "place": "Kilgarvan, County Kerry, Ireland"})
    drop_event(d, "I262558357702", "BURI", "16 Mar 1649",
               "Removed a burial in Derbyshire. William was vicar of Bonby, Lincolnshire, until his death, and his will was proved at Lincoln.")

    # Facts from the family historian's research (Tony Kennington, 2025; Fitzsimons report, 2005).
    P = d["people"]
    if "I262558356276" in P and not any(e["type"] == "BAPM" for e in P["I262558356276"]["events"]):
        P["I262558356276"]["events"].append({"type": "BAPM", "label": "Baptism", "date": "19 Apr 1640", "sort": [1640, 4, 19],
                                              "place": "Great Ayton, Yorkshire, England"})
        note("I262558356276", "Baptism at Great Ayton, 19 April 1640, added from Tony Kennington's research.")
    for f in d["families"].values():
        if f["husb"] == "I262558352597" and f["wife"] == "I262558352598":
            for e in f["events"]:
                if e["type"] == "MARR" and not e.get("place"):
                    e["place"] = "Waterford Cathedral, Waterford, Ireland"
                    note("I262558352597", "Marriage place (Waterford Cathedral) added from Tony Kennington's research.")

    import register_fixes
    register_fixes.run(d, note, LOG)
    # ---- Kickham line: rebuilt from the Mullinahone and Ballingarry Catholic registers ----
    def famof(h, w):
        for k, f in d["families"].items():
            if f["husb"] == h and f["wife"] == w:
                return k
    KR = "the Mullinahone Catholic baptism register (Laurence, 8 May 1816: 'Thos Kickham and Ellenor Neill')"
    fc = famof("I262557480968", "I262557480969")
    if fc:
        detach_child(d, "I262556942324", fc,
                     "Laurence's mother is Ellen (Ellenor) Neill, not Joan Cleary: so says " + KR + ". The second set of parents was removed.")
    for f in (famof("I262557481718", None), famof("I262557482003", "I262557482005")):
        if f:
            detach_child(d, "I262557480968", f,
                         "Thomas Kickham (husband of Ellen Neill) was detached from his supposed parents. One of them, Charles Joseph Kickham, was born in 1752, seven years after the 1745 birth the tree gave Thomas, and the other set (Thomas Kickham and Mary Elliot) had already been given as Charles Joseph's own parents. "
                         "Thomas's children were baptised at Mullinahone in 1812–1819, so he was born about 1780–90; the Mullinahone registers begin only in 1809, so no record names his parents.")
    P = d["people"]
    if "I262557480968" in P:
        ev = [e for e in P["I262557480968"]["events"] if e["type"] not in ("BIRT", "DEAT")]
        ev.append({"type": "BIRT", "label": "Birth", "date": "abt 1785", "sort": [1785, 0, 0], "place": "Mullinahone, Tipperary, Ireland"})
        P["I262557480968"]["events"] = ev
        note("I262557480968", "Birth changed from 1745 to about 1785 (his children were baptised in 1812–1819), and the death in 1841 at 96 removed; it did not fit, and probably belongs to the Laurence Kickham of Kilvemnon who died on 19 March 1841.")
    f = famof("I262557481718", None)
    fj = famof("I262594648509", "I262594648861")
    if fj:
        detach_child(d, "I262557481718", fj, "Charles Joseph Kickham (born 1752) had two sets of parents in the tree; the link to Charles Kickham and Judith McDaniel was removed, leaving Thomas Kickham and Mary Elliot. Neither set is documented.")
    for k, f2 in list(d["families"].items()):
        if "I262594648852" in f2["chil"] and f2["husb"] == "I262599090974":
            detach_child(d, "I262594648852", k,
                         "'James Kirkham Kickham' (born 1626) was detached from the Kirkhams of Poulton-le-Fylde, Lancashire. Kickham and Kirkham are different surnames, and nothing links this Lancashire family to Mullinahone; the connection came from online trees.")
    NOTES["I262557480968"] = [n for n in NOTES.get("I262557480968", []) if not n.startswith("The 18th-century Kickham line")]
    drop_event(d, "I262599515967", "DEAT", "abt 1791", "Removed a death 'about 1791' for John Kirkham, born 1605 – that would make him 186.")
    drop_event(d, "I262599515961", "DEAT", "abt 1783", "Removed a death 'about 1783' for Elizabeth Kirkham, whose siblings were born in the 1560s–80s.")
    merge_person(d, "I262599515964", "I262599515972",
                 "'Alice Bleasdell' and 'Alice Kirkham' were the same woman: both are John Thomas Kirkham's wife and both died on 2 June 1621. Merged.")
    merge_person(d, "I262599515969", "I262599090974",
                 "'William George Kirkham' and 'Thomas William Allport Kirkham' were the same man: born at Poulton in March 1599/1600 and died at Woodplumpton on 22 December 1664. Merged.")

    # ---- William Warren Carr's parents (civil records, 2026 research) ----
    def ev(t, label, date, sort, place=None):
        e = {"type": t, "label": label, "date": date, "sort": sort}
        if place: e["place"] = place
        return e
    def addp(pid, given, surname, sex, events):
        if pid not in d["people"]:
            d["people"][pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                                "events": events, "media": [], "aka": [], "cites": []}
    if "I262552053402" in d["people"] and "FCARR1855" not in d["families"]:
        addp("ICARRHENRY1828", "Henry", "Carr", "M", [
            ev("BIRT", "Birth", "abt 1828", [1828, 0, 0], "Queen's County, Ireland"),
            ev("DEAT", "Death", "1894", [1894, 10, 0], "Abbeyleix district, Laois, Ireland")])
        addp("ICARRMARYW", "Mary", "Warren", "F", [])
        addp("ICARRJOHNT1865", "John Thomas", "Carr", "M", [
            ev("BIRT", "Birth", "3 Jun 1865", [1865, 6, 3], "Abbeyleix district, Laois, Ireland")])
        addp("ICARRGEORGE1868", "George", "Carr", "M", [
            ev("BIRT", "Birth", "21 Feb 1868", [1868, 2, 21], "Abbeyleix district, Laois, Ireland")])
        kids = ["I262552053402", "ICARRJOHNT1865", "ICARRGEORGE1868"]
        d["families"]["FCARR1855"] = {"id": "FCARR1855", "husb": "ICARRHENRY1828", "wife": "ICARRMARYW", "chil": kids,
                                      "events": [ev("MARR", "Marriage", "6 Dec 1855", [1855, 12, 6], "Abbeyleix, Laois, Ireland")]}
        d["people"]["ICARRHENRY1828"]["fams"].append("FCARR1855")
        d["people"]["ICARRMARYW"]["fams"].append("FCARR1855")
        for k in kids:
            d["people"][k]["famc"].append("FCARR1855")
        note("I262552053402", "Parents added: Henry Carr and Mary Warren, married at Abbeyleix on 6 December 1855. William's 1891 marriage names his father as Henry Carr, farmer; his middle name is Mary's maiden name; and he gave his birthplace as Lisbigney, in the Abbeyleix registration district. The link to Mary Warren is a strong inference, not yet read from a baptism.")

    # ---- two daughters of William Warren Carr and Sarah Daniel who died young ----
    if "F64" in d["families"] and "ICARREVE1902" not in d["people"]:
        addp("ICARREVE1902", "Eveline", "Carr", "F", [
            ev("BIRT", "Birth", "23 Apr 1902", [1902, 4, 23], "Raheenarran, Kilkenny, Ireland"),
            ev("DEAT", "Death", "1904", [1904, 0, 0], "Raheenarran, Kilkenny, Ireland")])
        addp("ICARREVE1905", "Eveline (Eva)", "Carr", "F", [
            ev("BIRT", "Birth", "12 Apr 1905", [1905, 4, 12], "Raheenarran, Kilkenny, Ireland"),
            ev("DEAT", "Death", "1906", [1906, 0, 0], "Raheenarran, Kilkenny, Ireland")])
        ch = d["families"]["F64"]["chil"]
        for k in ("ICARREVE1902", "ICARREVE1905"):
            ch.append(k); d["people"][k]["famc"].append("F64")
        ch.sort(key=lambda c: next((e["sort"] for e in d["people"][c]["events"] if e["type"] == "BIRT" and e.get("sort")), [9999]))
        note("I262552053123", "Added the two daughters named Eveline who died young (born 1902 and 1905), from the Carrick-on-Suir civil registers, making the ten children Sarah reported in 1911.")
    if "I262552053398" in d["people"]:
        P_ = d["people"]["I262552053398"]
        if not any(e["type"] == "DEAT" for e in P_["events"]):
            P_["events"].append(ev("DEAT", "Death", "1974", [1974, 0, 0], "Pembroke, Pembrokeshire, Wales"))
            note("I262552053398", "Death added: Cecil Townsend Carr, born 10 July 1896, died 1974 at Pembroke, Wales (England and Wales death index). The birth date differs by a year from the Irish registration; the unusual name makes the match likely but not certain.")

    # ---- Olivia Carr's great-grandparents, from fathers named in civil marriage registers (2026 research) ----
    def add_father(pid, fid, given, surname, child, why):
        if child in d["people"] and pid not in d["people"] and not d["people"][child]["famc"]:
            addp(pid, given, surname, "M", [])
            d["families"][fid] = {"id": fid, "husb": pid, "wife": None, "chil": [child], "events": []}
            d["people"][pid]["fams"].append(fid)
            d["people"][child]["famc"].append(fid)
            note(child, why)
    add_father("ICARRHENRYSR", "FCARRSR", "Henry", "Carr", "ICARRHENRY1828",
               "Father added: Henry Carr, named as the groom's father in the civil register of Henry's marriage at Abbeyleix on 6 December 1855.")
    add_father("IWARRENWILL", "FWARRENW", "William", "Warren", "ICARRMARYW",
               "Father added: William Warren, named as the bride's father in the civil register of Mary's marriage at Abbeyleix on 6 December 1855.")
    if "I262553837161" in d["people"]:
        jd = d["people"]["I262553837161"]
        for e in jd["events"]:
            if e["type"] == "BIRT" and e.get("date") == "1805":
                e.update(date="bef 1804", sort=[1803, 0, 0], place="Co. Kilkenny, Ireland")
                note("I262553837161", "Birth changed from '1805' to 'before 1804'. His son James was born about 1824 and Thomas about 1826, so John was very probably born in the 1790s or earlier. The Ancestry date had no source.")
            if e["type"] == "DEAT" and e.get("date") == "1850":
                e.update(date="aft 1849", sort=[1850, 0, 0], place="Raheen, Fiddown, Kilkenny, Ireland")
                note("I262553837161", "Death changed from '1850, Raheenarran' to 'after 1849'. John was still the occupier at Raheen in Griffith's Valuation (printed 1850), and no record of his death has yet been found. Two John Daniels died in Carrick-on-Suir district in the 1860s (1864, aged 82; 1866, aged 70); either could be him.")
    # Thomas Daniel's marriage, and a further son of John Daniel
    if "I262555174523" in d["people"] and "FDANTHOM1858" not in d["families"]:
        addp("IPOWERMARIA", "Maria", "Power", "F", [])
        d["families"]["FDANTHOM1858"] = {"id": "FDANTHOM1858", "husb": "I262555174523", "wife": "IPOWERMARIA", "chil": [],
                                        "events": [ev("MARR", "Marriage", "2 Aug 1858", [1858, 8, 2], "Kilmaganny, Kilkenny, Ireland")]}
        d["people"]["I262555174523"]["fams"].append("FDANTHOM1858")
        d["people"]["IPOWERMARIA"]["fams"].append("FDANTHOM1858")
        note("I262555174523", "Marriage added: Thomas Daniel, son of John Daniel, married Maria Power, daughter of George Power, at Kilmoganny on 2 August 1858 (civil register, Callan district).")
    if "F76" in d["families"] and "IDANSAMUEL" not in d["people"]:
        addp("IDANSAMUEL", "Samuel", "Daniel", "M", [])
        addp("IFLYNNMARY", "Mary", "Flynn", "F", [])
        d["families"]["FDANSAM1863"] = {"id": "FDANSAM1863", "husb": "IDANSAMUEL", "wife": "IFLYNNMARY", "chil": [],
                                       "events": [ev("MARR", "Marriage", "21 Jan 1863", [1863, 1, 21], "Fiddown, Kilkenny, Ireland")]}
        d["people"]["IDANSAMUEL"]["fams"].append("FDANSAM1863")
        d["people"]["IFLYNNMARY"]["fams"].append("FDANSAM1863")
        d["families"]["F76"]["chil"].append("IDANSAMUEL")
        d["people"]["IDANSAMUEL"]["famc"].append("F76")
        note("IDANSAMUEL", "Added as a probable son of John Daniel of Raheen: Samuel Daniel, son of John Daniel, married Mary Flynn, daughter of John Flynn, at Fiddown (John's parish) on 21 January 1863. Several John Daniels lived in south Kilkenny, so this link is likely rather than proven.")

    # ---- John Daniel's probable father and brother (tithe books, DNA, 2026 research) ----
    if "I262553837161" in d["people"] and "IDANHENRYSR" not in d["people"] and not d["people"]["I262553837161"]["famc"]:
        addp("IDANHENRYSR", "Henry", "Daniel", "M", [
            ev("BIRT", "Birth", "abt 1775", [1775, 0, 0], "Co. Kilkenny, Ireland"),
            ev("DEAT", "Death", "aft 1830", [1831, 0, 0], "Co. Kilkenny, Ireland")])
        addp("IDANHENRYJR", "Henry", "Daniel", "M", [
            ev("BIRT", "Birth", "abt 1810", [1810, 0, 0], "Co. Kilkenny, Ireland"),
            ev("DEAT", "Death", "1896", [1896, 0, 0], "Carrick-on-Suir district, Ireland")])
        addp("IDEACONELIZA", "Eliza", "Deacon", "F", [])
        d["families"]["FDANHENSR"] = {"id": "FDANHENSR", "husb": "IDANHENRYSR", "wife": None,
                                      "chil": ["I262553837161", "IDANHENRYJR"], "events": []}
        d["families"]["FDANHENJR"] = {"id": "FDANHENJR", "husb": "IDANHENRYJR", "wife": "IDEACONELIZA", "chil": [],
                                      "events": [ev("MARR", "Marriage", "1832", [1832, 0, 0], "Diocese of Ossory, Ireland")]}
        d["people"]["IDANHENRYSR"]["fams"].append("FDANHENSR")
        d["people"]["IDANHENRYJR"]["fams"].append("FDANHENJR")
        d["people"]["IDEACONELIZA"]["fams"].append("FDANHENJR")
        for k in ("I262553837161", "IDANHENRYJR"):
            d["people"][k]["famc"].append("FDANHENSR")
        note("I262553837161", "Probable father added: Henry Daniel (born about 1775), who held land at Raheenarran in 1830. This rests on the land records and on DNA (nine of John McCarthy's DNA matches descend from Henry Daniel junior, born about 1810), not on a baptism. Treat it as a strong working hypothesis.")

    # ---- Edward Boyle: very probably Sub-Constable Edward Boyle, killed at Carrickshock (2026 research) ----
    if "I262553837179" in d["people"]:
        eb = d["people"]["I262553837179"]
        if not any(e["type"] == "DEAT" for e in eb["events"]):
            eb["events"].append(ev("DEAT", "Death", "14 Dec 1831", [1831, 12, 14], "Carrickshock, near Hugginstown, Kilkenny, Ireland"))
            eb["events"].append({"type": "OCCU", "label": "Occupation", "value": "Sub-constable, Leinster Constabulary", "date": "1831", "sort": [1831, 12, 0], "place": "Co. Kilkenny, Ireland"})
            note("I262553837179", "Death added: very probably the Sub-Constable Edward Boyle of the Leinster Constabulary who was killed at Carrickshock on 14 December 1831. The identification rests on the name, the occupation ('Policeman' in his daughter's 1853 marriage register), the place and the dates; no record yet links the two directly.")

    # ---- Findings from Ancestry record hints, December 2026 ----
    def addfam(fid, h, w, date, sort, place, kids=()):
        if fid in d["families"]: return
        d["families"][fid] = {"id": fid, "husb": h, "wife": w, "chil": list(kids),
                              "events": [ev("MARR", "Marriage", date, sort, place)] if date or place else []}
        for x in (h, w):
            if x: d["people"][x]["fams"].append(fid)
        for k in kids: d["people"][k]["famc"].append(fid)
    def addev(pid, e):
        if pid in d["people"] and not any(x["type"] == e["type"] and x.get("date") == e.get("date") for x in d["people"][pid]["events"]):
            d["people"][pid]["events"].append(e)
    # Michael Ahern's wife Eleanor and the twin daughters (1901 census)
    if "F68" in d["families"] and not d["families"]["F68"]["wife"]:
        addp("IAHERNELEANOR", "Eleanor", "", "F", [ev("BIRT", "Birth", "abt 1845", [1845, 0, 0], "Co. Cork, Ireland"),
            ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Market Quay, Youghal, Cork, Ireland")])
        d["families"]["F68"]["wife"] = "IAHERNELEANOR"; d["people"]["IAHERNELEANOR"]["fams"].append("F68")
        addp("IAHERNMARY1883", "Mary", "Ahern", "F", [ev("BIRT", "Birth", "abt 1883", [1883, 0, 0], "Co. Cork, Ireland"),
            ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Market Quay, Youghal, Cork, Ireland")])
        d["families"]["F68"]["chil"].append("IAHERNMARY1883"); d["people"]["IAHERNMARY1883"]["famc"].append("F68")
        addev("I262553312930", {"type": "OCCU", "label": "Occupation", "value": "Draper", "date": "1901", "sort": [1901, 3, 31], "place": "Market Quay, Youghal, Cork, Ireland"})
        note("I262553312930", "Wife added: Eleanor, 56, a draper like her husband, in the 1901 census at Market Quay, Youghal, with their daughters Bridget and Mary, both 18. Her maiden name is not yet known.")
    # Michael Ahern's two marriages (civil marriage indexes, Youghal; images not yet read)
    if "IAHERNELEANOR" in d["people"] and "FAHERN1868" not in d["families"]:
        el = d["people"]["IAHERNELEANOR"]
        el["given"], el["surname"] = "Helena (Eleanor)", "Loughlin"
        addev("IAHERNELEANOR", ev("DEAT", "Death", "1908", [1908, 0, 0], "Youghal, Cork, Ireland"))
        if not d["families"]["F68"]["events"]:
            d["families"]["F68"]["events"] = [ev("MARR", "Marriage", "26 Oct 1893", [1893, 10, 26], "Youghal, Cork, Ireland")]
        addp("IONEILLKATE", "Catherine (Kate)", "O'Neill", "F", [])
        kids = [k for k in d["families"]["F68"]["chil"] if k in ("I262552054143", "IAHERNMARY1883")]
        for k in kids:
            d["families"]["F68"]["chil"].remove(k); d["people"][k]["famc"].remove("F68")
        addfam("FAHERN1868", "I262553312930", "IONEILLKATE", "26 Jan 1868", [1868, 1, 26], "Youghal, Cork, Ireland", kids)
        # The 1868 register entry (read by John McCarthy, Dec 2026)
        addp("IAHERNMICHSR", "Michael", "Ahern", "M", [{"type": "OCCU", "label": "Occupation", "value": "Farmer", "date": "1868", "sort": [1868, 1, 26]}])
        addp("IONEILLEDMUND", "Edmund", "O'Neill", "M", [])
        d["families"]["FAHERNSR"] = {"id": "FAHERNSR", "husb": "IAHERNMICHSR", "wife": None, "chil": ["I262553312930"], "events": []}
        d["people"]["IAHERNMICHSR"]["fams"].append("FAHERNSR"); d["people"]["I262553312930"]["famc"].append("FAHERNSR")
        d["families"]["FONEILLED"] = {"id": "FONEILLED", "husb": "IONEILLEDMUND", "wife": None, "chil": ["IONEILLKATE"], "events": []}
        d["people"]["IONEILLEDMUND"]["fams"].append("FONEILLED"); d["people"]["IONEILLKATE"]["famc"].append("FONEILLED")
        addev("I262553312930", {"type": "OCCU", "label": "Occupation", "value": "Shipwright", "date": "1868", "sort": [1868, 1, 26], "place": "The Strand, Youghal, Cork, Ireland"})
        addev("IONEILLKATE", {"type": "OCCU", "label": "Occupation", "value": "Shop assistant", "date": "1868", "sort": [1868, 1, 26], "place": "Grattan Street, Youghal, Cork, Ireland"})
        # The 1893 register entry (read by John McCarthy, Dec 2026)
        el.setdefault("aka", []).append("Helena Bracken")
        addev("IAHERNELEANOR", {"type": "OCCU", "label": "Occupation", "value": "Shopkeeper", "date": "26 Oct 1893", "sort": [1893, 10, 26], "place": "Youghal, Cork, Ireland"})
        addp("ILOUGHLINEDW", "Edward", "Loughlin", "M", [ev("DEAT", "Death", "bef 1893", [1893, 0, 0])])
        d["families"]["FLOUGHLIN"] = {"id": "FLOUGHLIN", "husb": "ILOUGHLINEDW", "wife": None, "chil": ["IAHERNELEANOR"], "events": []}
        d["people"]["ILOUGHLINEDW"]["fams"].append("FLOUGHLIN"); d["people"]["IAHERNELEANOR"]["famc"].append("FLOUGHLIN")
        note("I262553312930", "Married twice, both times in the Catholic chapel at Youghal: to Kate O'Neill in January 1868 (as a bachelor, son of Michael Ahern, farmer), and to Helena Bracken alias Loughlin, a widow and shopkeeper, on 26 October 1893 (as a widower, son of Michael Ahern, deceased). Helena is the 'Eleanor' of the 1901 census, so Bridget and Mary, born about 1882-83, were very probably Kate's daughters and Helena their stepmother. Register entries read by John McCarthy.")

    # Patrick Kickham and Bridget Ahern: 1910 register entry no. 242 (read from the image, Dec 2026)
    if "F3" in d["families"] and not d["families"]["F3"]["events"]:
        d["families"]["F3"]["events"].append(ev("MARR", "Marriage", "6 Sep 1910", [1910, 9, 6], "Youghal, Cork, Ireland"))
        addev("I262552054140", {"type": "OCCU", "label": "Occupation", "value": "Accountant", "date": "6 Sep 1910", "sort": [1910, 9, 6], "place": "Youghal, Cork, Ireland"})
        note("I262552054140", "Marriage added from the civil register (Youghal, 1910, no. 242): married Bridget Ahern in the Catholic church of Youghal on 6 September 1910. Both of full age and living in Youghal; he an accountant, bachelor, son of John Kickham, shopkeeper; she a spinster, daughter of Michael Ahern, shopkeeper. Witnesses Michael Hennessy and Mary Ahern; officiant D. Keller, P.P.")

    # Bridget's civil birth entry, Youghal 1882 (cibi-11905252)
    if "I262552054143" in d["people"] and not any(e.get("date") == "24 Apr 1882" for e in d["people"]["I262552054143"]["events"]):
        for e in d["people"]["I262552054143"]["events"]:
            if e["type"] == "BIRT": e.update(date="24 Apr 1882", sort=[1882, 4, 24], place="Strand Street, Youghal, Cork, Ireland")
        addev("I262553312930", {"type": "OCCU", "label": "Occupation", "value": "Ship carpenter", "date": "1882", "sort": [1882, 0, 0], "place": "Strand Street, Youghal, Cork, Ireland"})
        note("I262552054143", "Birth and mother proven by her civil birth entry (Youghal, 1882, cibi-11905252): father Michael Aherne, ship carpenter, Strand Street; mother Kate Ahern formerly O'Neill. Born 24 April 1882 in Strand Street, Youghal; birth moved from 'about 1883, Co. Cork'.")

    # Kate Ahern (O'Neill)'s civil death entry, Youghal 1892 (read by John McCarthy, Dec 2026)
    if "IONEILLKATE" in d["people"] and not any(e["type"] == "DEAT" for e in d["people"]["IONEILLKATE"]["events"]):
        addev("IONEILLKATE", ev("BIRT", "Birth", "abt 1846", [1846, 0, 0]))
        addev("IONEILLKATE", {"type": "OCCU", "label": "Occupation", "value": "Shopkeeper", "date": "17 Aug 1892", "sort": [1892, 8, 17], "place": "Market Square, Youghal, Cork, Ireland"})
        addev("IONEILLKATE", ev("DEAT", "Death", "17 Aug 1892", [1892, 8, 17], "Market Square, Youghal, Cork, Ireland"))
        note("IONEILLKATE", "Death added from the civil register (Youghal, 1892): Kate Ahern, married, 46, shopkeeper, died 17 August 1892 at Market Square of apoplexy (a few hours); informant Michael Ahern, husband, present at death, Market Square. Birth estimated from her age.")

    # Mary Ahern, Bridget's twin: same register page (cibi-11584897), read by John McCarthy
    if "IAHERNMARY1883" in d["people"]:
        for e in d["people"]["IAHERNMARY1883"]["events"]:
            if e["type"] == "BIRT" and e.get("date") == "abt 1883":
                e.update(date="24 Apr 1882", sort=[1882, 4, 24], place="Strand Street, Youghal, Cork, Ireland")
                note("IAHERNMARY1883", "Birth from the civil register (Youghal, 1882, cibi-11584897): Bridget's twin, entered on the same page, father Michael Ahern(e), ship carpenter, Strand Street; mother Kate formerly O'Neill.")

    # Mary Walsh Kickham's probable parents: Ballyneale baptism 28 Sep 1842 (register read by John McCarthy, Dec 2026)
    if "I262552579585" in d["people"] and "FWALSHMARA" not in d["families"]:
        addp("IWALSHMICHAEL", "Michael", "Walsh", "M", [ev("DEAT", "Death", "bef 1866", [1866, 0, 0])])
        addp("IMARAMARGARET", "Margaret", "Mara", "F", [])
        addfam("FWALSHMARA", "IWALSHMICHAEL", "IMARAMARGARET", None, None, None, ["I262552579585"])
        addev("I262552579585", {"type": "BAPM", "label": "Baptism", "date": "28 Sep 1842", "sort": [1842, 9, 28], "place": "Ballyneale, Tipperary, Ireland", "note": "Probable: Mary, daughter of Michael Walsh and Margaret Mara; sponsors Thomas Walsh and Mary Quinn"})
        addp("IWALSHBRIDGET1845", "Bridget", "Walsh", "F", [{"type": "BAPM", "label": "Baptism", "date": "4 Feb 1845", "sort": [1845, 2, 4], "place": "Ballyneale, Tipperary, Ireland"}])
        d["families"]["FWALSHMARA"]["chil"].append("IWALSHBRIDGET1845"); d["people"]["IWALSHBRIDGET1845"]["famc"].append("FWALSHMARA")
        note("I262552579585", "Probable parents added: Michael Walsh and Margaret Mara (O'Meara), from the Ballyneale baptism of Mary Walsh on 28 September 1842 (sponsors Thomas Walsh and Mary Quinn). Not proven: the entry gives no townland, and the 1901 census says she was born in Co. Kilkenny.")

    # Kate McCarthy was Catherine Dillon (Kilfinane Catholic registers)
    if "I262552335905" in d["people"] and "IMCCMARIA1857" not in d["people"]:
        k = d["people"]["I262552335905"]
        k["surname"] = "Dillon"
        for e in k["events"]:
            if e["type"] == "BIRT": e["date"], e["sort"] = "abt 1835", [1835, 0, 0]
        fam = k["fams"][0]
        if not d["families"][fam]["events"]:
            d["families"][fam]["events"] = [ev("MARR", "Marriage", "26 Jan 1856", [1856, 1, 26], "Kilfinane, Limerick, Ireland")]
        addp("IMCCMARIA1857", "Maria", "McCarthy", "F", [ev("BAPM", "Baptism", "23 Mar 1857", [1857, 3, 23], "Kilfinane, Limerick, Ireland")])
        addp("IMCCELLEN1871", "Ellen", "McCarthy", "F", [ev("BIRT", "Birth", "26 Sep 1871", [1871, 9, 26], "Kilfinane, Limerick, Ireland")])
        ch = d["families"][fam]["chil"]
        ch[:0] = ["IMCCMARIA1857"]; ch.append("IMCCELLEN1871")
        for x in ("IMCCMARIA1857", "IMCCELLEN1871"): d["people"][x]["famc"].append(fam)
        note("I262552335905", "Maiden name found: Catherine (Kate) Dillon. John McCarthy married Catherine Dillon at Kilfinane on 26 January 1856 (Catholic parish register), and the same couple had Maria baptised in 1857, Thomas on 21 October 1867 and Ellen born in 1871. Birth moved from 'about 1846' (from her age of 55 in 1901) to about 1835, since she married in 1856.")

    # William Edward Daniel died in Victoria, Australia
    if "I262553836720" in d["people"]:
        addev("I262553836720", ev("DEAT", "Death", "26 Jul 1898", [1898, 7, 26], "Alberton, Victoria, Australia"))
        addev("I262553836720", ev("PROB", "Probate", "3 Oct 1898", [1898, 10, 3], "Victoria, Australia"))
        note("I262553836720", "Death added: William Edward Daniel died at Alberton, Victoria, on 26 July 1898; the Victorian death index names his parents as James Daniel and (Anne) Boyle. Probate was granted on 3 October 1898.")
    # James Daniel junior: baptism index gives 23 May 1869
    if "I262553955285" in d["people"]:
        for e in d["people"]["I262553955285"]["events"]:
            if e["type"] == "BIRT" and e.get("date") == "3 May 1869":
                e.update(date="23 May 1869", sort=[1869, 5, 23])
                note("I262553955285", "Birth date corrected from 3 May to 23 May 1869, as in the Kilmoganny baptism index (RootsIreland, via Ancestry) and Valerie Daniels' notes.")
    # William Warren Carr junior: Pembrokeshire
    if "I262552053401" in d["people"] and "FCARRWWJ1939" not in d["families"]:
        addp("IJAMESALICEM", "Alice M.", "James", "F", [])
        addfam("FCARRWWJ1939", "I262552053401", "IJAMESALICEM", "Apr 1939", [1939, 4, 0], "Haverfordwest, Pembrokeshire, Wales")
        addev("I262552053401", ev("RESI", "Residence", "1945", [1945, 0, 0], "Pembroke, Pembrokeshire, Wales"))
        addev("I262552053401", ev("DEAT", "Death", "1 Dec 1981", [1981, 12, 1], "Pembroke, Pembrokeshire, Wales"))
        addev("I262552053401", ev("BURI", "Burial", "7 Dec 1981", [1981, 12, 7], "Pembrokeshire, Wales"))
        note("I262552053401", "Added from English and Welsh indexes: married Alice M. James at Haverfordwest in the April–June quarter of 1939; living at Pembroke in 1945; died 1 December 1981 (registered at Pembroke, born 25 February 1904) and buried 7 December 1981.")
    # Thomas Daniel's second marriage, 1866
    if "I262555174523" in d["people"] and "FDANTHOM1866" not in d["families"]:
        addp("INORWOODELIZA", "Eliza", "Norwood", "F", [])
        addfam("FDANTHOM1866", "I262555174523", "INORWOODELIZA", "26 Jun 1866", [1866, 6, 26], "Fiddown, Kilkenny, Ireland")
        note("I262555174523", "Second marriage added: Thomas Daniell, son of John Daniell, married Eliza Norwood in Fiddown church on 26 June 1866 (marriage index; the bride's name is indexed as 'Elira'). In 1901 Thomas was at Blackbog with his wife Eliza.")
    # Abraham Daniel (born about 1832), another son of John Daniel
    if "I262555174524" in d["people"] and "FDANABR1859" not in d["families"]:
        addp("IMCCULLAGHMARY", "Mary", "McCullagh", "F", [])
        addfam("FDANABR1859", "I262555174524", "IMCCULLAGHMARY", "1 Feb 1859", [1859, 2, 1], "Ballinamara, Kilkenny, Ireland")
        addev("I262555174524", ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Rahelty, Ballinamara, Kilkenny, Ireland"))
        note("I262555174524", "Marriage added: Abraham Daniel, son of John Daniel, married Mary McCullagh at Ballinamara on 1 February 1859. In 1901 he farmed at Rahelty in the same parish.")
    # 1926 census residences
    for pid in ("I262552053123", "I262552053008", "I262552053399"):
        addev(pid, ev("RESI", "Residence", "1926", [1926, 4, 18], "Raheenarran, Boolyglass, Kilkenny, Ireland"))
    addev("I262553955276", ev("RESI", "Residence", "1926", [1926, 4, 18], "Mount Oliver, Rathsaran, Laois, Ireland"))
    addev("I262553836810", ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Newtown, Kilculliheen, Kilkenny, Ireland"))
    addev("I262553955283", ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "Blackbog, Boolyglass, Kilkenny, Ireland"))

    # ---- Fitzgerald / Byrne findings, 10 Dec 2026 (Griffith's 1852, 1901 census, death registers read by John McCarthy) ----
    if "I262553311260" in d["people"] and "IBYRNEBRIDGET" not in d["people"]:
        addp("IBYRNEBRIDGET", "Bridget", "Byrne", "F", [
            ev("BIRT", "Birth", "abt 1851", [1851, 0, 0], "Kilworth, Co Cork, Ireland"),
            ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Mortlestown, Ardpatrick, Limerick, Ireland"),
            ev("DEAT", "Death", "2 Nov 1927", [1927, 11, 2], "Kilfinane, Limerick, Ireland")])
        fam = d["people"]["I262553311260"]["fams"][0]
        d["families"][fam]["chil"].append("IBYRNEBRIDGET"); d["people"]["IBYRNEBRIDGET"]["famc"].append(fam)
        note("IBYRNEBRIDGET", "Added from the 1901 census (sister of Catherine Fitzgerald, Mortlestown) and her death register (Kilfinane, 2 Nov 1927; informant Thomas P. McCarthy, grand-nephew).")
        addev("I262553311972", ev("RESI", "Residence", "1852", [1852, 0, 0], "Mortlestown, Ardpatrick, Limerick, Ireland"))
        addev("I262553311260", ev("RESI", "Residence", "1852", [1852, 0, 0], "Graigue, Kilworth, Cork, Ireland"))
        addev("I262552326857", ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Mortlestown, Ardpatrick, Limerick, Ireland"))

    # ---- Eugene Byrne's family from the Glanworth & Ballindangan Catholic registers (Ancestry index), 10 Dec 2026 ----
    if "I262553311260" in d["people"] and "ICALLAGHANBRIDGET" not in d["people"]:
        fam = d["people"]["I262553311260"]["fams"][0]
        addp("ICALLAGHANBRIDGET", "Bridget", "Callaghan", "F", [])
        d["families"][fam]["wife"] = "ICALLAGHANBRIDGET"; d["people"]["ICALLAGHANBRIDGET"]["fams"].append(fam)
        G = "Glanworth and Ballindangan, Cork, Ireland"
        for pid, given, date, sort in [("IBYRNEJOHN1838", "John", "11 Jan 1838", [1838, 1, 11]),
                                       ("IBYRNEALICE1839", "Alice", "4 Nov 1839", [1839, 11, 4]),
                                       ("IBYRNEDAVID1841", "David", "30 Jun 1841", [1841, 6, 30]),
                                       ("IBYRNEMARGARET1849", "Margaret", "4 Apr 1849", [1849, 4, 4])]:
            addp(pid, given, "Byrne", "M" if given in ("John", "David") else "F", [ev("BAPM", "Baptism", date, sort, G)])
            d["families"][fam]["chil"].append(pid); d["people"][pid]["famc"].append(fam)
        b = d["people"]["IBYRNEBRIDGET"]
        b["events"] = [e for e in b["events"] if e["type"] != "BIRT"] + [
            ev("BAPM", "Baptism", "14 Sep 1850", [1850, 9, 14], G),
            ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "Killally East, Kilworth, Cork, Ireland")]
        addev("I262552326857", {"type": "BAPM", "label": "Baptism", "date": "12 Feb 1845", "sort": [1845, 2, 12], "place": G,
              "note": "Probable: Catharina, daughter of 'Ed' [Eugene] Byrne and Bridget Callaghan, of Gortnahown"})
        addev("I262553311260", ev("RESI", "Residence", "1845", [1845, 2, 12], "Gortnahown, Glanworth, Cork, Ireland"))
        note("ICALLAGHANBRIDGET", "Named as the mother in the baptisms of Bridget (1850) and Catharina (1845) Byrne, Glanworth and Ballindangan Catholic registers (Ancestry index).")

    # ---- Registers read by John McCarthy, 10 Dec 2026 (evening): Hannah Byrne Barry, Edmund O'Neill ----
    if "I262553311262" in d["people"] and "IBARRYTIMOTHY" not in d["people"]:
        addp("IBARRYTIMOTHY", "Timothy", "Barry", "M", [ev("OCCU", "Occupation", "1866", [1866, 8, 23], "Ballylegan, Kilworth, Cork, Ireland")])
        addp("IBARRYDAVID1866", "David", "Barry", "M", [
            ev("BIRT", "Birth", "23 Aug 1866", [1866, 8, 23], "Ballylegan, Kilworth, Cork, Ireland"),
            ev("OCCU", "Occupation", "2 Apr 1911", [1911, 4, 2], "Killally East, Kilworth, Cork, Ireland")])
        addfam("FBARRYBYRNE", "IBARRYTIMOTHY", "I262553311262", None, None, None, ["IBARRYDAVID1866"])
        note("IBARRYDAVID1866", "Civil birth register, Kilworth district, 1866 (read by John McCarthy): David, born 23 Aug 1866 at Ballylegan; father Timothy Barry, farmer, Ballylegan; mother Hanna Barry formerly Byrne. Physician and surgeon, living at Killally East with his aunt Bridget Byrne in 1911.")
    if "IONEILLEDMUND" in d["people"] and "IONEILLPHILIP" not in d["people"]:
        addev("IONEILLEDMUND", ev("DEAT", "Death", "7 Aug 1889", [1889, 8, 7], "Ballycarnane, Killeagh, Cork, Ireland"))
        addev("IONEILLEDMUND", ev("BIRT", "Birth", "abt 1809", [1809, 0, 0], "Co Cork, Ireland"))
        addp("IMCCARTHYMARY_ON", "Mary", "McCarthy", "F", [])
        f = d["families"]["FONEILLED"]
        if not f.get("wife"):
            f["wife"] = "IMCCARTHYMARY_ON"; d["people"]["IMCCARTHYMARY_ON"]["fams"].append("FONEILLED")
        addp("IONEILLPHILIP", "Philip", "O'Neill", "M", [ev("RESI", "Residence", "1889", [1889, 8, 7], "Mountbell, Killeagh, Cork, Ireland")])
        f["chil"].append("IONEILLPHILIP"); d["people"]["IONEILLPHILIP"]["famc"].append("FONEILLED")
        note("IONEILLEDMUND", "Probable identification: Edmond O'Neill, farmer, married, died 7 Aug 1889 at Ballycarnane, Killeagh, aged 80 (Youghal district; informant his son Philip O'Neill of Mount Belle (Mountbell, the next townland), present at death; register read by John McCarthy). Wife Mary McCarthy and son Philip from a Catholic baptism of Philip, son of Edmund Neile and Mary McCarthy (sponsors Philip Neile and Margaret McCarthy).")

    # ---- Edmund O'Neill's family, Killeagh (Ancestry Catholic index, Griffith's, tithe, 1901 census; 10 Dec 2026) ----
    if "IONEILLEDMUND" in d["people"] and "IONEILLELLEN_PH" not in d["people"]:
        addev("IONEILLEDMUND", ev("RESI", "Residence", "1853", [1853, 0, 0], "Ballycarnane, Killeagh, Cork, Ireland"))
        addev("IONEILLEDMUND", {"type": "OCCU", "label": "Occupation", "value": "Farmer", "date": "1853", "sort": [1853, 0, 0], "place": "Ballycarnane, Killeagh, Cork, Ireland"})
        addev("IONEILLEDMUND", ev("BURI", "Burial", "Aug 1889", [1889, 8, 8], "The Hill Cemetery, Ballymacoda, Cork, Ireland"))
        note("IONEILLEDMUND", "Griffith's Valuation (parish of Killeagh, printed 1853): 'Edward O'Neill' held house, offices and land at Ballycarnane, 41a 2r 9p, from John Courtney (land £38 5s, buildings £1 15s, total £40). The valuation calls him Edward; Ancestry's index of his son James's 1850 baptism also says Edward, but the register itself has Edmund. He died on the same farm in 1889, and his son Philip had it in 1901. Burial at The Hill Cemetery, Ballymacoda, from Find a Grave memorial 282268823 (no photograph or inscription). Not him: the Edmond O'Neill of Kilcraheen and Barnfield, Ightermurragh (Griffith's 1853; tithe 1833 'Kilcurriheen'), who was probably the Edmund Neile married to Mary Halloran in Ballymacoda parish. Another Ancestry tree gives his birth as 30 Sep 1810 at Ferry, Aghada, son of Philip O'Neill and Catherine Henebry; no record has been found to support it.")
        addev("IONEILLPHILIP", ev("BAPM", "Baptism", "8 Aug 1839", [1839, 8, 8], "Killeagh, Cork, Ireland"))
        addev("IONEILLPHILIP", ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Ballycarnane, Killeagh, Cork, Ireland"))
        addev("IONEILLPHILIP", {"type": "OCCU", "label": "Occupation", "value": "Farmer", "date": "31 Mar 1901", "sort": [1901, 3, 31], "place": "Ballycarnane, Killeagh, Cork, Ireland"})
        note("IONEILLPHILIP", "Baptised at Killeagh on 8 Aug 1839, son of Edmund Neile and Mary McCarthy; sponsors Philip Neile and Margaret McCarthy (Ancestry index 6043067; register read by John McCarthy). In 1901 he was 61, a farmer at Ballycarnane, Killeagh, married, Roman Catholic, speaking Irish and English, with his wife Ellen (55) and sons Michael (23) and John (21).")
        addev("IONEILLPHILIP", ev("DEAT", "Death", "14 Aug 1911", [1911, 8, 14], "Ballycarnane, Killeagh, Cork, Ireland"))
        addev("IONEILLPHILIP", ev("BURI", "Burial", "1911", [1911, 8, 0], "Killeagh, Cork, Ireland"))
        note("IONEILLPHILIP", "Death proven by the civil register (Youghal district, 1911, no. 218; read by John McCarthy): Philip O'Neill died at Ballycarnane on 14 Aug 1911, widower, 72, farmer; morbus cordis and cardiac failure, one month, certified; informant John O'Neill, son, present at death, Ballycarnane; registered 26 Aug 1911. Burial at Killeagh from the Ireland Gravestone Index and Find a Grave (Ancestry hints).")
        addp("IONEILLELLEN_PH", "Ellen", "Kelleher", "F", [ev("BIRT", "Birth", "abt 1846", [1846, 0, 0], "Co Cork, Ireland"), ev("DEAT", "Death", "bef Aug 1911", [1911, 0, 0], None)])
        addp("IONEILLMICHAEL1878", "Michael", "O'Neill", "M", [ev("BIRT", "Birth", "abt 1878", [1878, 0, 0], "Co Cork, Ireland"), ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Ballycarnane, Killeagh, Cork, Ireland")])
        addp("IONEILLJOHN1880", "John", "O'Neill", "M", [ev("BIRT", "Birth", "abt 1880", [1880, 0, 0], "Co Cork, Ireland"), ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Ballycarnane, Killeagh, Cork, Ireland")])
        addfam("FONEILLPHILIP", "IONEILLPHILIP", "IONEILLELLEN_PH", "1873", [1873, 0, 0], "Youghal, Cork, Ireland", ["IONEILLMICHAEL1878", "IONEILLJOHN1880"])
        note("IONEILLELLEN_PH", "Wife of Philip O'Neill of Ballycarnane, Killeagh; 55 in the 1901 census. Maiden name Kelleher (spelt Kellehre, Keleher) from the Catholic baptism index entries for her children, as Ancestry hints; a Philip O'Neill married in Youghal registration district in 1873 (civil marriage index). Neither entry has been read in full.")
        f = d["families"]["FONEILLED"]
        addp("IONEILLMARYANNE", "Mary Anne", "O'Neill", "F", [ev("BAPM", "Baptism", "20 Feb 1846", [1846, 2, 20], "Killeagh, Cork, Ireland")])
        addp("IMOANEWILLIAM", "William", "Moane", "M", [])
        addfam("FMOANE1874", "IMOANEWILLIAM", "IONEILLMARYANNE", "25 Apr 1874", [1874, 4, 25], "Youghal, Cork, Ireland", [])
        note("IONEILLMARYANNE", "Married William Moane at Youghal (Catholic register) on 25 Apr 1874, daughter of Edmond O'Neill and Mary McCarthy (Ancestry index 9272564). Probably the Mary baptised at Killeagh on 20 Feb 1846, daughter of Edmund Neile and Mary McCarthy (Ancestry index 6044400); not proven to be the same girl.")
        addp("IONEILLJAMES1850", "James", "O'Neill", "M", [ev("BAPM", "Baptism", "Dec 1850", [1850, 12, 0], "Killeagh, Cork, Ireland")])
        note("IONEILLJAMES1850", "Killeagh Catholic baptism, December 1850 (register read by John McCarthy): James, son of Edmund O'Neile and Mary McCarthy; sponsors Michael [surname unclear] and Julia Neile; baptised by Mr Power. Ancestry's index misreads the child as 'Geo?' and the father as 'Edward' (record 6045055). The day is cut off at the page edge. Another Ancestry tree gives him as born 1 Dec 1850 at Killeagh and died 1 Oct 1922 at Kinsale (not checked).")
        for k in ("IONEILLMARYANNE", "IONEILLJAMES1850"):
            f["chil"].append(k); d["people"][k]["famc"].append("FONEILLED")
        note("IONEILLKATE", "Her 1868 Catholic marriage entry at Youghal names her parents as Edmond O'Neil and Mary McCarthy and her residence as Grattan Street (Ancestry index 9271952). Find a Grave lists Kate O'Neill Ahern, died 17 Aug 1891 [the civil register says 1892], at The Hill Cemetery, Ballymacoda, the same burial ground as her father (memorial 282268824).")
        addev("IONEILLKATE", ev("BURI", "Burial", "1892", [1892, 8, 0], "The Hill Cemetery, Ballymacoda, Cork, Ireland"))

    # ---- The Lyndons of Gortrush, Fiddown (Griffith's, civil and census records, FamilySearch; 10 Dec 2026) ----
    if "I262557480178" in d["people"] and "ILYNDONMARY1845" not in d["people"]:
        addev("I262557480178", ev("RESI", "Residence", "1850", [1850, 0, 0], "Gortrush, Fiddown, Kilkenny, Ireland"))
        addev("I262557480178", {"type": "OCCU", "label": "Occupation", "value": "Farmer", "date": "1850", "sort": [1850, 0, 0], "place": "Gortrush, Fiddown, Kilkenny, Ireland"})
        addev("I262557480178", ev("BIRT", "Birth", "abt 1814", [1814, 0, 0], "Co Kilkenny, Ireland"))
        addev("I262557480178", ev("DEAT", "Death", "28 May 1878", [1878, 5, 28], "Gortrush, Fiddown, Kilkenny, Ireland"))
        note("I262557480178", "Griffith's Valuation (Fiddown, printed 1850): John Linden held house, offices and land at Gortrush, 24a 3r 28p, from the Earl of Bessborough (land £22 10s, buildings £4 15s, total £27 5s), one of four Linden holdings there (William, Charles, John, George). Named as father, a farmer of Gortrush, at the marriages of his daughters Margaret (1860) and Mary (1868) in Fiddown Church. Death from the civil register (Piltown, Carrick-on-Suir district, 1878, no. 430; read by John McCarthy): John Lynden died at Gortrush on 28 May 1878, married, 64, farmer; pneumonia seven days, certified; informant Ellen Lynden, her mark, present at death, Gortrush; registered 10 June 1878.")
        addp("ILYNDONMARY1845", "Mary", "Lyndon", "F", [ev("BIRT", "Birth", "abt 1845", [1845, 0, 0], "Fiddown, Kilkenny, Ireland"),
            ev("RESI", "Residence", "1911", [1911, 4, 2], "Ballytobin, Kilkenny, Ireland")])
        addp("IPROCTORWILLIAM", "William", "Proctor", "M", [ev("BIRT", "Birth", "abt 1839", [1839, 0, 0], None)])
        addfam("FPROCTOR1868", "IPROCTORWILLIAM", "ILYNDONMARY1845", "19 Feb 1868", [1868, 2, 19], "Fiddown, Kilkenny, Ireland", [])
        d["families"]["F74"]["chil"].append("ILYNDONMARY1845"); d["people"]["ILYNDONMARY1845"]["famc"].append("F74")
        note("ILYNDONMARY1845", "Married William Proctor, 29, son of John Proctor, in Fiddown Church on 19 Feb 1868; she was 23, daughter of John Lynden (civil marriage, Carrick-on-Suir district; FamilySearch transcription QGV8-RBJK). Their children, from civil births and the FamilySearch shared tree: John (1868), Robert (1870), Sarah Agnes (1873), Simon (1873), Richard (1875), Frances (1877) and Margaret (1880). Robert and Sarah later married in Ontario. She was living at Ballytobin, Co. Kilkenny, in 1911 (FamilySearch tree GC3W-QYT).")
        addev("I262557103916", ev("RESI", "Residence", "1860", [1860, 3, 29], "Gortrush, Fiddown, Kilkenny, Ireland"))

    # ---- Lyndon registers read by John McCarthy, 10 Dec 2026 (night) ----
    if "I262557480178" in d["people"] and "ILYNDONELLEN" not in d["people"]:
        addp("ILYNDONELLEN", "Ellen", "", "F", [])
        f74 = d["families"]["F74"]; f74["wife"] = "ILYNDONELLEN"; d["people"]["ILYNDONELLEN"]["fams"].append("F74")
        note("ILYNDONELLEN", "Wife of John Lyndon of Gortrush: she registered his death in 1878 as 'Ellen Lynden', present at death, signing with her mark; he was then married. Her maiden name is not known, and she is taken to be the mother of his children (Margaret about 1839 to John about 1857) though no record yet says so.")
        addp("ILYNDONSARAH", "Sarah", "Lyndon", "F", [ev("BIRT", "Birth", "abt 1853", [1853, 0, 0], "Gortrush, Fiddown, Kilkenny, Ireland"),
            ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Gortrush, Fiddown, Kilkenny, Ireland")])
        addp("IWILLIAMSJOHNHENRY", "John Henry", "Williams", "M", [{"type": "OCCU", "label": "Occupation", "value": "Gardener", "date": "1877", "sort": [1877, 12, 19], "place": "Knocktopher, Kilkenny, Ireland"}])
        addfam("FWILLIAMS1877", "IWILLIAMSJOHNHENRY", "ILYNDONSARAH", "19 Dec 1877", [1877, 12, 19], "Piltown, Kilkenny, Ireland", [])
        note("ILYNDONSARAH", "Married John Henry Williams in Piltown Church (parish of Fiddown) by licence on 19 Dec 1877 (civil register, Carrick-on-Suir district, no. 86; read by John McCarthy): both of full age; he a bachelor and gardener of Knocktopher, son of John Williams, farmer; she a spinster of Gortrush, daughter of John Lyndon, farmer. Witnesses Alexander McKinley and Anne Lyndon. In 1901 she was 48, married, living at Gortrush with her brother John.")
        addp("ILYNDONJOHN1857", "John", "Lyndon", "M", [ev("BIRT", "Birth", "abt 1857", [1857, 0, 0], "Gortrush, Fiddown, Kilkenny, Ireland"),
            ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "Gortrush, Fiddown, Kilkenny, Ireland"), ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "Gortrush, Fiddown, Kilkenny, Ireland")])
        note("ILYNDONJOHN1857", "Farmer at Gortrush, single, Church of Ireland: head of the house in 1901 (44, with his sisters Sarah Williams and Annie Keeffe and his nephew Joseph Doherty) and in 1911 (54, with his sister Ann). Very probably the John Lyndon who witnessed the Kennington weddings of 1904.")
        addp("ILYNDONANN", "Ann (Anne)", "Lyndon", "F", [ev("BIRT", "Birth", "abt 1855", [1855, 0, 0], "Gortrush, Fiddown, Kilkenny, Ireland"), ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "Gortrush, Fiddown, Kilkenny, Ireland")])
        note("ILYNDONANN", "Witness, as Anne Lyndon, to her sister Sarah's marriage in 1877; living with her brother John at Gortrush in 1911, aged 56, single. The 'Annie Keeffe', 46, married, listed as John's sister in 1901 may be her under a mistaken surname, or another sister.")
        for k in ("ILYNDONSARAH", "ILYNDONJOHN1857", "ILYNDONANN"):
            d["families"]["F74"]["chil"].append(k); d["people"][k]["famc"].append("F74")

    # ---- Prefer the vernacular form of names; keep the Latin register form as an alternate (John McCarthy, 10 Dec 2026) ----
    if "I262553311972" in d["people"] and d["people"]["I262553311972"]["given"] == "Mauritius":
        pm = d["people"]["I262553311972"]
        pm["given"] = "Maurice"
        pm["aka"] = [n for n in pm.get("aka", []) if n != "Maurice Fitzgerald"] + ["Mauritius Fitzgerald"]

    # ---- Kickham kin reconnected; Lancashire Kirkhams rejected (Mullinahone registers read on NLI, 10 Dec 2026) ----
    fk = famof("I262557482003", "I262557482005")      # Thomas Kickham and Mary Elliot of Kilvemnon
    if fk and "I262557480968" not in d["families"][fk]["chil"]:
        d["families"][fk]["chil"].append("I262557480968")
        d["people"]["I262557480968"]["famc"].append(fk)
        note("I262557480968", "Probable, not proven: reconnected as a son of Thomas Kickham and Mary Elliot of Kilvemnon, and so a brother of Laurence, Michael and Margaret Kickham. "
             "At the baptism of his son John (Mullinahone, 5 May 1814) the sponsors were Michael Kickham and Margaret Kickham; and on 8 May 1816 his son Laurence was baptised "
             "straight after Thomas, son of Laurence Kickham of Kilvemnon and Joan Cleary, whose sponsors included an Ellen Kickham. Sponsors are usually close kin. "
             "No record names Thomas's parents; the Kilvemnon generation itself rests on other members' trees.")
        LOG.append("Thomas Kickham (husband of Ellen Neill) reconnected, as probable, to the Kickhams of Kilvemnon: Michael and Margaret Kickham stood sponsor for his son John in 1814.")
    fj = famof("I262594648509", "I262594648861")      # 'Charles Kirkham Kickham' (1694) and Judith McDaniel
    if fj:
        detach_child(d, "I262557482003", fj,
                     "Thomas Kickham of Kilvemnon (born about 1735) was detached from 'Charles Kirkham Kickham' (born 1694) and Judith McDaniel. That generation, and the "
                     "Kirkhams of Poulton-le-Fylde, Lancashire, above it, come only from online trees that join two different surnames; nothing supports them, so they have been rejected.")
    f80 = famof("I262557481718", None)
    if f80:
        detach_child(d, "I262557481717", f80,
                     "Laurence Kickham of Kilvemnon was also listed as a son of Charles Joseph Kickham, who appears elsewhere in the tree as his brother; that link was removed.")

    # ---- Charles Kickham, Mullinahone, 1795 deed (Registry of Deeds memorial 312096) ----
    if "I262557481718" in d["people"] and not any(e.get("label","").startswith("Farmer at Mullinahone") for e in d["people"]["I262557481718"]["events"]):
        addev("I262557481718", ev("RESI", "Farmer at Mullinahone; took over a house on 3 acres at Banacrana (deed of 3 Jan 1795)", "3 Jan 1795", [1795,1,3], "Mullinahone, Tipperary, Ireland"))

    # ---- Charles Kickham, blacksmith, 1790 leases (memorials 1791 and no. 324939, 1796) ----
    if "I262557481718" in d["people"] and not any("Blacksmith" in (e.get("label") or "") for e in d["people"]["I262557481718"]["events"]):
        addev("I262557481718", ev("OCCU", "Blacksmith of Mullinahone; leased a slated house he had built on Killaghy, and 16 acres at Clashaheany, from William Despard", "24 Apr 1790", [1790,4,24], "Mullinahone, Tipperary, Ireland"))
    if "I262557482036" in d["people"]:
        for e in d["people"]["I262557482036"]["events"]:
            if e["type"] == "BIRT" and e.get("date") == "1800":
                e["date"] = "before Apr 1790"; e["sort"] = [1789]
                note("I262557482036", "Born before April 1790: she is named as a daughter of Charles Kickham in his lease of 24 Apr 1790. The tree's earlier date (1800) did not fit.")
    if "I262557482026" in d["people"]:
        d["people"]["I262557482026"].setdefault("aka", [])
        if "Mary Coffee" not in d["people"]["I262557482026"]["aka"]:
            d["people"]["I262557482026"]["aka"].append("Mary Coffee")
            note("I262557482026", "Charles Kickham's lease of 24 Apr 1790 names his wife as 'Mary Kickham otherwise Coffee'. Her gravestone inscription for Charles and a baptism of 1810 call her Clancey or Clancy. Which is her maiden name, or whether Charles married twice, is unresolved.")

    # ---- Ellen Lyndon: probably Eleanor James (Ossory marriage licence index, 1834) ----
    if "ILYNDONELLEN" in d["people"]:
        pe = d["people"]["ILYNDONELLEN"]
        pe.setdefault("aka", [])
        if "Eleanor James" not in pe["aka"]:
            pe["aka"].append("Eleanor James")
            fam = famof("I262557480178", "ILYNDONELLEN")
            if fam and not d["families"][fam]["events"]:
                d["families"][fam]["events"].append(ev("MARR", "Marriage licence (probable): 'Eleanor James and John Lynden', Diocese of Ossory", "1834", [1834], None))
            note("ILYNDONELLEN", "Probably born Eleanor James: the Diocese of Ossory marriage licence index lists 'Eleanor James and John Lynden' in 1834. Probable, not proven: the bond itself, which would give her residence, was destroyed in 1922.")

    # ---- Lyndons of Gurtrush: 1811 marriage articles (memorial 439963) and Catherine's 1846 marriage ----
    if "I262557480178" in d["people"] and "ILYNDONRICHARD1811" not in d["people"]:
        addp("ILYNDONTHOMAS1811", "Thomas", "Lyndon", "M", [
            ev("RESI", "Farmer of Gurtrush; with Richard Lyndon senior, made over the family's Bessborough lease of the farm to his son Richard (marriage articles, 15 May 1811)", "15 May 1811", [1811, 5, 15], "Gortrush, Fiddown, Kilkenny, Ireland")])
        addp("ILYNDONRICHARD1811", "Richard", "Lyndon", "M", [
            ev("BIRT", "Birth", "abt 1785", [1785, 0, 0], None),
            ev("OCCU", "Cabinet maker, of the City of Waterford (marriage articles, 15 May 1811)", "15 May 1811", [1811, 5, 15], "Waterford City, Waterford, Ireland"),
            ev("RESI", "Cabinet maker, of Gurtrush (his daughter Catherine's marriage)", "14 Feb 1846", [1846, 2, 14], "Gortrush, Fiddown, Kilkenny, Ireland")])
        addp("ITAYLORSARAH1811", "Sarah", "Taylor", "F", [
            ev("RESI", "Of Silverspring, Co. Kilkenny, sister of John Taylor, farmer (marriage articles, 15 May 1811)", "15 May 1811", [1811, 5, 15], None)])
        addp("ILYNDONCATHERINE1820", "Catherine", "Lynden", "F", [
            ev("BIRT", "Birth", "abt 1820", [1820, 0, 0], None)])
        addp("INORWOODWILLIAM1820", "William", "Norwood", "M", [
            ev("BIRT", "Birth", "abt 1820", [1820, 0, 0], None),
            ev("OCCU", "Farmer, of Gurtrush; son of John Norwood, farmer", "14 Feb 1846", [1846, 2, 14], "Gortrush, Fiddown, Kilkenny, Ireland")])
        addfam("FLYNDONTHOMAS1811", "ILYNDONTHOMAS1811", None, None, None, None, ["ILYNDONRICHARD1811"])
        addfam("FLYNDON1811", "ILYNDONRICHARD1811", "ITAYLORSARAH1811", "1811", [1811, 5, 0], None, ["ILYNDONCATHERINE1820", "I262557480178"])
        d["families"]["FLYNDON1811"]["events"][0]["label"] = "Marriage articles, 15 May 1811 (marriage shortly after intended); her portion £91"
        addfam("FNORWOOD1846", "INORWOODWILLIAM1820", "ILYNDONCATHERINE1820", "14 Feb 1846", [1846, 2, 14], "Fiddown, Kilkenny, Ireland", [])
        note("ILYNDONTHOMAS1811", "Thomas Lyndon and Richard Lyndon senior, farmers of Gurtrush, made marriage articles on 15 May 1811 for Thomas's son Richard, cabinet maker of Waterford, and Sarah Taylor of Silverspring. They assigned to Richard their interest in about 20 acres of Gurtrush, which they held by lease from the Earl of Bessborough, with their houses, furniture, stock and farming tools (Registry of Deeds, vol. 636, p. 535, memorial 439963). How Richard senior was related to Thomas, father or brother, is not stated.")
        note("ILYNDONRICHARD1811", "Cabinet maker. In 1811 he was 'of the City of Waterford, Cabinet maker, son of the said Thomas Lyndon' when his father and Richard Lyndon senior made the Gurtrush farm over to him on his intended marriage to Sarah Taylor (memorial 439963). In 1846 his daughter Catherine of Gurtrush married William Norwood; the register gives her father as Richard Lynden, cabinet maker.")
        note("ITAYLORSARAH1811", "Sister of John Taylor of Silverspring, Co. Kilkenny, farmer; her marriage portion was £91. The index abstract of the 1811 articles reads her name as 'Aphra', but the register reads 'a Sarah Taylor spinster' (read by Claude from John McCarthy's image). Probable mother of Catherine and of John Lyndon of Gortrush: the marriage itself has not been found.")
        note("ILYNDONCATHERINE1820", "Married William Norwood, 26, bachelor, farmer of Gurtrush, son of John Norwood, farmer, by licence in Fiddown Church on 14 Feb 1846. She was 26, of Gurtrush, daughter of Richard Lynden, cabinet maker. Witnesses John Norwood and George Lynden (register read by Claude from John McCarthy's download).")
        note("I262557480178", "Probable parents: Richard Lyndon, cabinet maker, and Sarah Taylor, who made marriage articles in 1811 when Richard's father Thomas handed over the Gurtrush farm. Not proven: no record names John's parents. For: he was born about 1814 at or near Gurtrush and farmed there; Richard's daughter Catherine (born about 1820) lived at Gurtrush; the four Linden holdings of 1850 (William, Charles, John, George) look like a farm divided among brothers, and George witnessed Catherine's wedding; John named a daughter Sarah.")

    # ---- Jim Kennington's notes from the Fiddown and Piltown Church of Ireland registers (scans from John McCarthy, Dec 2026) ----
    JIM = "Jim Kennington's notes from the Fiddown and Piltown Church of Ireland registers"
    PC, FCH = "Piltown Church, Piltown, Kilkenny, Ireland", "Fiddown Church, Fiddown, Kilkenny, Ireland"
    BGW, DWL, BLB = "Ballygowan, Fiddown, Kilkenny, Ireland", "Dowling, Fiddown, Kilkenny, Ireland", "Blackbog, Kilkenny, Ireland"
    if "I262553185319" in d["people"] and "FCUMMING1897" not in d["families"]:
        addp("ICUMMINGROBJ1863", "Robert James", "Cumming", "M", [ev("BIRT", "Birth", "abt 1863", [1863, 0, 0]),
            ev("OCCU", "Occupation", "10 Aug 1897", [1897, 8, 10], "Annstown, Tramore, Waterford, Ireland")])
        addfam("FCUMMING1897", "ICUMMINGROBJ1863", "I262553185319", "10 Aug 1897", [1897, 8, 10], PC)
        note("I262553185319", f"Married Robert James Cumming (34), farmer of Annstown, Tramore, son of Robert Cumming, under-agent and farmer, at Piltown Church on 10 August 1897; she was 21, of The Avenue. Witnesses Edward Cumming and Lizzie Kennington ({JIM}).")
    ft = famof("I262557480568", "I262557103923")
    if ft and not d["families"][ft]["events"]:
        d["families"][ft]["events"].append(ev("MARR", "Marriage", "12 Apr 1888", [1888, 4, 12], PC))
        note("I262557103923", f"Married Henry Taylor, farmer of Clonora, son of John Taylor, at Piltown Church on 12 April 1888; witnesses Ralph Kennington and John Smyth ({JIM}).")
    if "I262557103933" in d["people"] and "FKENJOHN1897" not in d["families"]:
        addp("IPOWERANNEHANNAH", "Anne Hannah", "Power", "F", [ev("BIRT", "Birth", "abt 1868", [1868, 0, 0]),
            ev("BURI", "Burial", "29 Oct 1948", [1948, 10, 29], BGW)])
        K = [("IKENMARGARETG1898", "Margaret Gertrude", "F", "23 Aug 1898", [1898, 8, 23], "29 Aug 1898", [1898, 8, 29]),
             ("IKENRALPH1900", "Ralph", "M", "28 Jan 1900", [1900, 1, 28], "18 Mar 1900", [1900, 3, 18]),
             ("IKENHANNAH1901", "Hannah", "F", "1 Feb 1901", [1901, 2, 1], "21 Feb 1901", [1901, 2, 21]),
             ("IKENMICHAEL1902", "Michael", "M", "30 Mar 1902", [1902, 3, 30], "11 May 1902", [1902, 5, 11]),
             ("IKENROSANNA1903", "Rosanna", "F", "31 Aug 1903", [1903, 8, 31], "1 Nov 1903", [1903, 11, 1]),
             ("IKENJOHN1904", "John", "M", "21 Dec 1904", [1904, 12, 21], "9 Feb 1905", [1905, 2, 9]),
             ("IKENROBERT1906", "Robert", "M", "1 Aug 1906", [1906, 8, 1], "29 Sep 1906", [1906, 9, 29]),
             ("IKENRICHARD1908", "Richard", "M", "8 Feb 1908", [1908, 2, 8], "3 Apr 1908", [1908, 4, 3])]
        for pid, g, sx, bd, bs, pd, ps in K:
            addp(pid, g, "Kennington", sx, [ev("BIRT", "Birth", bd, bs, BGW), ev("BAPM", "Baptism", pd, ps)])
        addev("IKENROSANNA1903", ev("BURI", "Burial", "13 Jun 1919", [1919, 6, 13], DWL))
        addev("IKENROBERT1906", ev("BURI", "Burial", "16 Jun 1970", [1970, 6, 16], BGW))
        addev("IKENJOHN1904", ev("DEAT", "Death", "1905", [1905, 0, 0], BGW))
        addfam("FKENJOHN1897", "I262557103933", "IPOWERANNEHANNAH", "25 Nov 1897", [1897, 11, 25], PC, [k[0] for k in K])
        note("I262557103933", f"Married Anne Hannah Power of Ballygowan, daughter of Michael Power, farmer, at Piltown Church on 25 November 1897 (witnesses James Kennington and Sarah Power), and had eight children baptised 1898–1908 while living at Ballygowan. He was buried in February 1959, aged 86, from Dowling ({JIM}).")
        note("IPOWERANNEHANNAH", f"Buried 29 October 1948, aged 80, from Ballygowan ({JIM}).")
        note("IKENROSANNA1903", f"Buried 13 June 1919 aged 16; she was then living at Dowling, the home of her aunt Lizzie (Eliza) Daniel ({JIM}).")
        note("IKENROBERT1906", f"Probably the Robert Kennington buried 16 June 1970, aged 65, from Ballygowan ({JIM}).")
    if "I262557103919" in d["people"] and "FDANIEL1904" not in d["families"]:
        addp("IDANIELRICHARD1904", "Richard", "Daniel", "M", [ev("RESI", "Residence", "6 Oct 1904", [1904, 10, 6], DWL)])
        addfam("FDANIEL1904", "IDANIELRICHARD1904", "I262557103919", "6 Oct 1904", [1904, 10, 6], PC)
        note("I262557103919", f"Married (as Eliza Kennington of Corlohan) Richard Daniel, farmer of Dowling, son of Richard Daniel, farmer, at Piltown Church on 6 October 1904; witnesses James and Maggie Kennington ({JIM}).")
    if "I262557103920" in d["people"] and "FDANIEL1919" not in d["families"]:
        addp("IDANIELROBERT1919", "Robert", "Daniel", "M", [ev("RESI", "Residence", "27 Nov 1919", [1919, 11, 27], BLB)])
        addfam("FDANIEL1919", "IDANIELROBERT1919", "I262557103920", "27 Nov 1919", [1919, 11, 27], PC)
        note("I262557103920", f"Married Robert Daniel, farmer of Blackbog, Kilmoganny, son of Thomas Daniel, farmer, at Piltown on 27 November 1919; she was of The Avenue. Witnesses Henry A. Daniels and M. E. Kennington ({JIM}).")
    if "I262553185315" in d["people"] and "FNEWMAN1854" not in d["families"]:
        addp("INEWMANJOHN1854", "John", "Newman", "M", [])
        addfam("FNEWMAN1854", "INEWMANJOHN1854", "I262553185315", "4 Mar 1854", [1854, 3, 4], FCH)
        note("I262553185315", f"Married John Newman, farmer of Rogerstown, son of Daniel Newman, veterinary surgeon, at Fiddown Church on 4 March 1854; she was of The Avenue, daughter of Moses Kennington, shoemaker. Witnesses Dan Newman and Moses Kennington ({JIM}).")
    if "I262557654412" in d["people"] and "FKENMOSES1949" not in d["families"]:
        addp("IJONESDOREEN", "Doreen Elsie (Dodie)", "Jones", "F", [])
        addfam("FKENMOSES1949", "I262557654412", "IJONESDOREEN", "25 Feb 1949", [1949, 2, 25], PC)
        addev("I262557654412", ev("BURI", "Burial", "20 May 1975", [1975, 5, 20], "The Avenue, Piltown, Kilkenny, Ireland"))
        note("I262557654412", f"Married Doreen Elsie ('Dodie') Jones of 14 John's Hill, Eden Terrace, Waterford, daughter of Thomas Benjamin Jones, quay supervisor with the Clyde Shipping Co., at Piltown on 25 February 1949; he was a farmer at Ballyglassoon. Witnesses Jean Kennington, Richard Kennington and Thomas Ben Jones. Buried 20 May 1975, aged 68 ({JIM}).")
    fjm = famof("I262552727415", "I262552727468")
    if fjm and "IKENMARGARETNEWMAN" not in d["people"]:
        addp("IKENMARGARETNEWMAN", "Margaret", "Kennington", "F", [])
        d["families"][fjm]["chil"].append("IKENMARGARETNEWMAN"); d["people"]["IKENMARGARETNEWMAN"]["famc"].append(fjm)
        addp("INEWMANROBERTE", "Robert Edward", "Newman", "M", [])
        addfam("FNEWMAN1954", "INEWMANROBERTE", "IKENMARGARETNEWMAN", "28 Apr 1954", [1954, 4, 28], PC)
        note("IKENMARGARETNEWMAN", f"PROBABLE daughter of James and Maggie Kennington: 'Margaret Kennington, Ballyglassoon, Piltown, daughter of James Kennington' married Robert Edward Newman, sexton of Abbey Church Lodge, Waterford, son of Edward Newman, sexton, at Piltown on 28 April 1954; witnesses Abby Holmes and Jennie Kennington ({JIM}). James 'the Ripper' was the James Kennington of Ballyglassoon then. To confirm: her birth registration (Carrick-on-Suir district, after 1912) or family knowledge.")
    fjh = famof("I262557103918", "I262567801132")
    if fjh and "IKENELIZESTHER1913" not in d["people"]:
        addp("IKENELIZESTHER1913", "Elizabeth Esther", "Kennington", "F", [ev("BIRT", "Birth", "abt Apr 1913", [1913, 4, 0]),
            ev("BURI", "Burial", "3 May 1914", [1914, 5, 3], "Corloughan, Fiddown, Kilkenny, Ireland")])
        d["families"][fjh]["chil"].append("IKENELIZESTHER1913"); d["people"]["IKENELIZESTHER1913"]["famc"].append(fjh)
        note("IKENELIZESTHER1913", f"Daughter of James Kennington and Hannah Power of Corlohan, the youngest of their six children; buried 3 May 1914 aged 13 months, from Corlohan ({JIM}).")
    for pid, e, txt in [
        ("I262552727415", ev("BURI", "Burial", "26 Jul 1961", [1961, 7, 26]), "Buried 26 July 1961, aged 88, from Ballyglassoon"),
        ("I262552727468", ev("BURI", "Burial", "2 May 1930", [1930, 5, 2]), "Buried 2 May 1930, aged 52"),
        ("I262567801132", ev("BURI", "Burial", "8 Jul 1939", [1939, 7, 8]), "Buried 8 July 1939, aged 54, from Corlohan"),
        ("I262557081310", ev("BURI", "Burial", "23 Sep 1905", [1905, 9, 23]), "Buried 23 September 1905, aged 68, from Corlohan"),
        ("I262557103916", ev("BURI", "Burial", "17 Mar 1905", [1905, 3, 17]), "Buried 17 March 1905, aged 66, from Corlohan")]:
        if pid in d["people"] and not any(x["type"] == "BURI" for x in d["people"][pid]["events"]):
            d["people"][pid]["events"].append(e); note(pid, f"{txt} ({JIM}).")
    if "I262553184620" in d["people"]:
        note("I262553184620", f"Buried 12 March 1906 from The Avenue, aged 79 (so born about 1827, not 1832) ({JIM}).")
    if "I262552053008" in d["people"]:
        note("I262552053008", f"The burial list gives her age as 62 at her burial on 10 July 1970, from Blackbog, which would put her birth about 1908, two years later than the 26 June 1906 in Valerie Daniels' notes; her civil birth registration would settle it ({JIM}).")

    # ---- John's parents: both deceased (stated by John McCarthy, 2026) ----
    if "I262552052830" in d["people"]:
        pr = d["people"]["I262552052830"]
        if not any(e["type"] == "DEAT" for e in pr["events"]):
            pr["events"].append({"type": "DEAT", "label": "Death", "date": "", "sort": None})
            note("I262552052830", "Recorded as deceased (date not yet entered), as confirmed by his son John.")
    if "I262552053461" in d["people"] and not any(e["type"] == "DEAT" for e in d["people"]["I262552053461"]["events"]):
        RIP = "Death notice, rip.ie, published 2 August 2009 (https://rip.ie/death-notice/jim-kennington-kilkenny-kilmoganny-78489)"
        pj = d["people"]["I262552053461"]
        pj["events"] += [ev("RESI", "Residence", "", None, "Blackbog, Kilkenny, Ireland"),
                         ev("OCCU", "Occupation", "", None, None),
                         ev("DEAT", "Death", "1 Aug 2009", [2009, 8, 1], "Dunmore Upper, Kilkenny, Ireland"),
                         ev("BURI", "Burial", "3 Aug 2009", [2009, 8, 3], "St Paul's Church, Piltown, Kilkenny, Ireland")]
        pj["events"][-3]["desc"] = "Formerly of the Ulster Bank"
        pj.setdefault("aka", []).append("Jim Kennington")
        note("I262552053461", f"Jim Kennington of Dunmore Upper, and late of Blackbog, Kilmoganny, formerly of the Ulster Bank, died on Saturday 1 August 2009. He reposed at his home, and after a funeral service at St Paul's Church, Piltown, on Monday 3 August he was buried in the adjoining churchyard ({RIP}). The notice names no relatives.")
    # ---- Rory and Margaret's children (stated by John McCarthy, Dec 2026); all living, so the site shows names only ----
    frm = famof("I262552052830", "I262552052814")
    if frm and "IMCCSONJA1977" not in d["people"]:
        for pid, g, sx, dt, so in [("IMCCSONJA1977", "Sonja", "F", "1977", [1977, 0, 0]), ("IMCCTHOMAS1980", "Thomas", "M", "1980", [1980, 0, 0]),
                                   ("IMCCSARAH1984", "Sarah", "F", "Dec 1984", [1984, 12, 0])]:
            addp(pid, g, "McCarthy", sx, [ev("BIRT", "Birth", dt, so)])
        ch = d["families"][frm]["chil"]
        for k in ("IMCCSONJA1977", "IMCCTHOMAS1980", "IMCCSARAH1984"):
            d["people"][k]["famc"].append(frm)
        d["families"][frm]["chil"] = ["IMCCSONJA1977", "IMCCTHOMAS1980"] + [c for c in ch if c not in ("IMCCSONJA1977", "IMCCTHOMAS1980", "IMCCSARAH1984")] + ["IMCCSARAH1984"]

    # ---- Percy and Olivia's other sons (stated by John McCarthy, Dec 2026: of that generation only Bobby is living) ----
    fpo = famof("I262552053010", "I262552053008")
    if fpo and "IKENAL" not in d["people"]:
        addp("IKENAL", "Albert (Al)", "Kennington", "M", [{"type": "DEAT", "label": "Death", "date": "", "sort": None}])
        addp("IKENBOBBY", "Bobby", "Kennington", "M", [])
        RIPJ = "Death notice, rip.ie, published 14 December 2013 (https://rip.ie/death-notice/jane-kennington-kilkenny-201448)"
        addp("IKENJANEBOBBY", "Jane", "Griffith", "F", [
            ev("RESI", "Residence", "", None, "Kellymount, Paulstown, Kilkenny, Ireland"),
            ev("DEAT", "Death", "13 Dec 2013", [2013, 12, 13], "St Luke's Hospital, Kilkenny, Ireland"),
            ev("BURI", "Burial", "16 Dec 2013", [2013, 12, 16], "St Paul's Church, Piltown, Kilkenny, Ireland")])
        d["people"]["IKENJANEBOBBY"]["aka"] = ["Jane Kennington"]
        addfam("FKENBOBBY", "IKENBOBBY", "IKENJANEBOBBY", None, None, None)
        note("IKENJANEBOBBY", f"Jane Kennington (née Griffith), of Blackbog, Kilmoganny, formerly of Kellymount, Paulstown, died peacefully at St Luke's Hospital, Kilkenny, on Friday 13 December 2013. She was survived by her husband Bobby, their sons Robert, George and John and daughter Olivia, and her sister Harriet. After a service at St Matthew's Church, Kilmoganny, on Monday 16 December she was buried at St Paul's Church, Piltown ({RIPJ}). Her sister Harriet and Harriet's husband Arthur Gould are in the Kennington family album photos of Bobby and Jane at Blackbog.")

        for k in ("IKENAL", "IKENBOBBY"):
            d["families"][fpo]["chil"].append(k); d["people"][k]["famc"].append(fpo)
        note("IKENAL", "Albert ('Al'), son of Percy Kennington and Olivia Carr, named 'Al' in the Kennington family album (Stoneyford School with Bobby, Jimmy and Margaret; and a 1945 snapshot). Recorded as deceased, as stated by his nephew John McCarthy, 2026.")
    # ---- Percy and Olivia's descendants (stated by John McCarthy, 12 Dec 2026) ----
    # Living people: names, family links and a town-level place of residence only (John's rule, Dec 2026).
    # No dates, addresses or Eircodes go in this file: it is public.
    def living(pid, given, surname, sex):
        addp(pid, given, surname, sex, [])
        d["people"][pid]["living_hint"] = True
    def kid(fid, pid):
        if pid not in d["families"][fid]["chil"]:
            d["families"][fid]["chil"].append(pid); d["people"][pid]["famc"].append(fid)
    fpo2 = famof("I262552053010", "I262552053008")
    if fpo2 and "IKENSARA" not in d["people"]:
        addp("IKENSARA", "Sara", "Kennington", "F", [ev("RESI", "Residence", "", None, "Pembroke Dock, Pembrokeshire, Wales"),
                                                     ev("DEAT", "Death", "2024", [2024, 0, 0])])
        kid(fpo2, "IKENSARA")
        note("IKENSARA", "Daughter of Percy Kennington and Olivia Carr. She lived at Pembroke Dock, Wales, with her husband Jimmy, and died in 2024 (John McCarthy, 2026). Married surname Breen, from the family album; to confirm.")
        addp("IBREENJIMMY", "Jimmy", "Breen", "M", [{"type": "DEAT", "label": "Death", "date": "", "sort": None}])
        note("IBREENJIMMY", "Husband of Sara Kennington; they lived at Pembroke Dock, Wales. Recorded as deceased, year not known (John McCarthy, 2026).")
        addfam("FBREEN", "IBREENJIMMY", "IKENSARA", None, None, None)
        for pid, g in [("IBREENCAROLINE", "Caroline"), ("IBREENAIDEN", "Aiden"), ("IBREENJACKIE", "Jackie")]:
            living(pid, g, "Breen", "M" if g == "Aiden" else "F"); kid("FBREEN", pid)
        living("IKILGANNONMICHAEL", "Michael", "Kilgannon", "M")
        addfam("FKILGANNON", "IKILGANNONMICHAEL", "IBREENJACKIE", None, None, None)
    if "IKENAL" in d["people"] and "IBRISCOESHAYLEE" not in d["people"]:
        living("IBRISCOESHAYLEE", "Freda Ellis (Shayle)", "Briscoe", "F")
        d["people"]["IBRISCOESHAYLEE"]["aka"] = ["Freda Ellis Shayle Briscoe", "Shayle Kennington"]      # relatives, 28 Dec 2026
        addfam("FKENAL", "IKENAL", "IBRISCOESHAYLEE", "1963", [1963, 0, 0], "St Paul's Church, Piltown, Kilkenny, Ireland")
        addp("IKENWILLIAM1965", "William", "Kennington", "M", [ev("DEAT", "Death", "1965", [1965, 0, 0])])
        for pid, g, sx in [("IKENROSE", "Rose", "F"), ("IKENCLIVE", "Clive", "M")]:
            living(pid, g, "Kennington", sx); kid("FKENAL", pid)
            if pid == "IKENROSE": kid("FKENAL", "IKENWILLIAM1965")
    if "I262552053461" in d["people"] and "IKENMIRIAM" not in d["people"]:
        living("IKENMIRIAM", "Miriam", "", "F")
        addfam("FKENJIMMY", "I262552053461", "IKENMIRIAM", None, None, None)
        for pid, g, sx in [("IKENNEIL", "Neil", "M"), ("IKENRUTH", "Ruth", "F"), ("IKENALAN", "Alan", "M")]:
            living(pid, g, "Kennington", sx); kid("FKENJIMMY", pid)
        note("I262552053461", "He lived at Dunmore, Kilkenny, with his wife Miriam and their children Neil, Ruth and Alan (John McCarthy, 2026).")
    if "IKENBOBBY" in d["people"] and "IKENGEORGE" not in d["people"]:
        fb = "FKENBOBBY"
        for pid, g, sx in [("IKENGEORGE", "George", "M"), ("IKENROBERTB", "Robert", "M"), ("IKENOLIVIAB", "Olivia", "F"), ("IKENJOHNB", "John", "M")]:
            living(pid, g, "Kennington", sx); kid(fb, pid)
        for pid, g, sn, sx, sp, fid in [("IKENIRENE", "Irene", "", "F", "IKENGEORGE", "FKENGEORGE"),
                                       ("ICOMERFORDGERRY", "Gerry", "Comerford", "M", "IKENOLIVIAB", "FCOMERFORD"),
                                       ("IKENBRID", "Bríd", "", "F", "IKENJOHNB", "FKENJOHNB")]:
            living(pid, g, sn, sx)
            h, w = (sp, pid) if sx == "F" else (pid, sp)
            addfam(fid, h, w, None, None, None)

    # ---- Rory's sister Lynn (stated by John, 28 Dec 2026; "father of Lynn and Rory", death notice of 3 May 1967) ----
    if "F18" in d["families"] and "IMCCLYNN" not in d["people"]:
        addp("IMCCLYNN", "Lynn", "McCarthy", "F", [ev("OCCU", "Occupation", "1967", [1967, 0, 0], "Cashel, Tipperary, Ireland"), ev("DEAT", "Death", "abt 2000", [2000, 0, 0])])
        d["people"]["IMCCLYNN"]["events"][0]["desc"] = "Munster and Leinster Bank, Cashel branch"
        kid("F18", "IMCCLYNN")

    # ---- Rory's later marriage (stated by his son John, 25 Dec 2026): names and links only ----
    # Whether Chris and Kevin are adults is not known here, so no home town goes in this public file.
    if "I262552052830" in d["people"] and "IMCCNARCY" not in d["people"]:
        living("IMCCNARCY", "Narcy", "McCarthy", "F")
        addfam("FMCCNARCY", "I262552052830", "IMCCNARCY", None, None, None)
        for pid, g in [("IMCCCHRIS", "Chris"), ("IMCCKEVIN", "Kevin")]:
            living(pid, g, "McCarthy", "M"); kid("FMCCNARCY", pid)

    # ---- Town-level residence for living relatives (stated by John McCarthy, 12 Dec 2026) ----
    TOWN = {"IKENBOBBY": "Blackbog, Kilkenny, Ireland", "IKENGEORGE": "Dublin, Ireland", "IKENIRENE": "Dublin, Ireland",
            "IKENROBERTB": "Blackbog, Kilkenny, Ireland", "IKENOLIVIAB": "Blackbog, Kilkenny, Ireland", "ICOMERFORDGERRY": "Blackbog, Kilkenny, Ireland",
            "IKENJOHNB": "Kilkenny City, Kilkenny, Ireland", "IKENBRID": "Kilkenny City, Kilkenny, Ireland",
            "IKENMIRIAM": "Dunmore Upper, Kilkenny, Ireland", "IKENNEIL": "Portlaoise, Laois, Ireland",
            "IBRISCOESHAYLEE": "Pembroke Dock, Pembrokeshire, Wales", "IBREENCAROLINE": "Pembroke Dock, Pembrokeshire, Wales",
            "IBREENAIDEN": "Pembroke Dock, Pembrokeshire, Wales", "IBREENJACKIE": "Wexford Town, Wexford, Ireland",
            "IKILGANNONMICHAEL": "Wexford Town, Wexford, Ireland",
            "IKENRUTH": "Dublin, Ireland", "IKENALAN": "Dublin, Ireland",
            "IKENROSE": "Pembroke Dock, Pembrokeshire, Wales", "IKENCLIVE": "Pembroke Dock, Pembrokeshire, Wales",
            "IMCCSONJA1977": "Skien, Telemark, Norway", "ISTRANDSKJALG": "Skien, Telemark, Norway",
            "IMCCTHOMAS1980": "Grangemore, Kildare, Ireland", "I262552052739": "Adelaide, South Australia, Australia"}
    if "IMCCSONJA1977" in d["people"] and "ISTRANDSKJALG" not in d["people"]:
        addp("ISTRANDSKJALG", "Skjalg", "Strand", "M", [])
        d["people"]["ISTRANDSKJALG"]["living_hint"] = True
        addfam("FSTRAND", "ISTRANDSKJALG", "IMCCSONJA1977", None, None, None)
        d["people"]["IMCCSONJA1977"].setdefault("aka", []).append("Sonja Strand-McCarthy")
    for pid, town in TOWN.items():
        if pid in d["people"] and not any(e["type"] == "RESI" for e in d["people"][pid]["events"]):
            d["people"][pid]["events"].append(ev("RESI", "Residence", "", None, town))

    if "I262552052830" in d["people"]:
        pr = d["people"]["I262552052830"]
        for e in pr["events"]:
            if e["type"] == "RESI" and e.get("place") == "Westmeath, Ireland":
                e["place"] = "Coralstown, Westmeath, Ireland"
                note("I262552052830", "Residence narrowed from 'Westmeath' to Coralstown, Co. Westmeath (stated by his son John, 2026).")

    merge_person(d, "I262553185131", "I262552053401",
                 "Two entries for William Warren Carr junior (born 1903 and about 1904) were the same boy, born 25 Feb 1904; merged.")
    if "I262552053401" in d["people"]:
        ev = [e for e in d["people"]["I262552053401"]["events"] if e["type"] != "BIRT"]
        ev.append({"type": "BIRT", "label": "Birth", "date": "25 Feb 1904", "sort": [1904, 2, 25], "place": "Raheenarran, Kilkenny, Ireland"})
        d["people"]["I262552053401"]["events"] = ev
        if d["people"]["I262552053401"]["given"] == "William":
            d["people"]["I262552053401"]["given"] = "William Warren"

    registers_12dec2026(d)
    graves_12dec2026(d)
    gen5_12dec2026(d)
    ourirish_12dec2026(d)
    ahern_12dec2026(d)
    flyn_14dec2026(d)
    warren_14dec2026(d)
    daniel_14dec2026(d)
    danielwife_14dec2026(d)
    deacon_14dec2026(d)
    census1926_14dec2026(d)
    gamble_15dec2026(d)
    census_20dec2026(d)
    census_carr_20dec2026(d)
    census_daniel_ship_20dec2026(d)
    census_api_20dec2026(d)
    census_sweep_20dec2026(d)
    census1926_20dec2026(d)
    registers_20dec2026(d)
    registers_read_21dec2026(d)
    register_william_prior_21dec2026(d)
    register_dora_miller_21dec2026(d)
    registers_read2_21dec2026(d)
    registers_dowling_21dec2026(d)
    margaret_daniel_split_21dec2026(d)
    lizzie_birth_21dec2026(d)
    ballyglassoon_kenningtons_21dec2026(d)
    kennington_carr_deaths_21dec2026(d)
    carr_aghaboe_21dec2026(d)
    hints_review_21dec2026(d)
    josias_chancery_21dec2026(d)
    thomas_gamble_nsw_21dec2026(d)
    hints_siblings_22dec2026(d)
    hints_siblings2_22dec2026(d)
    hints_siblings3_22dec2026(d)
    newman_22dec2026(d)
    hints_siblings4_22dec2026(d)
    hints_siblings5_22dec2026(d)
    kennington_worcester_22dec2026(d)
    olive_kennington_22dec2026(d)
    kennington_cuttings_22dec2026(d)
    kennington_newspapers_22dec2026(d)
    ellie_jenny_josias_22dec2026(d)
    odea_power_22dec2026(d)
    oneill_fenians_22dec2026(d)
    oneill_ballymacoda_22dec2026(d)
    gamble_daniel_22dec2026(d)
    ahern_strand_22dec2026(d)
    oneill_boston_22dec2026(d)
    familysearch_deeds_22dec2026(d)
    josias_dublin_23dec2026(d)
    isaac_1700_23dec2026(d)
    violet_23dec2026(d)
    john_answers_23dec2026(d)
    hurley_23dec2026(d)
    shows_23dec2026(d)
    races_23dec2026(d)
    papers_23dec2026(d)
    lights_23dec2026(d)
    feud_23dec2026(d)
    indiana_23dec2026(d)
    indianapolis_23dec2026(d)
    moses_indiana_23dec2026(d)
    nationalists_23dec2026(d)
    barrys_24dec2026(d)
    barrys_athletes_24dec2026(d)
    sport_24dec2026(d)
    tour_24dec2026(d)
    marriage_24dec2026(d)
    pub_24dec2026(d)
    henry_line_24dec2026(d)
    catherine_1691_23dec2026(d)
    nicholas_typescript_23dec2026(d)
    bessborough_1802_23dec2026(d)
    settlement_1904_23dec2026(d)
    fulltext_deeds_23dec2026(d)
    merge_duplicate_families(d)
    drop_unconnected(d)
    # Nobody can be their own parent.
    for fid, f in d["families"].items():
        f["chil"] = [c for c in f["chil"] if c not in (f["husb"], f["wife"])]
    for pid, p in d["people"].items():
        p["famc"] = [f for f in p["famc"] if f in d["families"] and pid in d["families"][f]["chil"]]
    tidy(d)
    d["notes"] = NOTES
    d["corrections"] = LOG
    return d


def registers_12dec2026(d):
    """Civil registers read from John McCarthy's images, 12 Dec 2026: Percy Kennington's birth (1912),
    Catherine Kickham's birth (1911) and her marriage to Robert G. McCarthy (1941). Runs once."""
    P, F = d["people"], d["families"]
    if any(e.get("note", "").startswith("Register 1941") for e in F.get("F18", {}).get("events", [])): return
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    def setev(pid, t, **kw):
        for x in P[pid]["events"]:
            if x["type"] == t: x.update({k: v for k, v in kw.items() if v is not None}); return
    # Percy: born at the Avenue, Piltown
    if "I262552053010" in P:
        setev("I262552053010", "BIRT", place="The Avenue, Piltown, Kilkenny, Ireland",
              note="Register 1912: Richard Percy, son of James Kennington, farmer, of the Avenue, and Margaret Kennington formerly Kennington; informant Ellie Kennington, present at birth, the Avenue; registered 25 Jun 1912, Piltown")
        note("I262552053010", "Birthplace corrected to the Avenue, Piltown (civil birth register, Piltown district, entry 6, 1912: 'Richard Percy', father James Kennington, farmer, the Avenue; mother Margaret Kennington formerly Kennington; informant Ellie Kennington, present at birth). Ellie was probably Maggie's sister Ellen.")
    # Catherine: born 11 July 1911 (11 August was the registration date)
    if "I262552053080" in P:
        setev("I262552053080", "BIRT", date="11 Jul 1911", sort=[1911, 7, 11], place="Market Quay, Youghal, Cork, Ireland",
              note="Register 1911: Catherine Mary, daughter of Patrick Kickham, book-keeper, Market Quay, and Bridget Kickham formerly Ahern; informant her father; registered 11 Aug 1911")
        aka = P["I262552053080"].setdefault("aka", [])
        if "Catherine Mary Kickham" not in aka: aka.append("Catherine Mary Kickham")
        P["I262552053080"]["events"].append(e("RESI", "Residence", "2 Sep 1941", [1941, 9, 2], "Abbey House, Enniscorthy, Wexford, Ireland"))
        note("I262552053080", "Birth date corrected from 11 August to 11 July 1911: the civil register (Youghal, entry 558) gives 11 July at Market Quay; 11 August was the day her father registered it. Her full name was Catherine Mary.")
    if "I262552054140" in P:
        P["I262552054140"]["events"] += [e("OCCU", "Book-keeper", "11 Jul 1911", [1911, 7, 11], "Market Quay, Youghal, Cork, Ireland"),
                                         e("OCCU", "Merchant", "2 Sep 1941", [1941, 9, 2], "Enniscorthy, Wexford, Ireland")]
    # Robert and Catherine's marriage
    if "F18" in F:
        F["F18"]["events"].append(e("MARR", "Marriage", "2 Sep 1941", [1941, 9, 2], "St Mary's Church, Cahir, Tipperary, Ireland",
            "Register 1941 (Clogheen district, Cahir, entry 18), Catholic Church of Saint Mary: Robert G. McCarthy, full age, bachelor, bank clerk, of Turner's Cross, Cork, father John McCarthy, banker; Catherine Mary Kickham, full age, spinster, of Abbey House, Enniscorthy, father Patrick Kickham, merchant. Witnesses Dermot Barry and Rosemary Kickham; priest Hugh O'Kene (?) C.P."))
    if "I262552053082" in P:
        P["I262552053082"]["events"] += [e("OCCU", "Bank clerk", "2 Sep 1941", [1941, 9, 2]),
                                         e("RESI", "Residence", "2 Sep 1941", [1941, 9, 2], "Turner's Cross, Cork, Ireland")]
        note("I262552053082", "Married Catherine Mary Kickham at St Mary's, Cahir, on 2 September 1941 (civil register). NOTE: the register names his father as 'John McCarthy, banker', not Thomas Patrick McCarthy, farmer and shopkeeper, who had died in 1913. The 1911 census puts Robert, aged 2, in Thomas Patrick's household at Mortlestown, so this is probably a slip (Thomas Patrick's own father was a John McCarthy), but it needs checking: Robert's civil birth entry (Kilmallock district, 1909) names his parents.")
    LOG.append("Civil registers read (12 Dec 2026): Percy Kennington born at the Avenue, Piltown; Catherine Kickham born 11 July 1911, not 11 August; Robert G. McCarthy and Catherine Mary Kickham married at Cahir on 2 September 1941.")


def graves_12dec2026(d):
    """Kilfinane headstone (Historic Graves LI-KLFN-0078) and civil registers read from John McCarthy's images,
    12 Dec 2026: Robert G. McCarthy's birth (1909) and death (1967); Mary Teresa McCarthy's marriage to William
    Coman (1887) and her death (1892). Runs once."""
    P, F = d["people"], d["families"]
    if "IMCCMARYTERESA1861" in P: return
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    fam = next((f for f in P.get("I262552336254", {}).get("fams", []) if F[f].get("wife") == "I262552335905"), None)
    if fam:
        P["IMCCMARYTERESA1861"] = {"id": "IMCCMARYTERESA1861", "given": "Mary Teresa", "surname": "McCarthy", "sex": "F",
            "famc": [fam], "fams": [], "media": [], "cites": [], "aka": ["Mary Teresa Coman", "Mary S. Coman (headstone)"],
            "events": [e("BIRT", "Birth", "abt 1861", [1861, 0, 0], "Kilfinane, Limerick, Ireland", "From her ages: 24 at marriage (Jan 1887), 31 at death (Oct 1892)"),
                       e("DEAT", "Death", "1 Oct 1892", [1892, 10, 1], "Main Street, Tipperary, Tipperary, Ireland",
                         "Register 1892 (Tipperary district): Mary Teresa Coman, married, 31, wife of William Coman, hardware merchant; Bright's disease 3 years, uraemic coma 10 hours, certified; informant William Coman, widower, present at death, Main Street; registered 4 Nov 1892. The family headstone gives 21 Oct 1892, aged 32")]}
        F[fam]["chil"].append("IMCCMARYTERESA1861")
        P["ICOMANWILLIAM1862"] = {"id": "ICOMANWILLIAM1862", "given": "William", "surname": "Coman", "sex": "M", "famc": [], "fams": [],
            "media": [], "cites": [], "events": [e("BIRT", "Birth", "abt 1862", [1862, 0, 0]),
                e("OCCU", "Hardware merchant", "1 Oct 1892", [1892, 10, 1], "Main Street, Tipperary, Tipperary, Ireland")]}
        F["FCOMAN1887"] = {"id": "FCOMAN1887", "husb": "ICOMANWILLIAM1862", "wife": "IMCCMARYTERESA1861", "chil": [],
            "events": [e("MARR", "Marriage", "12 Jan 1887", [1887, 1, 12], "Kilfinane, Limerick, Ireland",
                "Register 1887 (Kilfinane district, Kilmallock union), Roman Catholic chapel of Kilfinane, no. 66: William Coman, 25, bachelor, merchant, of Tipperary, father Patrick Coman, merchant; Mary T. McCarthy, 24, spinster, of Kilfinane, father John McCarthy, merchant. Witnesses Patrick Coman and Mary McCarthy; priest Edmond Burke C.C.; registered 19 Jan 1887")]}
        P["ICOMANWILLIAM1862"]["fams"].append("FCOMAN1887"); P["IMCCMARYTERESA1861"]["fams"].append("FCOMAN1887")
        note("IMCCMARYTERESA1861", "Daughter of John McCarthy, merchant of Kilfinane, and his wife Kate: her marriage register names her father, and her mother's headstone at Kilfinane calls her 'her daughter Mary S. Coman' (the carver's or the recorder's 'S' for 'T'). Married William Coman, merchant of Tipperary, in Kilfinane chapel on 12 January 1887, and died at Main Street, Tipperary, on 1 October 1892, aged 31 (the stone says 21 October, aged 32). Not the same as her sister Maria, baptised in 1857.")
        note("ICOMANWILLIAM1862", "William Coman, merchant of Tipperary, son of Patrick Coman, merchant, married Mary Teresa McCarthy at Kilfinane on 12 January 1887. In 1892 he was a hardware merchant on Main Street, Tipperary, where she died. Only his marriage to her is traced here.")
    for pid, txt in [("I262552336254", "Commemorated on the family headstone in Kilfinane Old graveyard, put up by his widow Kate: 'John McCarthy who departed this life on the 4th Sept 1887 aged 61 years' (Historic Graves LI-KLFN-0078). The same stone names their daughter Mary Teresa Coman, their son Thomas P. and his wife Nora."),
                     ("I262552053966", "Commemorated on his parents' headstone in Kilfinane Old graveyard: 'Thomas P. McCarthy who died on the 9th Oct 1913 ... his beloved wife Nora (nee Fitzgerald) died March 29 1945' (Historic Graves LI-KLFN-0078)."),
                     ("I262552335782", "Commemorated with her husband Thomas P. McCarthy on the McCarthy headstone in Kilfinane Old graveyard: 'his beloved wife Nora (nee Fitzgerald) died March 29 1945'.")]:
        if pid in P: note(pid, txt)
    if "I262552053082" in P:
        for x in P["I262552053082"]["events"]:
            if x["type"] == "BIRT":
                x["note"] = "Register 1909 (Kilmallock district), no. 162: Robert Gerald, born 13 Feb 1909 at Kilfinane, son of Thomas McCarthy, merchant, Kilfinane, and Nora McCarthy formerly Fitzgerald; informant Catherine M[?] (Frost?), present at birth, Kilfinane; registered 24 Feb 1909"
            if x["type"] == "DEAT":
                x["place"] = "66 Main Street, Cashel, Tipperary, Ireland"
                x["note"] = "Register 1967 (Cashel district), no. 394: Robert Gerard McCarthy, married, 58, bank manager, died 1 May 1967 at 66 Main Street, Cashel; coronary thrombosis, arteriosclerosis, certified; informant Catherine McCarthy, widow, 66 Main Street, Cashel; registered 10 May 1967"
        P["I262552053082"]["events"].append(e("OCCU", "Bank manager", "1 May 1967", [1967, 5, 1], "66 Main Street, Cashel, Tipperary, Ireland"))
        note("I262552053082", "His civil birth register (Kilfinane, 13 February 1909) names his parents as Thomas McCarthy, merchant, and Nora McCarthy formerly Fitzgerald. So 'John McCarthy, banker' in his 1941 marriage register was a slip: John was his grandfather. He died at 66 Main Street, Cashel (not Clonmel, as the tree had), on 1 May 1967, a bank manager.")
    LOG.append("Kilfinane headstone and civil registers (12 Dec 2026): Robert G. McCarthy's birth register names Thomas McCarthy and Nora Fitzgerald (the 1941 'John McCarthy, banker' was a slip); he died at 66 Main Street, Cashel, a bank manager. New: Mary Teresa McCarthy (about 1861-1892), daughter of John and Kate, who married William Coman of Tipperary in 1887.")


# Placeholders for empty places in John McCarthy's 3x great-grandparent row (John's request, 12 Dec 2026):
# a page to hold the research notes and the searches already made. Shown dashed on the tree; no certainty level.
PLACEHOLDERS = {
    # family id: (placeholder id, line surname, child it explains)
    "FAHERNSR": ("IUNK_AHERN_M", "Ahern", "mother of Michael Ahern (born about 1837), shipwright of Youghal"),
    "FCARRSR": ("IUNK_CARR_M", "Carr", "mother of Henry Carr (born about 1828) of Lisbigney, Ballinakill"),
    "FWARRENW": ("IUNK_WARREN_M", "Warren", "mother of Mary Warren, who married Henry Carr at Abbeyleix in 1855"),
    "F76": ("IUNK_DANIEL_M", "Daniel", "mother of James Daniel (born about 1824) of Raheenarran"),
    "F70": ("IUNK_BOYLE_M", "Boyle", "mother of Anne Boyle (born about 1827), who married James Daniel in 1853"),
}


def gen5_12dec2026(d):
    """3x great-grandparents, 12 Dec 2026: placeholders for the unknown mothers, and Kate Dillon's probable
    parents John Dillon and Ellen Quaid of Kilfinane, with her siblings, from the Kilfinane Catholic registers. Runs once."""
    P, F = d["people"], d["families"]
    for fid, (pid, line, why) in PLACEHOLDERS.items():
        if fid in F and not F[fid].get("wife") and pid not in P:
            P[pid] = {"id": pid, "given": "Unknown", "surname": f"({line})", "sex": "F", "famc": [], "fams": [fid],
                      "events": [], "media": [], "cites": [], "placeholder": True}
            F[fid]["wife"] = pid
            note(pid, f"Placeholder for an unknown ancestor: the {why}. Her name is not yet known. This page keeps the research done so far, so that it is not repeated.")
    if "I262552335905" in P and "IDILLONJOHN1834" not in P:
        def e(t, label, date, sort, place=None, note_=None):
            x = {"type": t, "label": label, "date": date, "sort": sort}
            if place: x["place"] = place
            if note_: x["note"] = note_
            return x
        K = "Kilfinane, Limerick, Ireland"
        def person(pid, given, surname, sex, events):
            P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [], "events": events, "media": [], "cites": []}
        person("IDILLONJOHN1834", "John", "Dillon", "M", [e("BIRT", "Birth", "bef 1814", [1813, 0, 0], None, "Estimated: his first known child was baptised in 1834")])
        person("IQUAIDELLEN", "Ellen", "Quaid", "F", [e("BIRT", "Birth", "bef 1816", [1815, 0, 0], None, "Estimated from her children's baptisms, 1834-1840")])
        person("IDILLONELLEN1834", "Ellen", "Dillon", "F", [e("BAPM", "Baptism", "18 Sep 1834", [1834, 9, 18], K, "Ellena, daughter of John Dillon and Ellen Quaid of Kilfinane; sponsors Edmund Wal[sh?] and Ellen Carroll (register image read)")])
        person("IDILLONJOHN1837", "John", "Dillon", "M", [e("BAPM", "Baptism", "Nov 1837", [1837, 11, 0], K, "Joannes, son of John and Ellen Dillon (Ancestry index; image not yet read)")])
        person("IDILLONPATRICK1840", "Patrick", "Dillon", "M", [e("BAPM", "Baptism", "20 Apr 1840", [1840, 4, 20], K, "Patritius, son of John Dillon and Elena Quaid of Kilfinane; sponsors Michael Carroll and Ellen F[?] (register image read)")])
        F["FDILLON1834"] = {"id": "FDILLON1834", "husb": "IDILLONJOHN1834", "wife": "IQUAIDELLEN",
                            "chil": ["IDILLONELLEN1834", "I262552335905", "IDILLONJOHN1837", "IDILLONPATRICK1840"], "events": []}
        for x in ("IDILLONJOHN1834", "IQUAIDELLEN"): P[x]["fams"].append("FDILLON1834")
        for x in F["FDILLON1834"]["chil"]: P[x]["famc"].append("FDILLON1834")
        k = P["I262552335905"]
        for x in k["events"]:
            if x["type"] == "BIRT": x.update({"date": "abt 1836", "sort": [1836, 3, 0], "place": K})
        k["events"].append(e("BAPM", "Baptism", "18 Mar 1836", [1836, 3, 18], K,
            "Probable: Catherina, daughter of John Dillane [Dillon] and Ellen [Q]uaid [?, under an ink blot] of Kilfinane; sponsors William Brien and Johanna Dillon (register image read)"))
        note("I262552335905", "PROBABLE parents added: John Dillon and Ellen Quaid of Kilfinane. Catherine, daughter of John Dillane and Ellen [Quaid?], was baptised at Kilfinane on 18 March 1836 (sponsors William Brien and Johanna Dillon). She is the only Catherine Dillon baptised in the Kilfinane registers in the 1830s, and her sister Ellen (1834) and brother Patrick (1840) were baptised to John Dillon and Ellen Quaid. Kate named a daughter Ellen. Not proven: no record names Kate's parents.")
        note("IDILLONJOHN1834", "Added as the probable father of Kate Dillon (Mrs John McCarthy) from the Kilfinane Catholic baptisms of 1834-1840. A John Dillon witnessed the marriage of William Riordan and Maria Dillon at Kilfinane on 11 November 1854: possibly this John, or his son, and Maria possibly an elder daughter.")
        note("IQUAIDELLEN", "Added as the probable mother of Kate Dillon. Her surname is clear in the 1834 and 1840 baptisms ('Quaid', written above a struck-out word in 1834) and partly blotted in 1836.")
    LOG.append("3x great-grandparents (12 Dec 2026): placeholders added for five unknown mothers; Kate Dillon's probable parents John Dillon and Ellen Quaid of Kilfinane added with her siblings Ellen (1834), John (1837) and Patrick (1840).")


def ourirish_12dec2026(d):
    """Kilfinane Coshlea Historical Society, 1911 Census Project (ouririshheritage.org), Mortlestown houses 2 and 3,
    with the notices and photographs on those pages (added at John McCarthy's request, 12 Dec 2026). Runs once."""
    P, F = d["people"], d["families"]
    if "IREARDONMARYANNE" in P: return
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    def person(pid, given, surname, sex, events, aka=None):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [], "events": events, "media": [], "cites": []}
        if aka: P[pid]["aka"] = aka
    def fam(fid, h, w, kids=(), events=()):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": list(kids), "events": list(events)}
        for x in (h, w):
            if x: P[x]["fams"].append(fid)
        for k in kids: P[k]["famc"].append(fid)
    def add(pid, *evs):
        if pid in P: P[pid]["events"].extend(evs)
    SRC = "Kilfinane Coshlea Historical Society, 1911 Census Project, ouririshheritage.org"
    GLAS = "Glasnevin Cemetery, Dublin, Ireland"
    # ---- McCarthys, house 2 ----
    add("I262552336254", e("OCCU", "General merchant", "", None, "Lower Main Street, Kilfinane, Limerick, Ireland", SRC))
    if "I262552335905" in P:
        aka = P["I262552335905"].setdefault("aka", [])
        if "Mary Katherine Dillon" not in aka: aka.append("Mary Katherine Dillon")
    fam7 = next((f for f in P.get("I262552336254", {}).get("fams", []) if F[f].get("wife") == "I262552335905"), None)
    if fam7:
        person("IMCCPATRICKJ", "Patrick Joseph", "McCarthy", "M", [e("EMIG", "Emigration", "1888", [1888, 0, 0], "United States", "Elder brother of Thomas Patrick; emigrated to the US the year after their father died (" + SRC + ")")])
        F[fam7]["chil"].append("IMCCPATRICKJ"); P["IMCCPATRICKJ"]["famc"].append(fam7)
        note("IMCCPATRICKJ", "Added from the Kilfinane Coshlea Historical Society's biography of his brother Thomas Patrick: 'his elder brother Patrick Joseph' emigrated to the US in 1888, leaving Thomas to run the shop and funeral business. His baptism (Kilfinane, about 1858-1866) is not yet found.")
    TP = "I262552053966"
    if TP in P:
        add(TP, e("OCCU", "Merchant, undertaker and horse breeder", "", None, "Kilfinane, Limerick, Ireland", "Grocery and bar, bakery, oil and paint store, flour and meal, coffin-making and funerals; stallions and brood mares at Sycamore Lodge (" + SRC + ")"),
                e("RESI", "Residence", "1911", [1911, 0, 0], "Sycamore Lodge, Mortlestown, Ardpatrick, Limerick, Ireland", "Mortlestown house no. 2 in the 1911 census"),
                e("BURI", "Burial", "11 Oct 1913", [1913, 10, 11], "Kilfinane, Limerick, Ireland", "Kilfinane Old Cemetery, from St Andrew's Church (death notice)"),
                e("PROB", "Probate", "Feb 1914", [1914, 2, 0], None, "Effects £2,960, granted to his widow Norah"))
        for f in P[TP]["fams"]:
            for x in F[f]["events"]:
                if x["type"] == "MARR": x.update({"date": "5 Feb 1896", "sort": [1896, 2, 5]})
        note(TP, "From the Kilfinane Coshlea Historical Society (1911 Census Project, Mortlestown house no. 2): married Norah Fitzgerald on 5 February 1896; manager and treasurer of the Kilfinane hurling club that won Limerick's first All-Ireland title (1897); buried in Kilfinane Old Cemetery; his effects (£2,960) went to his widow in February 1914.")
    add("I262552335782", e("BURI", "Burial", "31 Mar 1945", [1945, 3, 31], GLAS, "Removed from St Joseph's Church, Berkeley Street; funeral private (death notice)"))
    if "I262552335783" in P:
        person("IBARRYDAVID", "David", "Barry", "M", [e("OCCU", "Secretary, Irish Tourist Association", "1945", [1945, 0, 0], None, "Chief executive of the Irish Tourist Association, later Bord Fáilte")])
        fam("FBARRY", "IBARRYDAVID", "I262552335783")
        add("I262552335783", e("DEAT", "Death", "6 Mar 1963", [1963, 3, 6], "38 Stanhope Avenue, Finchley, London, England", "At her residence; 'Kathleen (Kitty), relict of David Barry, late of Mount Merrion, Co. Dublin' (death notice)"),
            e("BURI", "Burial", "Mar 1963", [1963, 3, 0], GLAS, "Mass at the Carmelite Church, Whitefriar Street"))
        note("I262552335783", "Married David Barry, secretary and later chief executive of the Irish Tourist Association (later Bord Fáilte). Died at Finchley, London, on 6 March 1963, aged 64, and was buried at Glasnevin (Kilfinane Coshlea Historical Society, Mortlestown house no. 2).")
    if "I262552326992" in P:
        person("IFROSTINA", "Ina", "Frost", "F", [])
        fam("FMACCARTHYJM", "I262552326992", "IFROSTINA", events=[e("MARR", "Marriage", "Sep 1926", [1926, 9, 0], "Limerick, Ireland")])
        P["I262552326992"]["events"] = [x for x in P["I262552326992"]["events"] if x["type"] != "MARR"]
        add("I262552326992", e("OCCU", "Army officer (Colonel)", "", None, None, "Commandant, Galtee Battalion; adjutant, East Limerick Brigade; divisional V.O.C. and adjutant, 4th Southern Division (War of Independence); later GHQ training and intelligence staff, Defence Forces"),
            e("DEAT", "Death", "12 Jul 1976", [1976, 7, 12], "St Mary's Hospital, Dublin, Ireland", "Aged 79; of Dunard, 223 Cabra Road, Dublin (obituary)"),
            e("BURI", "Burial", "14 Jul 1976", [1976, 7, 14], GLAS, "From the Church of the Most Precious Blood, Cabra West"))
    add("I262553183440", e("OCCU", "Solicitor", "1930", [1930, 0, 0], "Kilfinane, Limerick, Ireland", "Qualified 1930; legal assistant, Central Office, Land Registry, Dublin, from 1938; later state solicitor"),
        e("BURI", "Burial", "18 Jan 1997", [1997, 1, 18], "Kilfinane, Limerick, Ireland", "Kilfinane Cemetery, after Mass at St Patrick's, Ardpatrick; removal from John McCarthy & Sons Funeral Home, Kilfinane; of Sycamore House, Ardpatrick"))
    add("I262552053082", e("BURI", "Burial", "3 May 1967", [1967, 5, 3], "Kilfinane, Limerick, Ireland", "After Requiem Mass at St John the Baptist, Cashel (death notice)"))
    if "I262552337662" in P:
        aka = P["I262552337662"].setdefault("aka", [])
        if "Sister Brendan" not in aka: aka.append("Sister Brendan")
        add("I262552337662", e("OCCU", "Presentation Sister (Sr Brendan)", "Nov 1930", [1930, 11, 0], "Wicklow, Ireland", "Entered the Presentation Order at Wicklow in 1930, after matriculating"),
            e("BURI", "Burial", "5 Oct 2003", [2003, 10, 5], "Mainham Cemetery, Clane, Kildare, Ireland", "Died at the Presentation Convent, Kilcock (formerly Clane)"))
    add("I262552337659", e("OCCU", "Hurler", "", None, None, "Limerick: All-Ireland medals 1934 and 1936; Munster 1933-36; five National Leagues 1934-38; four Railway Cups. In New York he reorganised the Limerick team in 1951 and managed it to the 1962 New York championship"))
    # ---- Fitzgeralds, house 3 ----
    W = "I262553312187"
    if W in P:
        M = "Mortlestown, Ardpatrick, Limerick, Ireland"
        person("IREARDONMARYANNE", "Mary Anne", "Reardon", "F", [e("DEAT", "Death", "22 Feb 1922", [1922, 2, 22], M, "Register: Mary Anne Fitzgerald, widow, 82, farmer; arteriosclerosis, influenza and pneumonia 6 days; informant Maurice M. Fitzgerald, son, present at death; registered 2 Dec 1922")])
        person("IFITZMARIATROCHE", "Mary Teresa (Maria)", "Fitzgerald", "F", [e("BIRT", "Birth", "abt 1880", [1880, 0, 0], M, "29 in 1911; 86 at death"), e("DEAT", "Death", "7 Mar 1966", [1966, 3, 7], "Fairyfield, Kilmallock, Limerick, Ireland", "Mary T. Roche (née Fitzgerald), of Mortlestown, at her daughter's residence (death notice)")], ["Mary T. Roche"])
        person("IFITZMAURICEDR", "Maurice M.", "Fitzgerald", "M", [e("BIRT", "Birth", "23 Nov 1881", [1881, 11, 23], M), e("OCCU", "Doctor", "", None, "Ardpatrick, Limerick, Ireland", "Educated in Glasgow; doctor to the East Limerick Brigade, 1920-21"),
            e("DEAT", "Death", "20 Sep 1940", [1940, 9, 20], "Ardpatrick, Limerick, Ireland", "At his residence"), e("BURI", "Burial", "22 Sep 1940", [1940, 9, 22], "The Abbey, Ballyorgan, Limerick, Ireland")], ["Dr Maurice Fitzgerald"])
        person("IFITZELLENEILY", "Ellen (Eily)", "Fitzgerald", "F", [e("BIRT", "Birth", "abt 1880", [1880, 0, 0], M, "27 in 1911; 79 at death"), e("DEAT", "Death", "25 Aug 1959", [1959, 8, 25], M, "At her residence, Mortlestown (death notice)"), e("BURI", "Burial", "27 Aug 1959", [1959, 8, 27], "The Abbey, Ballyorgan, Limerick, Ireland")])
        person("IFITZMARGARETM", "Margaret M.", "Fitzgerald", "F", [e("BIRT", "Birth", "abt 1885", [1885, 0, 0], M, "26 in the 1911 census")])
        fam("FFITZWILLIAM", W, "IREARDONMARYANNE", ["IFITZMARIATROCHE", "IFITZMAURICEDR", "IFITZELLENEILY", "IFITZMARGARETM"])
        add(W, e("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], M, "Head of Mortlestown house no. 3, aged 60, with his wife Mary Anne, children Maurice, Maria, Ellen and Margaret M., and a nephew, William Fitzgerald, 26"))
        note(W, "His family at Mortlestown house no. 3 in 1911 (Kilfinane Coshlea Historical Society, 1911 Census Project): wife Mary Anne (Reardon), sons and daughters Maurice (Dr Maurice Fitzgerald, 1881-1940), Maria (Mary T. Roche), Ellen (Eily) and Margaret M., and a nephew William Fitzgerald, 26, whose parents are not known.")
        note("IREARDONMARYANNE", "Wife of William Fitzgerald of Mortlestown; her maiden name Reardon is from the Kilfinane Coshlea Historical Society's page. Her age at death (82) does not fit her age in 1911 (60); one of the two is wrong.")
    LOG.append("Kilfinane Coshlea Historical Society, Mortlestown 1911 (12 Dec 2026): Thomas Patrick McCarthy's family details, burials and spouses (Ina Frost, David Barry); his elder brother Patrick Joseph; William Fitzgerald's wife Mary Anne Reardon and children, including Dr Maurice Fitzgerald (1881-1940).")


def ahern_12dec2026(d):
    """Michael Ahern of Youghal: his civil death entry (Youghal 1914, no. 474), read from the register image John
    McCarthy downloaded, 12 Dec 2026. Runs once."""
    P = d["people"]; M = "I262553312930"
    if M not in P or any(e["type"] == "DEAT" for e in P[M]["events"]): return
    P[M]["events"].append({"type": "DEAT", "label": "Death", "date": "2 Jan 1914", "sort": [1914, 1, 2],
        "place": "Market Place, Youghal, Cork, Ireland",
        "note": "Civil register, Youghal 1914 no. 474: widower, 77, shopkeeper; cystitis, collapse (certified); informant Margaret Keeffe, present at death, Chapel Lane; registered 5 Jan 1914"})
    LOG.append("Michael Ahern of Youghal: death 2 Jan 1914, Market Place, aged 77 (civil register image).")


def flyn_14dec2026(d):
    """John's decision, 14 Dec 2026: name the Ahern mother as Mary Flyn, tentatively (Killeagh baptism, 9 Nov 1836)."""
    P = d["people"]; m = P.get("IUNK_AHERN_M")
    if not m or not m.get("placeholder"): return
    m.update(given="Mary", surname="Flyn", placeholder=False, aka=["Mary Flynn"])
    m["events"] = [{"type": "NOTE", "label": "Identification", "date": "", "place": "Killeagh, Cork, Ireland",
        "note": "Tentative: named only as the mother at the baptism of Michael, son of Michael Ahern and Mary Flyn, Killeagh, 9 Nov 1836."}]
    for f in ("FAHERNSR",):
        F = d["families"].get(f)
        if F: F.setdefault("events", [])
    LOG.append("Mother of Michael Ahern of Youghal named tentatively as Mary Flyn (Killeagh baptism 1836).")


def warren_14dec2026(d):
    """The Warrens of Lisbigny and Stewart's Grove (14 Dec 2026). William Warren, father of Mary (Mrs Henry Carr),
    held Curraghacronacon (beside Lisbigney) and Stewartsgrove in 1842 and 1850. Rev. Thomas Warren's genealogy
    (1902, pp. 315-316) gives the family of Lisbigny and Stewart's Grove: Thomas, his son John (tombstone at
    Clonking) and John's sons by Elizabeth Power, including 'William of Lisbigny' and John Ralph Warren (d. 1862).
    William is attached to John and Elizabeth TENTATIVELY: the book says William of Lisbigny died unmarried.
    Runs once."""
    P, F = d["people"], d["families"]
    W = "IWARRENWILL"
    if W not in P or "IWARRENJOHN_LIS" in P: return
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    def person(pid, given, surname, sex, events, aka=None):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                  "events": events, "media": [], "aka": aka or [], "cites": []}
    LIS = "Lisbigney, Ballinakill, Laois, Ireland"
    BOOK = "Rev. Thomas Warren, A History and Genealogy of the Warren Family (1902), pp. 315-316"
    # William's own land, 1842 and 1850
    w = P[W]
    w["events"] += [
        e("RESI", "Residence", "1842", [1842, 0, 0], "Curraghacronacon, Abbeyleix, Laois, Ireland",
          "Valuation Office books, 1842 (FamilySearch index QVMG-RQM2): William Warren, Curraghacronacon, Abbeyleix, barony of Cullenagh"),
        e("RESI", "Residence", "1842", [1842, 0, 1], "Stewartsgrove, Abbeyleix, Laois, Ireland",
          "Valuation Office books, 1842 (FamilySearch index QVMG-RW98): William Warren, Stewartsgrove, Abbeyleix, barony of Clarmallagh. Probably the same man as at Curraghacronacon"),
        e("PROP", "Land", "1850", [1850, 0, 0], "Curraghacronacon, Abbeyleix, Laois, Ireland",
          "Griffith's Valuation (printed 1850): the whole townland, house, offices and land, 131a 1r 33p, held from Viscount de Vesci, valued at GBP 80; he sublet houses to Finton Keegan, Jeremiah Corrigan and John Fitzpatrick"),
        e("PROP", "Land", "1850", [1850, 0, 1], "Stewartsgrove, Abbeyleix, Laois, Ireland",
          "Griffith's Valuation (printed 1850): 'William Waring', house, offices and land, 93a 1r 28p, held from Robert U. P. Fitzgerald, valued at GBP 46 15s. Probably William Warren: the 1842 valuation books index him there as Warren"),
    ]
    note(W, "He farmed about 225 acres in 1850: the whole of Curraghacronacon (131 acres, from Viscount de Vesci), which borders Lisbigney, and 93 acres at Stewartsgrove (printed 'William Waring', from Robert U. P. Fitzgerald). The 1842 valuation books index a William Warren in both townlands.")
    note(W, "Parents added TENTATIVELY (14 Dec 2026): John Warren of Lisbigny and Elizabeth Power. Rev. Thomas Warren's genealogy (1902) names a 'William of Lisbigny' among the sons of John Warren and Elizabeth Power, of 'the Warrens of Lisbigny and Stewart's Grove', and this William held land at Stewartsgrove and next to Lisbigney in 1842-1850. Against it: the book says that William 'died unmarried'. Mary Warren's son was born at Lisbigney about 1857.")
    # the Lisbigny family
    person("IWARRENTHOMAS_LIS", "Thomas", "Warren", "M",
           [e("RESI", "Residence", "", None, LIS, "'Thomas Warren, the first of the family known, was of Lisbigny, and was an only-surviving child' (" + BOOK + ")")])
    person("IWARRENJOHN_LIS", "John", "Warren", "M",
           [e("RESI", "Residence", "", None, LIS, "Of Lisbigny (" + BOOK + ")"),
            e("BURI", "Burial", "", None, "Clonkeen graveyard, Lisbigney, Laois, Ireland",
              "'The burying-place of the family was in Clonking graveyard on the lands of Lisbigny, where there is a flat tombstone to the memory of Mr. John Warren, but the inscription is mostly obliterated' (" + BOOK + ")")])
    person("IPOWERELIZ_LIS", "Elizabeth", "Power", "F",
           [e("NOTE", "Marriage", "", None, None, "Second wife of John Warren of Lisbigny; 'Elizabeth Power (Le Poer)' (" + BOOK + ")")], aka=["Elizabeth Le Poer"])
    person("IWARRENJOHNRALPH", "John Ralph", "Warren", "M",
           [e("PROP", "Land", "1844", [1844, 0, 0], "Curraclone, Laois, Ireland", "Valuation Office books, 1844 (FamilySearch index QVMG-JN53): John Ralph Warren, Curraclone, Queen's County"),
            e("RESI", "Residence", "", None, "Upper Baggot Street, Dublin, Ireland", BOOK),
            e("DEAT", "Death", "1862", [1862, 0, 0], "Dublin, Ireland", "Died in 1862 (" + BOOK + "); married Caroline Turpin, who died in 1846 aged 56; father of Rev. John Thomas Warren (1820-1897), rector of Ballymascanlon")])
    F["FWARRENLIS1"] = {"id": "FWARRENLIS1", "husb": "IWARRENTHOMAS_LIS", "wife": None, "chil": ["IWARRENJOHN_LIS"], "events": []}
    F["FWARRENLIS2"] = {"id": "FWARRENLIS2", "husb": "IWARRENJOHN_LIS", "wife": "IPOWERELIZ_LIS", "chil": [W, "IWARRENJOHNRALPH"], "events": []}
    P["IWARRENTHOMAS_LIS"]["fams"].append("FWARRENLIS1"); P["IWARRENJOHN_LIS"]["famc"].append("FWARRENLIS1")
    for x in ("IWARRENJOHN_LIS", "IPOWERELIZ_LIS"): P[x]["fams"].append("FWARRENLIS2")
    for x in F["FWARRENLIS2"]["chil"]: P[x]["famc"].append("FWARRENLIS2")
    note("IWARRENTHOMAS_LIS", "Added 14 Dec 2026 from Rev. Thomas Warren's genealogy (1902, p. 315): the first known of the Warrens of Lisbigny and Stewart's Grove. His link to William Warren of Curraghacronacon is through John, and that step is tentative.")
    note("IWARRENJOHN_LIS", "Added 14 Dec 2026 from Rev. Thomas Warren's genealogy (1902, pp. 315-316). He married twice; his first wife (name not known) had no children. By Elizabeth Power (Le Poer) he had Thomas and Eliza, who died before him, William 'of Lisbigny, who died unmarried', other daughters who married, and John Ralph Warren.")
    note("IPOWERELIZ_LIS", "Added 14 Dec 2026 from Rev. Thomas Warren's genealogy (1902, p. 315): second wife of John Warren of Lisbigny.")
    note("IWARRENJOHNRALPH", "Added 14 Dec 2026 from Rev. Thomas Warren's genealogy (1902, p. 316), as a brother of William of Lisbigny. A 1844 Valuation Office entry for him at Curraclone, Queen's County, shows he still held land in the county.")
    LOG.append("Warrens of Lisbigny and Stewart's Grove (14 Dec 2026): William Warren's land in 1842 and 1850 (Curraghacronacon and Stewartsgrove); Thomas Warren, John Warren and Elizabeth Power, and John Ralph Warren added from Rev. Thomas Warren's genealogy (1902). William's link to John and Elizabeth is tentative.")


def daniel_14dec2026(d):
    """John Daniel of Raheen: his death register found (14 Dec 2026). Died 14 Feb 1864 at Raheen, married,
    aged 82, labourer; informant his son Samuel. Runs once."""
    P = d["people"]; J = "I262553837161"
    if J not in P: return
    ev = P[J]["events"]
    if any(e.get("date") == "14 Feb 1864" for e in ev): return
    for e in ev:
        if e["type"] == "BIRT":
            e.update(date="abt 1782", sort=[1782, 0, 0], note="Aged 82 at his death in February 1864")
        if e["type"] == "DEAT":
            e.update(date="14 Feb 1864", sort=[1864, 2, 14], place="Raheen, Fiddown, Kilkenny, Ireland",
                     note="Civil death register, Whitechurch district, Carrick-on-Suir union, no. 20: John Daniel, Raheen, married, 82, labourer, bronchitis; informant Samuel Daniel (his mark), present at death, Raheen. PROBABLE: Samuel was his son")
    note(J, "Death found 14 Dec 2026: 14 February 1864 at Raheen, aged 82, 'married', a labourer; reported by his son Samuel. His wife was therefore alive in 1864.")
    LOG.append("John Daniel of Raheen (14 Dec 2026): death 14 Feb 1864 at Raheen, aged 82 (informant his son Samuel); birth now about 1782.")


def danielwife_14dec2026(d):
    """John's decision, 14 Dec 2026: name John Daniel's wife tentatively as Mary (maiden name unknown):
    Mary Daniel, widow of John Daniel farmer, d. Ballycahane (Portlaw district, Co. Waterford) 13 Aug 1864 aged 72."""
    P = d["people"]; m = P.get("IUNK_DANIEL_M")
    if not m or not m.get("placeholder"): return
    m.update(given="Mary", surname="", placeholder=False)
    m["events"] = [
        {"type": "BIRT", "label": "Birth", "date": "abt 1792", "sort": [1792, 0, 0], "note": "Aged 72 at death"},
        {"type": "DEAT", "label": "Death", "date": "13 Aug 1864", "sort": [1864, 8, 13], "place": "Ballycahane, Guilcagh, Waterford, Ireland",
         "note": "Civil death register, Portlaw district, Carrick-on-Suir union, no. 85: Mary Daniel, widow, 72, 'wife of John Daniel, farmer'; informant John Daniel, son, Ballycahane. TENTATIVE identification as the widow of John Daniel of Raheen (d. Feb 1864)."}]
    LOG.append("Wife of John Daniel of Raheen named tentatively as Mary (d. Ballycahane, Portlaw district, 13 Aug 1864, aged 72).")


def deacon_14dec2026(d):
    """Hint sweep, 14 Dec 2026: Moses Kennington (b. 1787) married Rose Deacon by licence, 1825 (Ossory and Ferns bond indexes)."""
    P, F = d["people"], d["families"]; r = P.get("I262553185313")
    if not r or r.get("surname"): return
    r["surname"] = "Deacon"
    fam = next((f for f in r["fams"] if F[f]["husb"] == "I262553185312"), None)
    if fam:
        F[fam].setdefault("events", []).append({"type": "MARR", "label": "Marriage licence", "date": "1825", "sort": [1825, 0, 0],
            "place": "Diocese of Ossory, Kilkenny, Ireland",
            "note": "Ireland, Diocesan and Prerogative Marriage Licence Bonds Indexes: Moses Kennington and Rose Deacon, 1825, indexed under both Ossory and Ferns (FamilySearch WG49-RJN2, WG49-NC6Z). PROBABLE: name, date and diocese fit; Rose is shown as born about 1800."})
    note("I262553185313", "Maiden name Deacon added 14 Dec 2026 from the 1825 marriage licence index (Moses Kennington and Rose Deacon). A different Moses Kenington married Susanna Deacon in Co. Waterford in 1838: the Deacons and Kenningtons intermarried more than once.")
    LOG.append("Rose, wife of Moses Kennington (b. 1787): surname Deacon from the 1825 Ossory/Ferns marriage licence index.")


def census1926_14dec2026(d):
    """Hint sweep, 14 Dec 2026: Robert Gerald McCarthy in the 1926 census at Mortlestown."""
    P = d["people"]; r = P.get("I262552053082")
    if not r or any(e.get("date") == "1926" for e in r["events"]): return
    r["events"].append({"type": "RESI", "label": "Residence", "date": "1926", "sort": [1926, 4, 18],
        "place": "Mortlestown, Ardpatrick, Limerick, Ireland",
        "note": "Ireland, 1926 Census of the Irish Free State (Ancestry): Robert G McCarthy, 17, single, born Limerick, brother of the head of household, Mortlestown, Ardpatrick electoral division; Roman Catholic; speaks English."})
    LOG.append("Robert Gerald McCarthy: 1926 census residence at Mortlestown (Ancestry hint accepted).")


def gamble_15dec2026(d):
    """The Cullinagh Cottage bible, 15 Dec 2026. Richard Gamble's own statement of 1889, transcribed from
    the family bible in 1936 and attached to his Ancestry page, lists his parents, his wife's father and
    twelve children, and carries the family back to Thomas Gamble, who leased Cullinagh in 1695.
    Seven of the twelve children were not in the tree. Runs once."""
    P, F = d["people"], d["families"]
    R, C = "I262557103200", "I262557103201"
    if R not in P or "IGAMBLEGEORGE1839" in P:
        return
    K = "Cullinagh, Kilmeaden, Waterford, Ireland"
    BIBLE = ("the Cullinagh Cottage bible, transcribed in 1936 and shared on Ancestry in 2019 "
             "('Transcribed From Cullinagh Cottage Bible in 1936 Plus Notes')")

    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x

    def person(pid, given, surname, sex, events):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                  "events": events, "media": [], "cites": []}

    def child(pid, given, sex, events):
        person(pid, given, "Gamble", sex, events)
        F["F60"]["chil"].append(pid)
        P[pid]["famc"].append("F60")

    # ---- The seven children the tree did not have ----
    child("IGAMBLEANN1838", "Ann", "F", [e("BIRT", "Birth", "8 Mar 1838", [1838, 3, 8], K)])
    child("IGAMBLEGEORGE1839", "George", "M", [
        e("BIRT", "Birth", "30 Dec 1839", [1839, 12, 30], K),
        e("DEAT", "Death", "15 Feb 1912", [1912, 2, 15], "Kilmeadan, Waterford, Ireland",
          "Civil death register, Waterford district, 1912: George Gamble, aged 72, which fits the bible's birth date exactly (irishgenealogy.ie cide-5223132). Register image not yet read.")])
    child("IGAMBLEROBERT1841", "Robert", "M", [
        e("BIRT", "Birth", "7 Nov 1841", [1841, 11, 7], K),
        e("OCCU", "Occupation", "1882", [1882, 0, 0], "Dublin, Ireland"),
        e("DEAT", "Death", "1882", [1882, 11, 14], "Dublin, Ireland",
          "His father wrote that Robert 'was a large merchant tailor in Dublin and doing a flourishing business when he died of heart disease'. The transcription reads 'died in Dublin No. 14, 1882', probably Nov. 14."),
        e("BURI", "Burial", "1882", [1882, 11, 0], "Mount Jerome Cemetery, Dublin, Ireland")])
    child("IGAMBLETHOMAS1844", "Thomas", "M", [
        e("BIRT", "Birth", "6 Feb 1844", [1844, 2, 6], K),
        e("DEAT", "Death", "17 Aug 1923", [1923, 8, 17], None,
          "From a later hand in the 1936 transcription: 'DIED AUG 17, 1923'.")])
    child("IGAMBLESUSAN1847", "Susan", "F", [
        e("BIRT", "Birth", "21 Mar 1847", [1847, 3, 21], K),
        e("DEAT", "Death", "27 Jun 1927", [1927, 6, 27], None,
          "From a later hand in the 1936 transcription: 'DIED JUNE 27, 1927'.")])
    child("IGAMBLEMARIA1850", "Maria", "F", [
        e("BIRT", "Birth", "15 Mar 1850", [1850, 3, 15], K),
        e("DEAT", "Death", "11 Oct 1851", [1851, 10, 11], K)])
    child("IGAMBLECATHE1860", "Catherine Elizabeth", "F", [
        e("BIRT", "Birth", "19 Jul 1860", [1860, 7, 19], K,
          "Twin of her brother Richard"),
        e("DEAT", "Death", "26 Jun 1945", [1945, 6, 26], None,
          "From a later hand in the 1936 transcription: 'DIED June 26th 1945'.")])

    # ---- Two of their marriages, found in the civil indexes ----
    person("ITHOMPSONJOSEPH", "Joseph", "Thompson", "M", [])
    F["FTHOMPSON1863"] = {"id": "FTHOMPSON1863", "husb": "ITHOMPSONJOSEPH", "wife": "I262558570926", "chil": [],
                          "events": [e("MARR", "Marriage", "25 Jul 1863", [1863, 7, 25], "Waterford, Ireland",
                                       "Civil marriage index, Waterford district, 25 July 1863 (irishgenealogy.ie cima-3323147). Register image not yet read.")]}
    P["ITHOMPSONJOSEPH"]["fams"].append("FTHOMPSON1863")
    P["I262558570926"]["fams"].append("FTHOMPSON1863")
    person("IJOHNSTONEDWARD", "Edward", "Johnston", "M", [])
    F["FJOHNSTON1874"] = {"id": "FJOHNSTON1874", "husb": "IJOHNSTONEDWARD", "wife": "IGAMBLESUSAN1847", "chil": [],
                          "events": [e("MARR", "Marriage", "7 Jan 1874", [1874, 1, 7], "Waterford, Ireland",
                                       "Civil marriage index, Waterford district, 7 January 1874 (irishgenealogy.ie cima-2832703). Register image not yet read.")]}
    P["IJOHNSTONEDWARD"]["fams"].append("FJOHNSTON1874")
    P["IGAMBLESUSAN1847"]["fams"].append("FJOHNSTON1874")

    # ---- Dates the bible corrects ----
    for x in P["I262553185316"]["events"]:
        if x["type"] == "BIRT":
            x.update(date="19 May 1845", sort=[1845, 5, 19], place=K,
                     note="Corrected 15 Dec 2026. The bible gives 19 May 1845; the tree had 13 January 1845. Her civil death entry (Waterford, 1884) gives her age as 38, which fits 19 May 1845 and not January.")
    for x in P["I262558740405"]["events"]:
        if x["type"] == "BIRT":
            x.update(date="19 Jul 1860", sort=[1860, 7, 19], place=K,
                     note="Corrected 15 Dec 2026 from 'about 1861'. The bible gives 19 July 1860, twin with his sister Catherine Elizabeth; his civil death entry (Waterford, 1946) gives his age as 86, which fits.")
    P["I262557103200"]["events"].append(
        e("BAPM", "Baptism", "17 Jun 1812", [1812, 6, 17], "Kilmeaden, Waterford, Ireland",
          "'I was baptized in Kilmeaden church on the 17th of June, 1812, by Rev. Henry Archdale.' The date the tree carries as his birth is in fact his baptism."))
    P["I262557103200"]["events"].append(
        e("PROB", "Probate", "1907", [1907, 0, 0], "Ireland",
          "Calendar of Wills and Administrations, 1907 (Ancestry index of the National Archives of Ireland calendars): Richard Gamble, died 31 Mar 1907, Waterford; primary beneficiary Richard Gamble, which will be his youngest son. The calendar page itself, with the value of the effects, has not been read."))

    # ---- The male line above George, as Richard Gamble wrote it in 1889 ----
    gens = [("IGAMBLERICHARD1744", "Richard", "abt 1744", [1744, 0, 0], "Father of George. ThruLines offers a Richard (or Robert) Gamble, 1744-1797, married to Jane Cronyn, in this place; the forename agrees with the bible, but the dates and the wife come from other people's trees and are not proven."),
            ("IGAMBLERICHARD_C2", "Richard", None, [1710, 0, 0], "Grandfather of George. Named only in the 1889 statement."),
            ("IGAMBLETHOMAS_C3", "Thomas", None, [1680, 0, 0], "Richard Gamble's great-great-grandfather, who 'made another division of his part' of Cullinagh about 1819; the land was held in common before that. The only son of his father."),
            ("IGAMBLERICHARD_C4", "Richard", None, [1650, 0, 0], "Eldest son of Thomas of Cullinagh, and the branch from which Richard Gamble of 1812 descended."),
            ("IGAMBLETHOMAS_1695", "Thomas", None, [1620, 0, 0], "Thomas Gamble of Cullinagh, who took a lease of Cullinagh from John Otterington in 1695, 'and that forever'. He left the townland between his sons Richard and William.")]
    below = "I262558740398"   # George Gamble, 1787-1813
    for i, (pid, given, date, sort, why) in enumerate(gens):
        person(pid, given, "Gamble", "M", [e("BIRT", "Birth", date, sort, None, "Estimated from the generations below him")] if date else [])
        fid = "FGAMBLE_C%d" % i
        F[fid] = {"id": fid, "husb": pid, "wife": "", "chil": [below], "events": []}
        P[pid]["fams"].append(fid)
        P[below]["famc"].append(fid)
        note(pid, "Added 15 Dec 2026 from " + BIBLE + ". TENTATIVE: the pedigree rests on one family statement, written in 1889 and copied in 1936. " + why)
        below = pid
    person("IGAMBLEWILLIAM_C", "William", "Gamble", "M", [])
    F["FGAMBLE_C4"]["chil"].append("IGAMBLEWILLIAM_C")
    P["IGAMBLEWILLIAM_C"]["famc"].append("FGAMBLE_C4")
    note("IGAMBLEWILLIAM_C", "Added 15 Dec 2026: the second son of Thomas Gamble of Cullinagh, named in Richard Gamble's 1889 statement as the one 'from whom Thomas and Stephen are descended'. A Stephen Gamble offered his interest in Cullenagh for sale in the Encumbered Estates Court in 1855 and again in the Landed Estates Court in 1864 (landedestates.ie), which fits.")

    note(R, "The Cullinagh Cottage bible, read 15 Dec 2026. Richard Gamble wrote on 1 May 1889: 'I, Richard Gamble of Cullinagh, Kilmeaden, Co. Waterford, am the only son of my father George and his wife Anne Power. I was baptized in Kilmeaden church on the 17th of June, 1812, by Rev. Henry Archdale. I was married on January 28, 1834, to Catherine, second daughter of Robert Acheson of Comragh. She was born Sept. 19, 1817.' He then listed twelve children: Anne (died young), Sarah (16 Sep 1836), Ann (8 Mar 1838), George (30 Dec 1839), Robert (7 Nov 1841), Thomas (6 Feb 1844), Jane (19 May 1845), Susan (21 Mar 1847), Maria (15 Mar 1850, died 11 Oct 1851), John (18 Aug 1853), and the twins Catherine Elizabeth and Richard (19 Jul 1860). In November 1889 he added that he held five and a half acres he had bought, that his eldest son George had the forty plantation acres he had given him, and that he had since bought 'Dillon field' of an acre and a quarter for seventy pounds; both places were rent free for ever. After Catherine died on 3 June 1896 he wrote that they had been married sixty-two and a half years and that she was buried in their tomb in Kilmeaden graveyard, 'where when I die I hope to be with her'.")
    note(R, "His 1889 statement also gives the male line: he was the only son of George, who was the eldest son of Richard, who was the eldest son of Richard, who was the only son of Thomas, who was the eldest son of Richard, who was the eldest son of Thomas of Cullinagh, 'having got a lease of Cullinagh from John Otterington, dated 1695, and that forever'. The 1695 lease is confirmed independently: the Landed Estates database (NUI Galway, estate 3429) records that 'the 1695 original lease was between John Otterington and Thomas Gamble'. Five generations above George were added on that statement alone, as tentative.")
    note(C, "Named in her husband's 1889 bible entry as 'Catherine, second daughter of Robert Acheson of Comragh', born 19 September 1817, and again in his 1896 note as 'my dearly beloved wife Catherine, daughter of Robert Acheson of Comragh', who 'died on June 3, 1896, at 11 A.M., aged seventy-eight years'. Her civil death entry (Waterford district, 1896) gives her age as 78, which agrees (irishgenealogy.ie cide-4110857).")
    note("I262558570915", "Robert Acheson's civil death entry was found on 15 Dec 2026: Kilmacthomas district, 1864, aged 75, which fits a birth about 1789 (irishgenealogy.ie cide-8534824). His wife Sarah died at the same house, Briska, in 1871 aged 76 (cide-7226839). Note for searching: Kilrossanty and Briska are in the KILMACTHOMAS registration district, not Waterford, and irishgenealogy's location filter is by district.")
    note("I262558570926", "The bible gives her birth as 16 September 1836, a day later than the date in the tree; the tree's source for 15 September is not recorded. She married Joseph Thompson in the Waterford district on 25 July 1863 (civil index), which fits her death at Kealfoun in 1925 as Sarah Thompson, aged 88.")
    note("IGAMBLESUSAN1847", "The 1936 transcription has 'Grandmother Johnston' pencilled against her name, and the copy was described as coming 'from the Johnstons on Harstone'. She married Edward Johnston in the Waterford district on 7 January 1874 (civil index), so the bible came down through her family.")
    LOG.append("The Cullinagh Cottage bible (15 Dec 2026): Richard Gamble's 1889 statement added seven children (Ann 1838, George 1839, Robert 1841, Thomas 1844, Susan 1847, Maria 1850, Catherine Elizabeth 1860), two marriages (Sarah to Joseph Thompson 1863, Susan to Edward Johnston 1874), corrected Jane's birth to 19 May 1845 and Richard junior's to 19 July 1860, and carried the male line back five generations to Thomas Gamble, who leased Cullinagh in 1695 (tentative).")


def census_20dec2026(d):
    """1901 and 1911 census households matched to the tree, 20 Dec 2026, from CSV exports of the National
    Archives of Ireland census site made by John McCarthy (kept in tools/research/sources/census/; matching
    notes in tools/research/census_log.md). Adds residences, corrects Lizzie Kennington's birth year, and adds
    three children of James Kennington and Hannah Power. Runs once."""
    P, F = d["people"], d["families"]
    if "IKENRALPH1905" in P or "I262552727415" not in P:
        return
    NAI = "Census of Ireland, National Archives of Ireland (census.nationalarchives.ie)"
    def res(pid, year, place, how, probable=False):
        if pid not in P: return
        date, sort = ("31 Mar 1901", [1901, 3, 31]) if year == 1901 else ("2 Apr 1911", [1911, 4, 2])
        txt = ("PROBABLE. " if probable else "") + NAI + ", %d: %s" % (year, how)
        for x in P[pid]["events"]:
            if x["type"] == "RESI" and x.get("date") == date:
                x["place"] = place
                x["note"] = (x.get("note", "") + "; " if x.get("note") else "") + txt
                return
        P[pid]["events"].append({"type": "RESI", "label": "Residence", "date": date, "sort": sort,
                                 "place": place, "note": txt})
    BG = "Ballyglassoon, Fiddown, Kilkenny, Ireland"
    CL = "Corloughan, Fiddown, Kilkenny, Ireland"
    BW = "Ballygowan, Fiddown, Kilkenny, Ireland"
    # --- Moses Kennington's farm, Ballyglassoon ---
    res("I262553184620", 1901, BG, "Moses Kennington, 72, widower, farmer, head; with his son James, 27")
    res("I262552727415", 1901, BG, "James Kennington, 27, son, unmarried, farmer's son, in his widowed father Moses's household")
    h11 = "James Kennington, 37, farmer, head; Maggie, 33, wife (married 5 years, 2 children born, 1 living); Moses, 4, son"
    for pid in ("I262552727415", "I262552727468", "I262557654412"):
        res(pid, 1911, BG, h11)
    # --- Ralph and Margaret's household, Corloughan, 1901: Ralph (b. 1900) was staying with them ---
    res("IKENRALPH1900", 1901, CL, "'Ralphie Kennington', 1, grandson, in the household of his grandparents Ralph and Margaret Kennington")
    # --- John Kennington and Anne Hannah Power, Ballygowan ---
    h01 = "John Kennington, 28, farmer, head; Hannah, 32, wife; Margaret, 2; Hannah, 0 (townland spelt Ballygown)"
    for pid in ("I262557103933", "IPOWERANNEHANNAH", "IKENMARGARETG1898", "IKENHANNAH1901"):
        res(pid, 1901, BW, h01)
    h11b = ("Hannah Kennington, 42, head, farmer's wife (married 13 years, 9 children born, 7 living); Margaret 11, Ralph 10, "
            "Michael 9, Hannah 8, Roseanna 7, Robert 6, Richard 5. Her husband John was away on census night")
    for pid in ("IPOWERANNEHANNAH", "IKENMARGARETG1898", "IKENRALPH1900", "IKENMICHAEL1902", "IKENHANNAH1901",
                "IKENROSANNA1903", "IKENROBERT1906", "IKENRICHARD1908"):
        res(pid, 1911, BW, h11b)
    note("IKENJOHN1904", "Not in his family's 1911 census return at Ballygowan; his mother then had 7 of 9 children living, so he had probably died young.")
    # --- James Kennington and Hannah Power, Corloughan, 1911, with three children not in the tree ---
    h11c = "James Kennington, 40, farmer, head; Hannah, 26, wife (married 7 years, 4 children born, 4 living); Ralph 6, Maggie 4, John 2, Ellie 1"
    for pid in ("I262557103918", "I262567801132", "I262566991156"):
        res(pid, 1911, CL, h11c)
    fam = F.get("F23")
    if fam:
        for pid, given, yr in (("IKENRALPH1905", "Ralph", 1905), ("IKENMARGARET1907", "Margaret (Maggie)", 1907),
                               ("IKENELLEN1910", "Ellen (Ellie)", 1910)):
            P[pid] = {"id": pid, "given": given, "surname": "Kennington", "sex": "M" if given == "Ralph" else "F",
                      "famc": ["F23"], "fams": [], "media": [], "aka": [], "cites": [],
                      "events": [{"type": "BIRT", "label": "Birth", "date": "abt %d" % yr, "sort": [yr, 0, 0],
                                  "place": "Corloughan, Fiddown, Kilkenny, Ireland",
                                  "note": "Estimated from the 1911 census age"}]}
            res(pid, 1911, CL, h11c)
            fam["chil"].append(pid)
            note(pid, "Added 20 Dec 2026 from the 1911 census of Corloughan, Fiddown, where this child is listed with James and Hannah Kennington. Birth register entry not yet looked for.")
        fam["chil"].sort(key=lambda c: next((e.get("sort") or [9999] for e in P[c]["events"] if e["type"] == "BIRT"), [9999]))
    # --- Lizzie: born about 1874, not 1880 ---
    L = "I262557103919"
    if L in P:
        for x in P[L]["events"]:
            if x["type"] == "BIRT" and x.get("date") == "1880":
                x.update(date="abt 1874", sort=[1874, 0, 0],
                         note="Corrected 20 Dec 2026 from 1880: aged 27 in the 1901 census (Corloughan) and 37 in 1911 (Dowling), both pointing to about 1874")
        res(L, 1911, "Dowling, Fiddown, Kilkenny, Ireland",
            "Lizzie Daniel, 37, wife (married 6 years, 3 children born, 3 living), in Richard Daniel's household, with daughter Margaret, 4")
        note(L, "Birth year corrected from 1880 to about 1874 (20 Dec 2026): she was 27 at Corloughan in 1901 and 37 at Dowling in 1911.")
    res("IDANIELRICHARD1904", 1911, "Dowling, Fiddown, Kilkenny, Ireland",
        "Richard Daniel, 38, farmer, Church of Ireland, head; Lizzie, 37, wife; Margaret, 4, daughter; Ellen Kennington, 31, sister-in-law")
    res("I262557103920", 1911, "Dowling, Fiddown, Kilkenny, Ireland",
        "Ellen Kennington, 31, sister-in-law, unmarried, in the household of Richard and Lizzie Daniel")
    # --- Kickhams, Castlejohn ---
    CJ = "Castlejohn, Newtown, Tipperary, Ireland"
    res("I262552579585", 1911, CJ, "Mary Kickham, 72, head, born Co. Kilkenny (widowed since 1907)")
    for pid in ("I262552668545", "I262552668546"):
        res(pid, 1901, CJ, "John Kickham, 63, slate maker; Mary, 58, wife, born Co. Kilkenny; Michael, 26, slate maker; Mary, 19, housekeeper")
    note("I262552579584", "Next door at Castlejohn in 1901 and 1911 was another Kickham widow, Catherine (56 in 1901, 69 in 1911), also born in Co. Kilkenny, with her son John (19, then 30). Kickham servants Thomas (36) and Martin (34) worked at Castlejohn in 1911. Probably his brother's family; not yet placed.")
    # --- Kate Dillon, Kilfinnane, 1911 (probable) ---
    res("I262552335905", 1911, "Main Street, Kilfinnane, Limerick, Ireland",
        "Kate McCarthy, 73, widow, shopkeeper, born Co. Limerick, head (house 29). The export lists only McCarthys, so others in the house are not shown; the form image would settle it",
        probable=True)
    # --- Gambles, Cullenagh ---
    CU = "Cullenagh, Kilmeaden, Waterford, Ireland"
    res("I262557103200", 1901, CU, "Richard Gamble, 88, widower, farmer and householder, Irish and English speaker, head; with his son Richard, 40")
    res("I262558740405", 1901, CU, "Richard Gamble, 40, son, unmarried, farmer, in his father's household")
    res("I262558740405", 1911, CU, "Richard Gamble, farmer, head (age misread in the index); Margaret Louisa, 34, wife, married 1 year, 1 child born")
    note("I262558740405", "Married about 1910: the 1911 census at Cullenagh lists his wife Margaret Louisa, 34, married 1 year. Her surname and the marriage entry have not been looked for.")
    G = "IGAMBLEGEORGE1839"
    res(G, 1901, CU, "George Gamble, 62, farmer, head; Anne, 48, wife, born Co. Tipperary; Richard 24, Jane 19, Thomas 16, George 15, Sarah 11, Anne 8, Charles 6, Joseph Arthur 2")
    res(G, 1911, CU, "George Gamble, 71, farmer, head; Anne, 58, wife, born Co. Tipperary (married 37 years, 14 children born, 9 living); Richard 34, George 24, Sarah 21, Annie 17, Charles 16, Joseph 12")
    note(G, "In the 1901 and 1911 censuses at Cullenagh, next to his father, with his wife Anne (born Co. Tipperary about 1853; married about 1874; 14 children, 9 living in 1911). Children named in the returns: Richard (about 1877), Jane (1882), Thomas (1885), George (1886), Sarah (1890), Anne (1893), Charles (1895) and Joseph Arthur (1899). Not yet added to the tree.")
    # --- unplaced Kenningtons and Lyndons ---
    note("I262553184620", "Two more Kennington households lived at Ballyglassoon: in 1901 Ralph, 57, with his sister Catherine, 52, and Richard, 50, with his son Ralph, 29; in 1911 the elder Ralph (given as 72) and the younger Ralph (40). Neither the older Ralph (born about 1844) nor Richard (about 1851) is in the tree; probably cousins.")
    note("ILYNDONJOHN1857", "Next door at Gortrush in 1901 was William Lyndon, 80, with his children Edmond (45), Ellen (42) and Stasia (40); in 1911 Edmond, Ellen and Stasia were still there. Not yet placed; perhaps the family of a brother of John Lyndon senior.")
    LOG.append("1901 and 1911 censuses (20 Dec 2026): residences added for the Kenningtons of Ballyglassoon, Corloughan, Ballygowan and Dowling, the Kickhams of Castlejohn, the Gambles of Cullenagh and (probable) Kate Dillon at Kilfinnane; Lizzie Kennington's birth corrected to about 1874; three children of James Kennington and Hannah Power added (Ralph, Maggie, Ellie).")


def census_carr_20dec2026(d):
    """Queen's County Carrs in the 1901/1911 census (results page read by John McCarthy, 20 Dec 2026; the CSV export
    failed). George Carr (b. 1868, Abbeyleix district) is probably the George A. Carr of Haywood Demesne, Ballinakill,
    the parish of Lisbigney. Runs once."""
    P = d["people"]; G = "ICARRGEORGE1868"
    if G not in P or any(e["type"] == "RESI" and e.get("date") == "31 Mar 1901" for e in P[G]["events"]): return
    P[G]["events"].append({"type": "RESI", "label": "Residence", "date": "31 Mar 1901", "sort": [1901, 3, 31],
        "place": "Haywood Demesne, Ballinakill, Laois, Ireland",
        "note": "PROBABLE. Census of Ireland 1901 (National Archives of Ireland): George A. Carr, 33, born Queen's Co.; Henrietta R. Carr, 33, born Dublin; Francis L., 8, born Westmeath; Mary Alice R., 7, born Queen's Co. Relationships and occupation not seen (results list only)."})
    note(G, "Probably the George A. Carr, 33, at Haywood Demesne, Ballinakill (the parish of Lisbigney, where his brother William Warren Carr was born) in the 1901 census, with Henrietta R. (33, born Dublin) and children Francis L. (8, born Westmeath) and Mary Alice R. (7). In 1911 Henrietta R. (41), Frank (18) and Mary (16) were still at Haywood Demesne, without George. The age and place fit; the form image would confirm it and give his occupation.")
    LOG.append("George Carr (b. 1868): probable 1901 census household at Haywood Demesne, Ballinakill, Queen's County (20 Dec 2026).")


def census_daniel_ship_20dec2026(d):
    """20 Dec 2026, third census batch (John McCarthy's exports and form images):
    the 1901 Daniel households of Boolyglass and Fiddown, Kilkenny, and the 1901 shipping return for Youghal
    Harbour naming Michael Ahern. Adds Richard Daniel of Dowling (d. 1908) and his family, and the children of
    Thomas Daniel and Eliza Norwood of Blackbog. Runs once."""
    P, F = d["people"], d["families"]
    if "IDANIELRICHARDSR" in P or "IDANIELRICHARD1904" not in P:
        return
    NAI = "Census of Ireland, National Archives of Ireland (census.nationalarchives.ie)"
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    def person(pid, given, surname, sex, events):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                  "events": events, "media": [], "aka": [], "cites": []}
    def res(pid, year, place, how):
        date, sort = ("31 Mar 1901", [1901, 3, 31]) if year == 1901 else ("2 Apr 1911", [1911, 4, 2])
        if not any(x["type"] == "RESI" and x.get("date") == date for x in P[pid]["events"]):
            P[pid]["events"].append(e("RESI", "Residence", date, sort, place, NAI + ", %d: %s" % (year, how)))
    def kid(fid, pid):
        if pid not in F[fid]["chil"]: F[fid]["chil"].append(pid)
        if fid not in P[pid]["famc"]: P[pid]["famc"].append(fid)

    # ---- Richard Daniel of Dowling and his family ----
    DW = "Dowling, Fiddown, Kilkenny, Ireland"
    h01 = ("Richard Daniel, 60, farmer, Church of Ireland, head; Margaret, 50, wife, born Co. Tipperary; Richard, 23, son; "
           "Charlotte, 20, daughter; Margaret, 19, daughter")
    person("IDANIELRICHARDSR", "Richard", "Daniel", "M", [
        e("BIRT", "Birth", "abt 1840", [1840, 0, 0], "Co. Kilkenny, Ireland", "Aged 60 in 1901 and 68 at his death in 1908"),
        e("DEAT", "Death", "24 Feb 1908", [1908, 2, 24], DW,
          "Civil death register, Carrick-on-Suir district, 1908, no. 345 (register image read by John McCarthy): widower, 68, farmer; "
          "hemiplegia about 20 years, senile decay; informant Lizzie Daniel, daughter-in-law, present at death; registered 24 Nov 1908")])
    person("IDANIELMARGARET_DW", "Margaret", "Daniel", "F", [
        e("BIRT", "Birth", "abt 1851", [1851, 0, 0], "Co. Tipperary, Ireland", "Aged 50, born Co. Tipperary, in the 1901 census"),
        e("NOTE", "Identification", "", [1901, 3, 31], None, "Maiden name not known. She died between 1901 and 1908: Richard was a widower at his death in February 1908.")])
    res("IDANIELRICHARDSR", 1901, DW, h01)
    res("IDANIELMARGARET_DW", 1901, DW, h01)
    F["FDANIEL_DOWLING"] = {"id": "FDANIEL_DOWLING", "husb": "IDANIELRICHARDSR", "wife": "IDANIELMARGARET_DW", "chil": [], "events": []}
    P["IDANIELRICHARDSR"]["fams"].append("FDANIEL_DOWLING"); P["IDANIELMARGARET_DW"]["fams"].append("FDANIEL_DOWLING")
    # Rebecca and her marriage, 1893
    person("IDANIELREBECCA1877", "Rebecca Elizabeth", "Daniel", "F", [
        e("BIRT", "Birth", "abt 1877", [1877, 0, 0], DW, "Aged 16 at her marriage in April 1893")])
    person("IPOWERJOHNWILLIAM", "John William", "Power", "M", [])
    F["FPOWERDANIEL1893"] = {"id": "FPOWERDANIEL1893", "husb": "IPOWERJOHNWILLIAM", "wife": "IDANIELREBECCA1877", "chil": [],
        "events": [e("MARR", "Marriage", "29 Apr 1893", [1893, 4, 29], "Piltown Church of Ireland, Kilkenny, Ireland",
                     "Civil marriage register, Carrick-on-Suir district, 1893 (register image read by John McCarthy): John William Power, "
                     "son of John Gamble Power, and Rebecca Elizabeth Daniel, 16, of Dowling, daughter of Richard Daniel, farmer")]}
    P["IPOWERJOHNWILLIAM"]["fams"].append("FPOWERDANIEL1893"); P["IDANIELREBECCA1877"]["fams"].append("FPOWERDANIEL1893")
    R = "IDANIELRICHARD1904"
    if not any(x["type"] == "BIRT" for x in P[R]["events"]):
        P[R]["events"].append(e("BIRT", "Birth", "abt 1873-1878", [1875, 0, 0], DW,
            "Aged 23 in 1901 but 38 in 1911. A Richard Daniel's birth was registered in Carrick-on-Suir district in 1873 (irishgenealogy.ie cibi-10721001; image not read)"))
    res(R, 1901, DW, h01)
    for pid, given, yr in (("IDANIELREBECCA1877", None, None), (R, None, None),
                           ("IDANIELCHARLOTTE1881", "Charlotte", 1881), ("IDANIELMARGARET1882", "Margaret", 1882)):
        if given:
            person(pid, given, "Daniel", "F", [e("BIRT", "Birth", "abt %d" % yr, [yr, 0, 0], DW, "Estimated from the 1901 census age")])
            res(pid, 1901, DW, h01)
        kid("FDANIEL_DOWLING", pid)
    note("IDANIELRICHARDSR", "Added 20 Dec 2026. Richard Daniel, farmer, of Dowling, Fiddown. Three records tie the family together: the 1893 marriage of his daughter Rebecca Elizabeth (16) to John William Power names him as her father; the 1901 census lists him with his wife Margaret (born Tipperary) and children Richard, Charlotte and Margaret; and at his death in 1908 the informant was 'Lizzie Daniel, daughter-in-law', who is Lizzie Kennington, wife of his son Richard. Probably a son of Patrick Daniel of Dowling (d. 1894, aged 84), whose death was registered by his granddaughter Margaret Daniel, but that is not proven, so Patrick is not added.")
    note(R, "Son of Richard Daniel and Margaret of Dowling: he is 'son' in their 1901 census household, and his wife Lizzie registered his father's death in 1908 as daughter-in-law.")
    note("IDANIELREBECCA1877", "Added 20 Dec 2026 from her civil marriage entry (1893): Rebecca Elizabeth Daniel, aged 16, of Dowling, father Richard Daniel, farmer; husband John William Power, son of John Gamble Power. The Gambles and Powers are also in John McCarthy's own ancestry, which matters for reading DNA matches through this family.")
    note("IPOWERJOHNWILLIAM", "Son of John Gamble Power (civil marriage entry, 1893). Not yet linked to the Powers already in the tree.")
    note("IDANIELMARGARET1882", "Possibly the 'granddaughter Margaret Daniel' who registered Patrick Daniel's death at Dowling in January 1895, though she would then have been only about 12.")

    # ---- Thomas Daniel and Eliza Norwood of Blackbog ----
    T, E = "I262555174523", "INORWOODELIZA"
    BB = "Blackbog, Boolyglass, Kilkenny, Ireland"
    t01 = "Thomas Daniel, 61, farmer, Church of Ireland, head; Eliza, 57, wife; John, 34, son; Robert, 27, son; Alice, 25, daughter (townland indexed as 'Blackboy')"
    t11 = "Elizabeth Daniel, 70, widow, head; with her children Robert, Alice and John"
    if T in P and "FDANTHOM1866" in F:
        res(T, 1901, BB, t01)
        if E in P:
            res(E, 1901, BB, t01); res(E, 1911, BB, t11)
        person("IDANIELJOHN1867", "John", "Daniel", "M", [e("BIRT", "Birth", "abt 1867", [1867, 0, 0], BB, "Aged 34 in the 1901 census")])
        person("IDANIELALICE1876", "Alice", "Daniel", "F", [e("BIRT", "Birth", "abt 1876", [1876, 0, 0], BB, "Aged 25 in the 1901 census")])
        RB = "IDANIELROBERT1919"
        if RB in P and not any(x["type"] == "BIRT" for x in P[RB]["events"]):
            P[RB]["events"].append(e("BIRT", "Birth", "abt 1874", [1874, 0, 0], BB, "Aged 27 in the 1901 census"))
        for pid in ("IDANIELJOHN1867", RB, "IDANIELALICE1876"):
            if pid in P:
                res(pid, 1901, BB, t01); res(pid, 1911, BB, t11); kid("FDANTHOM1866", pid)
        note(RB, "PROBABLE parents added 20 Dec 2026: Thomas Daniel and Eliza Norwood of Blackbog. Robert, 27, is their son in the 1901 census at Blackbog; in 1911 he is still there with his widowed mother; and he gave Blackbog as his residence when he married Ellie Kennington in 1919. The marriage register should name his father and would make it certain.")

    # ---- Raheenarran, 1901: correction to the reading of George and William ----
    J = "I262552729491"
    if J in P:
        note(J, "1901 census, Raheenarran (Boolyglass DED, found 20 Dec 2026): next to his daughter Sarah Carr were George Daniel, 45, farmer, with Annie (31, born Tipperary) and six children, and William Prior Daniel, 43, farmer, with Dora (29, born Carlow), children Henry R. (2) and Elizabeth P. (1), and his BROTHER Michael Daniel, 63, retired farmer, married. A brother born about 1838 makes it unlikely that William (born about 1858) was a son of James (born 1824), so the earlier suggestion that George and William were James's missing sons is weakened. Their parentage is open. By 1911 William had married again, to Hannah (probably Quigley, from Waterford).")

    # ---- Michael Ahern and the 1901 shipping return, Youghal Harbour ----
    M = "I262553312930"
    if M in P:
        P[M]["events"].append(e("OCCU", "Master or owner of a vessel (possible)", "31 Mar 1901", [1901, 3, 31], "Youghal Harbour, Cork, Ireland",
            "POSSIBLE. Census of Ireland 1901, Form B3 (shipping return), Harbour of Youghal, parish of St Mary's, Youghal Urban DED: "
            "row 10, ketch 'Skylark' (read 'Shylark' in places), official no. 92012, 28 tons, home trade, Ireland, port of Youghal; "
            "'Name of Captain or Master of Vessel, or Owner of Boat': Michael Ahern; no crew on board, 2 men of the crew on shore. "
            "Row 11 below it, ketch 'Gipsy', official no. 618 (faint), 70 tons, home trade, Youghal, has no master's name entered."))
        note(M, "1901 shipping return for Youghal Harbour (Form B3, census night 31 March 1901; form image supplied by John McCarthy, 20 Dec 2026). The enumerator listed eleven vessels in the harbour. Michael Ahern's name is written in the column for 'Captain or Master of Vessel, or Owner of Boat' against row 10: the ketch SKYLARK, official number 92012, 28 tons, in the home trade, belonging to the port of Youghal, with nobody on board and two of her crew ashore. The next line, row 11, is the ketch GIPSY, official number 618 (faint), 70 tons, also home trade and of Youghal; her master's column is blank, so the census does not say who had her, although the online index attaches Michael's name to this return as a whole. A note across the foot of the form says that three yachts, eleven pleasure boats and fifty salmon fishing boats were also in the harbour, and that their crews were enumerated at their own homes. Whether this is the same Michael Ahern as the shopkeeper of Market Quay (then 64) is not proven: Youghal had more than one Michael Ahern, and a shopkeeper on the quay owning a coasting ketch would not be unusual. Next steps: the Mercantile Navy List or the Youghal ship registers for ON 92012 and ON 618 would name the registered owners. The index also lists a Patrick Ahern, 26, unmarried mate, born Co. Cork, on this return; the Form A crew pages (nai000600292-98) would show which vessel he was on.")

    LOG.append("1901 census, third batch (20 Dec 2026): Richard Daniel of Dowling (d. 1908), his wife Margaret and their children Rebecca Elizabeth (m. John William Power, 1893), Richard, Charlotte and Margaret added; John, Robert (probable; husband of Ellie Kennington) and Alice added as children of Thomas Daniel and Eliza Norwood of Blackbog; Michael Ahern named on the 1901 Youghal Harbour shipping return (ketch Skylark; possible).")


def census_api_20dec2026(d):
    """20 Dec 2026, fourth census batch. The National Archives census search was queried directly through its
    own data endpoint (api-census.nationalarchives.ie) in John McCarthy's Chrome, which let whole households be
    pulled by image group. Fills the 1901 and 1911 gaps for the McCarthys of Kilfinnane (indexed 'MacCarthy'),
    the Fitzgeralds and Byrnes of Mortlestown, Michael Ahern of Market Quay, and Hannah Power of Tobernabrone.
    Runs once."""
    P, F = d["people"], d["families"]
    if "I262552053966" not in P or any(e.get("note", "").startswith("Census 1901 (MacCarthy") for e in P["I262552053966"]["events"]):
        return
    def res(pid, year, place, how, probable=False):
        if pid not in P: return
        date, sort = ("31 Mar 1901", [1901, 3, 31]) if year == 1901 else ("2 Apr 1911", [1911, 4, 2])
        txt = ("PROBABLE. " if probable else "") + how
        for x in P[pid]["events"]:
            if x["type"] == "RESI" and x.get("date") == date:
                x["place"] = place
                if txt not in (x.get("note") or ""):
                    x["note"] = (x.get("note", "") + "; " if x.get("note") else "") + txt
                return
        P[pid]["events"].append({"type": "RESI", "label": "Residence", "date": date, "sort": sort, "place": place, "note": txt})

    # ---- Thomas Patrick McCarthy's household, Kilfinnane town, 1901 (house 109, indexed "MacCarthy") ----
    KT = "Kilfinnane Town, Kilfinnane, Limerick, Ireland"
    h = ("Census 1901 (MacCarthy, Kilfinnane town house 109): Thomas P. MacCarthy, 33, merchant, head; Nora, 28, wife, merchant; "
         "Kate, 55, his widowed mother, merchant; John 4, 'Kitty E' 3, Maurice G. 1, Mary J. 0; a nurse, a general servant and two "
         "young women clerks. The family kept a shop and employed clerks")
    for pid in ("I262552053966", "I262552335782", "I262552335905", "I262552326992",
                "I262552335783", "I262552326995", "I262552335898"):
        res(pid, 1901, KT, h)
    note("I262552053966", "His 1901 household was indexed under 'MacCarthy', not 'McCarthy', which is why earlier searches missed it: Thomas P. MacCarthy, 33, merchant, of Kilfinnane town (house 109), with his wife Nora, his widowed mother Kate, four young children and four staff. Two other McCarthy merchant families lived in the same street (Patrick J. at house 184 and Patrick H. with his mother Ellen at house 186); they are not yet linked to this family.")
    note("I262552335783", "Entered in the 1901 census as 'Kitty E', aged 3, and recorded as a son in error; the enumerator wrote 'Son' down the whole column.")
    note("I262552335905", "Living with her son Thomas Patrick at Kilfinnane in 1901, aged 55 and described as a merchant like him. By 1911 she was 73 and head of her own household at 29 Main Street, Kilfinnane, a widowed shopkeeper, with three young clerks and a servant (no family of her own in the house). The age of 55 in 1901 does not fit a baptism of 1836, which would make her 65; the 1911 age of 73 is closer.")
    res("I262552335905", 1911, "Main Street, Kilfinnane, Limerick, Ireland",
        "Census 1911: Kate McCarthy, 73, widow, shopkeeper, head of 29 Main Street, with clerks James Teahy, James Cordon and David O'Brien and a servant, Hannah Clifford. CONFIRMED as her household by the full return")

    # ---- Mortlestown, 1901 ----
    MT = "Mortlestown, Ardpatrick, Limerick, Ireland"
    wf = ("Census 1901 (Mortlestown house 3): William Fitzgerald, 50, farmer, head; Maryanne, 45, wife; Mary Teresa 21, Eileen 20 and "
          "Maggie May 15, daughters; Willie, 15, nephew, born Co. Clare; two farm servants")
    for pid, nmx in (("I262553312197", None),):
        pass
    for pid in [i for i, p in P.items() if p.get("surname") == "Fitzgerald" and p.get("given") == "William"
                and any(e.get("place") == MT for e in p["events"])]:
        res(pid, 1901, MT, wf)
    for pid in ("I262553312199", "I262553312200"):
        pass
    kb = "I262552326857"
    res(kb, 1901, MT, "Census 1901 (Mortlestown house 17): Catherine Fitzgerald, 50, widow, annuitant, born Co. Cork, head; "
                      "Catherine McCarthy, 3, granddaughter; Bridget Byrne, 42, her sister, annuitant, born Co. Cork")
    note(kb, "The 1901 census return for Mortlestown house 17 gives her as 'Catherine Fitzgerald', 50, a widowed annuitant born in Co. Cork, with her sister Bridget Byrne (42, also born Co. Cork) and a granddaughter Catherine McCarthy, aged 3. That granddaughter is Kathleen, daughter of Thomas Patrick McCarthy and Norah, who was staying with her grandmother while her own family were at Kilfinnane; she appears in both returns.")
    for pid in [i for i, p in P.items() if p.get("surname") == "Byrne" and p.get("given") == "Bridget"]:
        res(pid, 1901, MT, "Census 1901 (Mortlestown house 17): Bridget Byrne, 42, sister, annuitant, born Co. Cork, in her sister Catherine Fitzgerald's household")

    # ---- Michael Ahern, Market Quay ----
    MQ = "Market Quay, Youghal, Cork, Ireland"
    a01 = ("Census 1901 (Market Quay house 4): Michael Ahern, 63, draper, head; Eleanor, 56, wife; Mary, 18, and Bridget, 18, daughters, "
           "both drapers. 'Eleanor' is Catherine (Kate) O'Neill under another name, or a second wife; the twins Mary and Bridget were born 24 Apr 1882")
    for pid in ("I262553312930", "I262552054143", "IAHERNMARY1883"):
        res(pid, 1901, MQ, a01)
    res("I262553312930", 1911, MQ, "Census 1911 (Market Quay house 4): Michael Ahern, 74, widower, shopkeeper, head")
    note("I262553312930", "The 1901 census puts him at Market Quay, Youghal, aged 63, a draper, with a wife entered as 'Eleanor', 56, and the twin daughters Mary and Bridget, both 18 and both drapers. In 1911 he was 74, a widowed shopkeeper, still at Market Quay. The wife's name needs checking: the tree has him married to Catherine (Kate) O'Neill, and separately to Helena (Eleanor) Loughlin, and the 1901 return may belong to either.")

    # ---- Hannah Power of Tobernabrone ----
    HP = "I262567801132"
    if HP in P:
        res(HP, 1901, "Tobernabrone, Fiddown, Kilkenny, Ireland",
            "Census 1901 (Tobernabrone house 3): William Power, 76, widower, farmer, head; his son John, 42, and John's wife Margaret, 43; "
            "Hannah, 16, and Annie, 12, daughters; grandchildren Michael 10, Maria 8, Elizzia 6 and Kathleen 1; and William's brother Richard, 60. "
            "All Church of Ireland")
        note(HP, "Her 1901 household, found 20 Dec 2026: Hannah Power, 16, Church of Ireland, farmer's daughter, at Tobernabrone, Fiddown, with William Power (76, a widower), his son John (42), John's wife Margaret, her sister Annie (12), four grandchildren and William's brother Richard (60). The tree already gives her birth as 13 July 1884 at Tobernabrone, so the household is certainly hers. One thing the return does not settle: she is entered as 'daughter' in a three-generation house, so her father could be William or John. Her 1904 marriage register names him.")

    # ---- Fitzgerald uncles and aunts found through the search ----
    RB = "I262553312191"
    if RB in P:
        res(RB, 1901, "Kilkee, Clare, Ireland", "Census 1901 (Albert Road and Dough, Kilkee, house 103): Robert Fitzgerald, 64, Roman Catholic parish priest, head, unmarried")
        res(RB, 1911, "Chapel Street, Kilkee, Clare, Ireland", "Census 1911 (Chapel Street, Kilkee, house 1): 'Robert Canon Fitzgerald', 74, parish priest, single, born Co. Limerick, with a housekeeper and a parlour maid")
        note(RB, "He was a Roman Catholic priest: parish priest of Kilkee, Co. Clare, in both the 1901 and 1911 censuses, and a canon by 1911. That explains why he was unmarried, why he died at Kilkee in 1912, and why his sister Eliza Anne also died there in 1915; she was probably keeping house for him or living nearby. Earlier census searches missed him because he is indexed at Kilkee, not in Limerick.")
    for i, p in P.items():
        if p.get("surname") == "Fitzgerald" and p.get("given", "").startswith("Ailey"):
            note(i, "Possibly the 'Helena Fitzgerald, 62, Sister of Mercy', born Co. Limerick, at Tyone, Nenagh East Urban, Co. Tipperary, in the 1901 census: the tree has her living and dying in Co. Tipperary, and the age fits a birth about 1839 rather than 1855, so this is a guess only. A Grace Mary Evangelist Fitzgerald, 50, a Sister of Mercy and hospital nurse born Co. Limerick, was at Clogheen, Co. Tipperary, in 1911; the tree also has a Grace Agnes Fitzgerald (1839-1900), so the religious sisters in this family need untangling.")
    LOG.append("Census search queried directly (20 Dec 2026): Thomas Patrick McCarthy's 1901 household found under 'MacCarthy' at Kilfinnane; Kate Dillon confirmed at 29 Main Street in 1911; Kate Byrane and her sister Bridget Byrne at Mortlestown in 1901, with granddaughter Kathleen; Michael Ahern at Market Quay in 1901 and 1911; Hannah Power probably at Tobernabrone in 1901; Robert Fitzgerald identified as parish priest of Kilkee.")


def census_sweep_20dec2026(d):
    """20 Dec 2026, fifth census batch: a systematic sweep of everyone in the tree who should have been alive
    and in Ireland in 1901 or 1911 but had no census residence, run through the National Archives census search
    endpoint. Runs once."""
    P, F = d["people"], d["families"]
    if "I262558570926" not in P or any(e.get("note", "").startswith("Census 1901 (Kealfoun") for e in P["I262558570926"]["events"]):
        return
    def res(pid, year, place, how, probable=False):
        if pid not in P: return
        date, sort = ("31 Mar 1901", [1901, 3, 31]) if year == 1901 else ("2 Apr 1911", [1911, 4, 2])
        txt = ("PROBABLE. " if probable else "") + how
        for x in P[pid]["events"]:
            if x["type"] == "RESI" and x.get("date") == date:
                x["place"] = place
                if txt not in (x.get("note") or ""): x["note"] = (x.get("note", "") + "; " if x.get("note") else "") + txt
                return
        P[pid]["events"].append({"type": "RESI", "label": "Residence", "date": date, "sort": sort, "place": place, "note": txt})

    # Sarah (Sally) Gamble, Mrs Joseph Thompson, of Kealfoun
    T = "I262558570926"
    res(T, 1901, "Kealfoun, Fews, Waterford, Ireland", "Census 1901 (Kealfoun, Fews, house 3): Sarah Thompson, 64, widow, farmer, head")
    res(T, 1911, "Kealfoun, Fews, Waterford, Ireland", "Census 1911 (Kealfoun, Fews, house 13): Sarah Thompson, 74, widow, farmer, head")
    note(T, "A widow farming at Kealfoun, Fews, Co. Waterford, in both the 1901 and 1911 censuses, which fits her death there in 1925 aged 88. Her husband Joseph Thompson, whom she married in 1863, was dead by 1901.")

    # Abraham Daniel (1857-1945), Palmerston Road, Dublin
    A = "I262553955280"
    res(A, 1901, "Palmerston Road, Rathmines, Dublin, Ireland",
        "Census 1901 (Palmerston Road, house 350): Abraham Daniel, 43, born Co. Kilkenny, Staff Officer in the Deeds Registry Office, head; "
        "Melinda, 42, wife, born Manchester; Herbert 10, Annie 9, Eileen 6; her sister Olivia Robinson, 29; a servant")
    res(A, 1911, "Palmerston Road, Rathmines, Dublin, Ireland",
        "Census 1911 (Palmerston Road, house 28): Abraham Daniel, 53, civil servant, head; Melinda L., 52, wife, married 22 years, 3 children all living; "
        "Herbert McW., 20, medical student; Annie 19; Eileen I. 17; Olivia Robinson, 41, sister-in-law, milliner; a servant")
    note(A, "He left Kilkenny for the civil service in Dublin: a Staff Officer in the Deeds Registry Office in 1901 and a civil servant in 1911, living on Palmerston Road, Rathmines. His wife Melinda L. was born in Manchester; they married about 1889 and had three children, Herbert McWilliam (b. about 1891, a medical student in 1911), Annie and Eileen. Her sister Olivia Robinson lived with them in both years. Note the middle name 'McW.' (McWilliam): his sister Sarah's son Herbert Carr, born at Raheenarran in 1900, also carried 'McWilliam', so the name was in the family and probably comes from the Daniels' own kin, not the Carrs'.")

    # James Daniel (b. 1869), bank cashier at Newtown, with his mother Anne Boyle
    J = "I262553955285"
    res(J, 1901, "Newtown, Kilculliheen, Kilkenny, Ireland",
        "Census 1901 (Newtown, Kilculliheen, house 1): James Daniel, 31, cashier in the Bank of Ireland, head; Amy, 27, wife, born Waterford City; "
        "Annie Eliza, 1, daughter; and his mother Anne, 70, widow, born Co. Kilkenny")
    res("I262552729492", 1901, "Newtown, Kilculliheen, Kilkenny, Ireland",
        "Census 1901: living with her son James Daniel, a bank cashier, at Newtown, Kilculliheen, aged 70")
    for i, p in P.items():
        if p.get("surname") == "Boyle" and p.get("given") == "Anne":
            res(i, 1901, "Newtown, Kilculliheen, Kilkenny, Ireland",
                "Census 1901 (Newtown, Kilculliheen, house 1): Anne Daniel, 70, widow, in the household of her son James Daniel, cashier in the Bank of Ireland, with his wife Amy and their daughter Annie Eliza")
            note(i, "In 1901, eight years after her husband James died at Raheenarran, she was living at Newtown, Kilculliheen (beside Waterford city) with her youngest son James, a cashier in the Bank of Ireland, his wife Amy and their baby daughter.")
    note(J, "A cashier in the Bank of Ireland at Newtown, Kilculliheen, in 1901, aged 31, with his wife Amy (born Waterford City; they married about 1899) and their daughter Annie Eliza. His widowed mother Anne Boyle lived with them. Not found in 1911; the Bank moved its staff about, so he may be anywhere.")

    # Rebecca Elizabeth Daniel and John William Power at Coolfin, Kilmeaden
    RB = "IDANIELREBECCA1877"
    for pid in (RB, "IPOWERJOHNWILLIAM"):
        res(pid, 1901, "Coolfin, Kilmeaden, Waterford, Ireland",
            "Census 1901 (Coollin, Kilmeadan, house 9): John Wm Power, 33, farmer, head; Rebecca E., 24, wife, born Co. Kilkenny; "
            "John Wm, 6, son; Alice M., 19, his sister. Church of Ireland")
        res(pid, 1911, "Coolfin, Kilmeaden, Waterford, Ireland",
            "Census 1911 (Coolfin, Kilmeaden, house 14): John William Power, 43, farmer, head; Rebecca E., 34, wife, married 18 years, "
            "4 children born and 2 living; Frederick G., 8, son; Alice M. M., 29, his sister")
    note(RB, "After her marriage in 1893 she lived at Coolfin (spelt Coollin in 1901), Kilmeaden, Co. Waterford, a few miles from the Gambles of Cullenagh in the same parish. The 1911 return records 18 years of marriage, which matches 1893 exactly, and four children born with two living. Her son John William was 6 in 1901, so he was born about 1894, when she was about 17.")
    note("IPOWERJOHNWILLIAM", "A farmer at Coolfin, Kilmeaden, Co. Waterford, in 1901 and 1911, with his unmarried sister Alice M. living with him. Kilmeaden is the Gambles' parish, which is worth keeping in mind when reading DNA matches through the Powers.")

    # Robert James Cumming and Sarah Kennington at Knocklofty
    C, SK = "ICUMMINGROBJ1863", "I262553185319"
    k01 = ("Census 1901 (Knocklofty Demesne, Tullaghmelan, house 8): Jane Cumming, 64, widow, farmer, born Co. Wicklow, head; her sons "
           "Robert James 38 (married), Edward 27, Thomas Christopher 23, Ernest 19; Sarah Anne, 25, daughter-in-law, born Co. Kilkenny; "
           "grandchildren Robert 2 (born Co. Waterford) and Jane Elizabeth 1; two farm servants")
    k11 = ("Census 1911 (Knocklofty Demesne, Tullaghmelan, house 5): Jane Cumming, 74, widow, farmer, head; sons Robert James 48, Edward 37, "
           "Ernest 29; Sarah, 34, daughter-in-law, married 13 years, 6 children born and 4 living; grandchildren Robert 13, Jane Elizabeth 11, "
           "Rosanna Sarah 9 and Ann Caroline 5; a niece, an uncle and a servant")
    res(C, 1901, "Knocklofty Demesne, Tullaghmelan, Tipperary, Ireland", k01)
    res(C, 1911, "Knocklofty Demesne, Tullaghmelan, Tipperary, Ireland", k11)
    res(SK, 1901, "Knocklofty Demesne, Tullaghmelan, Tipperary, Ireland", k01)
    res(SK, 1911, "Knocklofty Demesne, Tullaghmelan, Tipperary, Ireland", k11)
    note(SK, "After marrying Robert James Cumming in 1897 she lived in his widowed mother Jane's house at Knocklofty Demesne, Tullaghmelan, Co. Tipperary, in both 1901 and 1911; Robert was still 'farmer's son' at 48. Four children appear in the returns and are not yet in the tree: Robert (b. about 1898, born Co. Waterford, so probably at Annstown, Tramore, where the couple were in 1897), Jane Elizabeth (about 1900), Rosanna Sarah (about 1902) and Ann Caroline (about 1906). In 1911 she had had 6 children, 4 living. 'Rosanna' is her own mother's name on the Kennington side.")
    note(C, "Son of Jane Cumming (born Co. Wicklow), a widow farming Knocklofty Demesne, Tullaghmelan, Co. Tipperary. He was living in her house with his wife and children in both 1901 and 1911 and was still entered as 'farmer's son' at 48. His brothers Edward, Thomas Christopher and Ernest were there too.")

    # William Coman and Mary Teresa McCarthy
    W = "ICOMANWILLIAM1862"
    res(W, 1901, "Clareen, Ardmayle, Tipperary, Ireland",
        "Census 1901 (Clareen, Ardmayle, house 6): Daniel Coman, 65, widower, farmer, head; William, 40, son; Margaret, 32, daughter; John, 25, son; a servant")
    res(W, 1911, "Clareen, Ardmayle, Tipperary, Ireland",
        "Census 1911 (Clareen, Ardmoyle, house 4): William Coman, 50, farmer, head; Johanna, 45, wife, married 6 years, 3 children all living; "
        "Margaret 5, Daniel 4, Johanna 2; three Maher visitors and a servant")
    note(W, "He farmed at Clareen, Ardmayle, Co. Tipperary. In 1901 he was 40 and unmarried in his widowed father Daniel's house. By 1911 he was head of it, married about 1905 to Johanna, with three young children. That matters for the tree: he had married Mary Teresa McCarthy in 1887, and she died in 1892, so Johanna is a second wife and the 1911 children are not Mary Teresa's.")

    # Mary Lyndon, Mrs Proctor, of Ballytobin
    MP = "ILYNDONMARY1845"
    res(MP, 1911, "Ballytobin, Mallardstown, Kilkenny, Ireland",
        "Census 1911 (Ballytobin, Mallardstown, house 2): William Proctor, 72, farmer, head; Maria, 65, wife, married 31 years, 11 children born "
        "and 8 living; Simon 28, John 26, William 23, Hannie 22 and Maggie 20 at home. Church of Ireland")
    note(MP, "Entered as Maria Proctor in the 1911 census at Ballytobin, Mallardstown, with her husband William (72, a farmer). They had been married 31 years, so about 1880, and had 11 children, 8 of them living; five were still at home. Not found in 1901 under this name.")

    # Sarah Lyndon, Mrs Williams, at Gortrush in 1901
    SL = "ILYNDONSARAH"
    res(SL, 1901, "Gortrush, Fiddown, Kilkenny, Ireland",
        "Census 1901 (Gortrush, Fiddown, house 6): John Lyndon, 44, unmarried farmer, head; his sisters Sarah Williams, 48, and Annie Keeffe, 46, "
        "both married; Joseph Doherty, 20, nephew")
    note(SL, "In 1901 she was back at Gortrush in her brother John's house, entered as a married woman, along with another married sister, Annie Keeffe (46), and a nephew, Joseph Doherty. Annie Keeffe is not in the tree and is probably another daughter of John Lyndon and Ellen; the Doherty nephew suggests a third married sister.")
    note("ILYNDONJOHN1857", "His 1901 household at Gortrush held two married sisters, Sarah Williams (48) and Annie Keeffe (46), and a nephew Joseph Doherty (20). By 1911 only his sister Ann was with him.")
    LOG.append("Census sweep (20 Dec 2026): residences added for Sarah Gamble/Thompson at Kealfoun, Abraham Daniel on Palmerston Road, James Daniel and his mother Anne Boyle at Newtown Kilculliheen, Rebecca Daniel and John William Power at Coolfin, Robert James Cumming and Sarah Kennington at Knocklofty, William Coman at Clareen, Mary Lyndon Proctor at Ballytobin and Sarah Lyndon Williams at Gortrush.")


def census1926_20dec2026(d):
    """The 1926 Census of the Irish Free State, taken 18 April 1926 and released by the National Archives on
    18 April 2026, queried through its own endpoint (c26-api.nationalarchives.ie) in John McCarthy's Chrome,
    20 Dec 2026. Household returns for the Kenningtons, Carrs, Daniels, Gambles, Cummings, Comans, Lyndons,
    McCarthys, Fitzgeralds and Kickhams. Runs once."""
    P, F = d["people"], d["families"]
    if "IKENPHYLLIS1926" in P or "I262552727415" not in P:
        return
    C26 = "Census of Ireland 1926 (National Archives of Ireland), 18 April 1926"
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    def res(pid, place, how, probable=False):
        if pid not in P: return
        txt = ("PROBABLE. " if probable else "") + C26 + ": " + how
        for x in P[pid]["events"]:
            if x["type"] == "RESI" and x.get("date") == "18 Apr 1926":
                x["place"] = place
                if txt not in (x.get("note") or ""): x["note"] = (x.get("note", "") + "; " if x.get("note") else "") + txt
                return
        for x in P[pid]["events"]:
            if x["type"] == "RESI" and x.get("date") == "1926":
                x.update(date="18 Apr 1926", sort=[1926, 4, 18], place=place)
                x["note"] = (x.get("note", "") + "; " if x.get("note") else "") + txt
                return
        P[pid]["events"].append(e("RESI", "Residence", "18 Apr 1926", [1926, 4, 18], place, txt))
    def person(pid, given, surname, sex, yr, place, why):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [], "media": [],
                  "aka": [], "cites": [], "events": [e("BIRT", "Birth", "abt %d" % yr, [yr, 0, 0], place, why)]}
    def kid(fid, pid):
        if fid in F and pid not in F[fid]["chil"]:
            F[fid]["chil"].append(pid); P[pid]["famc"].append(fid)

    FID = "Fiddown, Kilkenny, Ireland"
    # --- James "The Ripper" Kennington and Maggie, Ballyglassoon ---
    hh = ("James Kennington, 54, farmer, head; Margaret, 48, wife, married 20 years; Moses 19, assisting on his father's farm; "
          "Richard P. 13; 'Jamie' 11 (a daughter); Margaret 10; Ellen 7. Church of Ireland")
    for pid in ("I262552727415", "I262552727468", "I262557654412", "I262552053010", "IKENMARGARETNEWMAN"):
        res(pid, "Ballyglassoon, Fiddown, Kilkenny, Ireland", hh)
    for pid, g, yr in (("IKENJAMIE1915", "Jamie", 1915), ("IKENELLEN1919", "Ellen", 1919)):
        person(pid, g, "Kennington", "F", yr, "Ballyglassoon, Fiddown, Kilkenny, Ireland", "Estimated from the 1926 census age")
        res(pid, "Ballyglassoon, Fiddown, Kilkenny, Ireland", hh); kid("F4", pid)
        note(pid, "Added 20 Dec 2026 from the 1926 census of Ballyglassoon, Fiddown, where she is a daughter in James and Margaret Kennington's house. Her birth register entry has not been looked for, and 'Jamie' may be a nickname or a mistranscription.")
    note("I262552727415", "In 1926 he farmed at Ballyglassoon with Margaret and five children at home: Moses (19), Richard P. (13, who is Percy), 'Jamie' (11), Margaret (10) and Ellen (7). The return gives 20 years of marriage, which matches July 1906.")

    # --- Ralph Kennington the blacksmith, Ballyglassoon ---
    rb = ("Ralph Kennington, 56, blacksmith, head, married 11 years, 6 children born and 6 living; Maria, 32, wife; "
          "Ethel Jane 10, William Henry 9, Margret Alice 7, Emily 6, John 5, Phyllis 0. Church of Ireland")
    person("IKENRALPH1870_BG", "Ralph", "Kennington", "M", 1870, "Ballyglassoon, Fiddown, Kilkenny, Ireland",
           "Aged 40 in the 1911 census and 56 in 1926")
    res("IKENRALPH1870_BG", "Ballyglassoon, Fiddown, Kilkenny, Ireland", rb)
    note("IKENRALPH1870_BG", "Added 20 Dec 2026, NOT yet attached to the tree. The blacksmith of Ballyglassoon, Fiddown: aged 29 in 1901 as a son in Richard Kennington's house, 40 and head in 1911, and 56 in 1926, by then married 11 years to Maria (32) with six children, Ethel Jane, William Henry, Margret Alice, Emily, John and Phyllis. Richard (aged 50 in 1901) and the elder Ralph (57 in 1901, with his sister Catherine) are the Ballyglassoon Kenningtons who are not yet placed; they are probably cousins of Moses (b. 1832) and Ralph (b. 1837) through another son of Moses Kennington and Rose Deacon.")
    person("IKENPHYLLIS1926", "Phyllis", "Kennington", "F", 1926, "Ballyglassoon, Fiddown, Kilkenny, Ireland", "An infant in the 1926 census")
    note("IKENPHYLLIS1926", "Added 20 Dec 2026 from the 1926 census as the infant daughter of Ralph Kennington, blacksmith, of Ballyglassoon. Not attached to the tree, because Ralph himself is not yet placed.")

    # --- Hannah Power, widow, Corloughan: James (b. 1875) had died ---
    hp = ("Hannah Kennington, 40, widow, farmer, head; John 17, assisting on his mother's farm; Eily 16, home duties. Church of Ireland")
    for pid in ("I262567801132", "I262566991156", "IKENELLEN1910"):
        res(pid, "Corloughan, Fiddown, Kilkenny, Ireland", hp)
    note("I262557103918", "His widow Hannah was head of the Corloughan farm in the 1926 census, aged 40, with John (17) and Eily (16) at home. He had died on 6 November 1916, so she ran the place for at least ten years.")
    note("I262567801132", "A widow farming at Corloughan in 1926, aged 40, with two of her children at home. A granddaughter of the Powers, May Kennington, 14, 'father is dead', was living at Tobernabrone the same night; she is very probably another of Hannah's children, staying with her own Power relatives.")
    person("IKENMAY1912", "May", "Kennington", "F", 1912, FID, "Aged 14 in the 1926 census")
    res("IKENMAY1912", "Tobernabrone, Fiddown, Kilkenny, Ireland",
        "May Kennington, 14, granddaughter, 'father is dead', at school, in a household at Tobernabrone, Fiddown")
    kid("F23", "IKENMAY1912")
    note("IKENMAY1912", "Added 20 Dec 2026 as a PROBABLE daughter of James Kennington and Hannah Power. In the 1926 census she is 14, a granddaughter whose father is dead, living at Tobernabrone, Fiddown. Tobernabrone is where Hannah Power's own family farmed in 1901, and James was dead by 1926, so she fits. Her birth register entry would confirm it.")

    # --- John Kennington and Anne Hannah Power, Ballygowan ---
    jg = ("John Kennington, 53, farmer, head, married 28 years; Hannah, 57, wife; Robert 19, carpenter; Richard 18, assisting on his father's farm")
    for pid in ("I262557103933", "IPOWERANNEHANNAH", "IKENROBERT1906", "IKENRICHARD1908"):
        res(pid, "Ballygowan, Fiddown, Kilkenny, Ireland", jg)

    # --- Sarah Daniel, widow, Raheenarran ---
    cr = ("Sarah Carr, 57, widow, farmer, head; Arthur 27, married, assisting on his mother's farm; 'Mary' 26, married, "
          "assisting (she is Arthur's wife, entered as a daughter); William 21; Olivia 18; grandchildren William 2, Sarah 2 and Bridget 1. Church of Ireland")
    for pid in ("I262552053123", "I262552053399", "I262552053401", "I262552053008"):
        res(pid, "Raheenarran, Boolyglass, Kilkenny, Ireland", cr)
    note("I262552053123", "A widow of four years running the Raheenarran farm in the 1926 census, with her sons Arthur (27, married) and William (21), her daughter Olivia (18) and three small grandchildren at home. The 'Mary Carr, 26, daughter, married' of the return is almost certainly Arthur's wife, written in the wrong column.")
    note("I262552053008", "At home at Raheenarran, aged 18, in the 1926 census, nine years before she married Percy Kennington.")

    # --- Daniels ---
    dw = ("Richard Daniels, 52, farmer, head, married 21 years; Elizabeth, 52, wife; Charlotte, 48, his sister, assisting on his farm; "
          "Margaret B. 19, assisting; Rose Ana 15 and Louisa M. 14, at school. Church of Ireland")
    for pid in ("IDANIELRICHARD1904", "I262557103919", "IDANIELCHARLOTTE1881", "IDANIELMARGARET1882"):
        res(pid, "Dowling, Fiddown, Kilkenny, Ireland", dw)
    for pid, g, yr in (("IDANIELROSEANNA1911", "Rose Anna", 1911), ("IDANIELLOUISA1912", "Louisa M", 1912)):
        person(pid, g, "Daniel", "F", yr, "Dowling, Fiddown, Kilkenny, Ireland", "Estimated from the 1926 census age")
        res(pid, "Dowling, Fiddown, Kilkenny, Ireland", dw); kid("FDANIEL1904", pid)
        note(pid, "Added 20 Dec 2026 from the 1926 census of Dowling, Fiddown, a daughter in Richard and Lizzie Daniel's house.")
    kid("FDANIEL1904", "IDANIELMARGARET1882")
    note("IDANIELRICHARD1904", "In 1926 he was 52 and farming at Dowling, married 21 years (he married Lizzie Kennington in October 1904), with his unmarried sister Charlotte keeping house and three daughters at home: Margaret B. (19), Rose Ana (15) and Louisa M. (14). Lizzie had 3 children born and living in 1911, so the three daughters are probably all of them, and the Margaret of 1911, aged 4, is the Margaret B. of 1926.")
    rb2 = "Robert Daniels, 52, farmer, head, married 6 years; Ellen, 48, wife. Church of Ireland. No children recorded"
    for pid in ("IDANIELROBERT1919", "I262557103920"):
        res(pid, "Blackbog, Boolyglass, Kilkenny, Ireland", rb2)
    note("IDANIELROBERT1919", "Farming at Blackbog in 1926, aged 52, married 6 years to Ellen (48), with no children in the house. The six years match his marriage to Ellie Kennington in November 1919, and Blackbog is where his father Thomas Daniel farmed; this all but settles that he was Thomas and Eliza Norwood's son.")
    rn = ("George Daniels, 74, farmer, head, married 34 years, 8 children born; Annie E., 56, wife; Henry A. 33, John W. 30, "
          "Elizabeth J. 29, George D. 27 (assisting on a cousin's farm) and Joseph 23 at home. Church of Ireland")
    note("I262552729491", "1926 census of Raheenarran: George Daniels, 74, was still farming there, married 34 years to Annie E. (56), with Henry A., John W., Elizabeth J., George D. and Joseph at home; and William Daniel, 68, a widower, now Presbyterian, with Harry (28) and Elizabeth (26). The two households run straight through from 1901 and 1911, so the ages are consistent: George born about 1852 and William about 1858.")

    # --- Gambles of Cullenagh ---
    CU = "Cullenagh, Kilmeaden, Waterford, Ireland"
    g1 = ("Richard Gamble, 65, farmer, head, married 16 years; Margaret Louisa, 49, wife; Marjorie Christina, 8, daughter. Church of Ireland")
    res("I262558740405", CU, g1)
    person("IGAMBLEMARJORIE1918", "Marjorie Christina", "Gamble", "F", 1918, CU, "Aged 8 in the 1926 census")
    res("IGAMBLEMARJORIE1918", CU, g1)
    for f in P["I262558740405"]["fams"]:
        kid(f, "IGAMBLEMARJORIE1918")
    note("I262558740405", "In 1926, aged 65, he was farming at Cullenagh with his wife Margaret Louisa (49) and their daughter Marjorie Christina (8). The return gives 16 years of marriage, so they married about 1910, which matches the 1911 census entry of 'married 1 year'.")
    note("IGAMBLEMARJORIE1918", "Added 20 Dec 2026 from the 1926 census, the only child in Richard and Margaret Louisa Gamble's house at Cullenagh. In 1911 they had had 1 child born, so there may be an older one who died or had left.")
    g2 = ("Richard Gamble, 48, single, farmer, head; his brother George 38, sister Annie 32 and brother Joseph 27, all single. Church of Ireland")
    note("IGAMBLEGEORGE1839", "His children were still at Cullenagh in 1926, fourteen years after his death: Richard (48), George (38), Annie (32) and Joseph (27), all unmarried, with Richard as head. A third Cullenagh household in 1926 was William Gamble, 76, a widower, with John (34) and Sarah (33) - the Thomas/Stephen branch of the 1889 bible statement. None of these cousins is in the tree yet.")
    note("I262557103200", "By 1926 the Cullenagh land was divided between three Gamble households: his son Richard (65) with Margaret Louisa and Marjorie; his late son George's unmarried children Richard, George, Annie and Joseph; and William Gamble (76), a widower, with John and Sarah.")
    note("I262558570926", "Dead by the 1926 census: Kealfoun was then held by Richard Thompson, 61, single, with his brother Francis, 54, who are very probably her sons. She died in 1925.")

    # --- Cummings of Knocklofty ---
    KN = "Knocklofty Demesne, Tullaghmelan, Tipperary, Ireland"
    kc = ("Robert J. Cumming, 63, farmer, head, married 29 years; Sarah, 50, wife, born Co. Kilkenny; Jane E. 26; "
          "William John 14 and James Joe 10, at school. Church of Ireland. Next door, his brother Edward (52) with his wife Rebecca "
          "and their niece Ann Caroline Cumming, 20")
    for pid in ("ICUMMINGROBJ1863", "I262553185319"):
        res(pid, KN, kc)
    for pid, g, yr, sx in (("ICUMMINGWILLIAMJ1912", "William John", 1912, "M"), ("ICUMMINGJAMESJOE1916", "James Joe", 1916, "M")):
        person(pid, g, "Cumming", sx, yr, KN, "Estimated from the 1926 census age")
        res(pid, KN, kc); kid("FCUMMING1897", pid)
        note(pid, "Added 20 Dec 2026 from the 1926 census of Knocklofty Demesne, a son in Robert James Cumming and Sarah Kennington's house.")
    note("I262553185319", "By 1926 Robert James was at last head of the Knocklofty farm, his mother Jane having died. Sarah was 50 and the return gives 29 years of marriage, matching 1897. Six of her children appear across the 1901, 1911 and 1926 returns: Robert (about 1898), Jane Elizabeth (1900), Rosanna Sarah (1902), Ann Caroline (1906, living next door with her uncle Edward in 1926), William John (1912) and James Joe (1916).")

    # --- William Coman, Clareen ---
    res("ICOMANWILLIAM1862", "Clareen, Ardmayle, Tipperary, Ireland",
        "William Coman, 64, farmer, head, married 21 years; Johanna, 55, wife; Margaret 20, Daniel 19, Johanna 17 and Timothy 13 at home")

    # --- Lyndons of Gortrush ---
    res("ILYNDONJOHN1857", "Gortrush, Fiddown, Kilkenny, Ireland",
        "John Lyndon, 70, single, farmer, head, Church of Ireland, living alone. Next door, Edward Lyndon, 79, with his sister Ellen, 77 (Roman Catholic)")
    note("ILYNDONANN", "Not in the 1926 census at Gortrush, where her brother John was living alone, so she had probably died between 1911 and 1926.")

    # --- McCarthys: the family split between the Kilfinnane shop and the Mortlestown farm ---
    MO = "Mortlestown, Ardpatrick, Limerick, Ireland"
    mo = ("Thomas McCarthy, 20, head, 'assisting in mother's shop'; Patrick J., 18, law student; Robert G., 17. "
          "The three brothers were alone in the house on census night")
    for pid in ("I262552337659", "I262553183440", "I262552053082"):
        res(pid, MO, mo)
    kf = ("Nora McCarthy, 53, widow, farmer, head, Main Street, Kilfinnane; Nora, 15, and Mary, 14, daughters, both at school")
    for pid in ("I262552335782", "I262552337662", "I262553183444"):
        res(pid, "Main Street, Kilfinnane, Limerick, Ireland", kf)
    note("I262552335782", "Thirteen years a widow by 1926, she was keeping the family on two places at once: she is head of a household on Main Street, Kilfinnane, described as a farmer, with her two youngest daughters Nora (15) and Mary (14); and her three teenage sons Thomas (20), Patrick J. (18, a law student) and Robert G. (17) were on their own in the house at Mortlestown. Thomas is entered as 'assisting in mother's shop', so the Kilfinnane shop that Thomas Patrick and his mother Kate had run in 1901 was still going.")
    note("I262553183440", "A law student at 18 in the 1926 census, living at Mortlestown with his brothers Thomas and Robert.")
    note("I262552053082", "Aged 17 in the 1926 census, at Mortlestown with his elder brothers Thomas and Patrick J. while his mother and younger sisters were at the shop on Main Street, Kilfinnane.")
    note("I262552335905", "Not in the 1926 census at Kilfinnane: she had died by then. She was 73 in 1911, so she would have been about 88.")

    # --- Fitzgeralds of Mortlestown: Maurice the doctor and Eily ---
    for i, p in P.items():
        if p.get("surname") == "Fitzgerald" and (p.get("given") or "").startswith("Maurice M"):
            res(i, MO, "Maurice Michael Fitzgerald, 44, single, Physician and Surgeon, head, at Mortlestown, with his sister Eily, 45")
            note(i, "A physician and surgeon at Mortlestown in the 1926 census, aged 44 and unmarried, keeping house with his sister Eily. He is Norah Fitzgerald's nephew, and was living a few doors from her sons.")
        if p.get("surname") == "Fitzgerald" and (p.get("given") or "").startswith("Ellen (Eily)"):
            res(i, MO, "Eily Fitzgerald, 45, single, home duties, in her brother Maurice Michael Fitzgerald's house at Mortlestown")
            note(i, "Keeping house for her brother Maurice, the Mortlestown doctor, in 1926. She never married and died at Mortlestown in 1959.")

    # --- Patrick Joseph Kickham at Enniscorthy ---
    EN = "Templeshannon, Enniscorthy, Wexford, Ireland"
    pk = ("Patrick J. Kickham, 48, head, married 15 years; Bridgid, 43, wife, born Co. Cork; Ellen Nora 12, Lawrence 10 and Mary 9. "
          "Roman Catholic. Their eldest, Catherine, was not in the house on census night")
    for pid in ("I262552054140", "I262552054143", "I262552054144", "I262552054146"):
        res(pid, EN, pk)
    note("I262552054140", "The family had moved to Templeshannon, Enniscorthy, by 1926, where he was 48 and the return gives 15 years of marriage (he married in 1911). At home were Ellen Nora (12), Lawrence (10) and 'Mary' (9). Catherine, the eldest, was elsewhere that night, and the Mary of 9 may be Rosemary, born 1913. He was a book-keeper at Youghal in 1911 and a merchant at Enniscorthy by 1941.")
    for i, p in P.items():
        if p.get("surname") == "Kickham" and (p.get("given") or "").startswith("Rosemary"):
            res(i, EN, "PROBABLE: the 'Mary Kickham, 9' in her father's house at Templeshannon, Enniscorthy")
    LOG.append("1926 Census of the Irish Free State (20 Dec 2026): households found for the Kenningtons of Ballyglassoon, Corloughan and Ballygowan, Sarah Carr at Raheenarran, the Daniels of Dowling, Blackbog and Raheenarran, three Gamble households at Cullenagh, the Cummings of Knocklofty, William Coman at Clareen, John Lyndon at Gortrush, Norah Fitzgerald's split household at Kilfinnane and Mortlestown, Maurice Fitzgerald the Mortlestown doctor, and Patrick Joseph Kickham at Enniscorthy. Nine people added.")


def registers_20dec2026(d):
    """Civil register index searches on irishgenealogy.ie, 20 Dec 2026, following the census work: the marriages
    of the Raheenarran Daniels (which register in CALLAN, not Carrick-on-Suir), Arthur Carr's marriage, and
    Jane Switzer's death. Index entries only; the register images have not been read. Runs once."""
    P, F = d["people"], d["families"]
    if "IDANIELGEORGE1852" in P or "I262552729491" not in P:
        return
    IG = "Civil register index, irishgenealogy.ie"
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    def person(pid, given, surname, sex, events):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                  "events": events, "media": [], "aka": [], "cites": []}
    def fam(fid, h, w, date, sort, place, note_):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": [],
                  "events": [e("MARR", "Marriage", date, sort, place, note_)]}
        if h: P[h]["fams"].append(fid)
        if w: P[w]["fams"].append(fid)

    RAH = "Raheenarran, Boolyglass, Kilkenny, Ireland"
    # --- George Daniel of Raheenarran and Annie Switzer ---
    person("IDANIELGEORGE1852", "George", "Daniel", "M", [
        e("BIRT", "Birth", "abt 1852", [1852, 0, 0], "Co. Kilkenny, Ireland",
          "Aged 45 in 1901, 59 in 1911 and 74 in 1926; born before civil registration began in 1864, so there is no birth entry"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], RAH, "Census 1901: George Daniel, 45, farmer, head, Irish and English speaker"),
        e("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], RAH, "Census 1911: George Daniel, 59, farmer, head"),
        e("RESI", "Residence", "18 Apr 1926", [1926, 4, 18], RAH, "Census 1926: George Daniels, 74, farmer, head, married 34 years, 8 children born")])
    person("ISWITZERANNIE1870", "Annie", "Switzer", "F", [
        e("BIRT", "Birth", "abt 1870", [1870, 0, 0], "Co. Tipperary, Ireland", "Aged 31 in 1901, 41 in 1911 and 56 in 1926, born Co. Tipperary")])
    fam("FDANIELGEORGE1891", "IDANIELGEORGE1852", "ISWITZERANNIE1870", "15 Oct 1891", [1891, 10, 15],
        "Callan district, Kilkenny, Ireland",
        IG + ", Callan district, 15 October 1891 (cima-2574805; image marriage_returns/marriages_1891/10687/5894988.pdf, NOT YET READ). "
        "The image will name both fathers and should settle whether George was a son of James Daniel of Raheenarran.")
    note("IDANIELGEORGE1852", "Added 20 Dec 2026, NOT attached to parents. The George Daniel who farmed at Raheenarran, Boolyglass, beside Sarah Daniel Carr, through all three censuses. His marriage to Annie Switzer on 15 October 1891 in the CALLAN district was found in the civil index; nineteen years of marriage in 1911 and thirty-four in 1926 both point back to 1891. He was born about 1852, before civil registration began in 1864, so no birth entry exists and the marriage register image is the only route to his father's name. He was once thought to be a missing son of James Daniel (1824-1893), whose daughter Sarah lived next door, but the 1901 return gives William Prior Daniel a brother Michael aged 63, which makes that doubtful.")
    note("ISWITZERANNIE1870", "Added 20 Dec 2026 from her marriage entry (Callan, 15 Oct 1891) and the censuses, which give her birth as Co. Tipperary about 1870. A Jane Switzer, 79, a widow born in Tipperary, was staying in the house at Raheenarran on census night 1911 and is very probably her mother; a Jane Switzer died in the Callan district in 1912 aged 80 (cide-5233239).")

    # --- William Prior Daniel, two marriages ---
    person("IDANIELWILLIAMP1858", "William Prior", "Daniel", "M", [
        e("BIRT", "Birth", "abt 1858", [1858, 0, 0], "Co. Kilkenny, Ireland",
          "Aged 43 in 1901, 44 in 1911 (understated) and 68 in 1926; born before civil registration began in 1864"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], RAH,
          "Census 1901: William Prior Daniel, 43, farmer, head; Dora, 29, wife, born Co. Carlow; Henry R. 2; Elizabeth P. 1; and his BROTHER Michael, 63, retired farmer"),
        e("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], RAH,
          "Census 1911: William Daniel, 44, farmer, head; Hannah, 36, wife, born Co. Waterford; Elizabeth 11 and Harry 12; and her brother William Quigley, 34"),
        e("RESI", "Residence", "18 Apr 1926", [1926, 4, 18], RAH,
          "Census 1926: William Daniel, 68, widower, Presbyterian, farm labourer, with Harry (28) and Elizabeth (26)")])
    person("IMILLARDORA1872", "Dora", "Millar", "F", [
        e("BIRT", "Birth", "abt 1872", [1872, 0, 0], "Co. Carlow, Ireland", "Aged 29 in the 1901 census, born Co. Carlow"),
        e("DEAT", "Death", "between 1901 and 1908", [1904, 0, 0], None, "She was alive in the 1901 census and William married again in March 1908")])
    person("IQUIGLEYHANNAH1875", "Hannah", "Quigley", "F", [
        e("BIRT", "Birth", "abt 1875", [1875, 0, 0], "Co. Waterford, Ireland", "Aged 36 in the 1911 census, born Co. Waterford")])
    fam("FDANIELWILL1897", "IDANIELWILLIAMP1858", "IMILLARDORA1872", "25 Nov 1897", [1897, 11, 25],
        "Carlow district, Ireland",
        IG + ", Carlow district, 25 November 1897 (cima-2146387; image marriage_returns/marriages_1898/10408/5790108a.pdf, NOT YET READ)")
    fam("FDANIELWILL1908", "IDANIELWILLIAMP1858", "IQUIGLEYHANNAH1875", "25 Mar 1908", [1908, 3, 25],
        "Callan district, Kilkenny, Ireland",
        IG + ", Callan district, 25 March 1908 (cima-2031445; image marriage_returns/marriages_1908/10048/5654774.pdf, NOT YET READ)")
    for pid, g, yr in (("IDANIELHENRYR1899", "Henry R (Harry)", 1899), ("IDANIELELIZP1900", "Elizabeth P", 1900)):
        person(pid, g, "Daniel", "M" if "Henry" in g else "F",
               [e("BIRT", "Birth", "abt %d" % yr, [yr, 0, 0], RAH, "Estimated from the 1901, 1911 and 1926 census ages")])
        F["FDANIELWILL1897"]["chil"].append(pid); P[pid]["famc"].append("FDANIELWILL1897")
    note("IDANIELWILLIAMP1858", "Added 20 Dec 2026, NOT attached to parents. The William Daniel who farmed at Raheenarran beside George. Two marriages found in the civil index on 20 Dec 2026: Dora Millar in the Carlow district on 25 November 1897, and, after Dora's death, Hannah Quigley in the Callan district on 25 March 1908. Hannah's brother William Quigley was living with them in 1911, which confirms the identification. His two children, Harry and Elizabeth, were born to Dora about 1899 and 1900 and were still at home, unmarried, in 1926, by which time he was a widower again and returned as Presbyterian rather than Church of Ireland. The 1901 return gives him a BROTHER Michael, aged 63, so Michael was born about 1838: too early for both to be sons of James Daniel (born 1824). Their father is unknown, and as both were born before 1864 the marriage register images are the only route to his name.")
    note("IQUIGLEYHANNAH1875", "Added 20 Dec 2026. Her surname was confirmed by the civil marriage index (Callan, 25 March 1908) and by the 1911 census, where her brother William Quigley, 34, born Co. Waterford, was living in the house at Raheenarran.")

    # --- Arthur Carr's marriage ---
    A = "I262552053399"
    if A in P:
        person("IMCCARTHYMARY1900", "Mary", "McCarthy", "F", [
            e("BIRT", "Birth", "abt 1900", [1900, 0, 0], "Co. Kilkenny, Ireland", "Aged 26 in the 1926 census")])
        fam("FCARRARTHUR1923", A, "IMCCARTHYMARY1900", "9 Jul 1923", [1923, 7, 9], "Kilkenny district, Ireland",
            IG + ", Kilkenny district, 9 July 1923 (cima-1199566; image marriage_returns/marriages_1923/09186/5322889.pdf, NOT YET READ)")
        for pid, g, yr, sx in (("ICARRWILLIAM1924", "William", 1924, "M"), ("ICARRSARAH1924", "Sarah", 1924, "F"),
                               ("ICARRBRIDGET1925", "Bridget", 1925, "F")):
            person(pid, g, "Carr", sx, [e("BIRT", "Birth", "abt %d" % yr, [yr, 0, 0], RAH, "Estimated from the 1926 census age")])
            F["FCARRARTHUR1923"]["chil"].append(pid); P[pid]["famc"].append("FCARRARTHUR1923")
        note(A, "He married Mary McCarthy in the Kilkenny district on 9 July 1923 (civil index, found 20 Dec 2026). That identifies the 'Mary Carr, 26, daughter, married' of the 1926 census at Raheenarran as his wife, entered in the wrong column, and the three small grandchildren in that household - William (2), Sarah (2) and Bridget (1) - as their children. He died at Fiddown in 1969.")
    note("I262552053123", "The three grandchildren in her house in 1926 were the children of her son Arthur, who had married Mary McCarthy in July 1923.")

    # --- Kate Dillon: death candidates ---
    note("I262552335905", "Her death has not been settled. She was head of a shop household on Main Street, Kilfinnane, in 1911 aged 73, and was gone by the 1926 census. Two candidates in the Kilmallock district (civil index, 20 Dec 2026): Kate McCarthy, 1920, aged 83 (cide-5771080; image deaths_returns/deaths_1920/05120/4408685.pdf), which fits a birth about 1837 and so the 1836 baptism and the 1911 age; and Kate McCarthy, 1922, aged 80 (cide-3343910; image deaths_returns/deaths_1922/05070/4390243.pdf). Neither image has been read. Note that her age of 55 in the 1901 census does not fit either, and is probably understated.")

    # --- the register page shared by the two 1904 Kennington marriages ---
    note("I262557103919", "Her marriage to Richard Daniel on 6 October 1904 and her sister-in-law Hannah Power's marriage to her brother James on 27 October 1904 were entered on the SAME page of the Carrick-on-Suir register (cima-1950444 and cima-1902997 both point to image marriage_returns/marriages_1904/10218/5719615.pdf). One image therefore gives the fathers of both brides and both grooms, which would settle Richard Daniel's parentage and whether Hannah Power's father was the William or the John of the Tobernabrone household.")
    note("I262567801132", "Her marriage entry is cima-1902997, Carrick-on-Suir, 27 October 1904, on the same register page as Lizzie Kennington's marriage to Richard Daniel three weeks earlier (image marriage_returns/marriages_1904/10218/5719615.pdf, not yet read). That image names her father and would settle whether he was the William Power (76) or the John Power (42) of the 1901 Tobernabrone household.")
    note("IDANIELROBERT1919", "His marriage entry in the civil index is cima-1683203: Robert Daniel and Ellen Kennington, Carrick-on-Suir, dated 26 November 1919, a day earlier than the 27 November in the tree. The image (marriage_returns/marriages_1919/09697/5517520.pdf) has not been read; it names his father and would turn the Thomas Daniel link from probable into proven.")
    note("IDANIELRICHARD1904", "A birth was registered for a Richard Daniel in the Carrick-on-Suir district in 1873 (cibi-10721001; image birth_returns/births_1873/03194/2170975.pdf, not yet read). If that image names Richard Daniel of Dowling as the father it fixes this Richard's birth year, which the censuses leave between about 1873 and 1878.")
    LOG.append("Civil register index searches (20 Dec 2026): George Daniel m. Annie Switzer 1891 and William Prior Daniel m. Dora Millar 1897 and Hannah Quigley 1908, all registering in CALLAN or Carlow, not Carrick-on-Suir; Arthur Carr m. Mary McCarthy 1923; Jane Switzer d. 1912; two candidates for Kate Dillon's death. Eleven people added; no register images read yet.")


def registers_read_21dec2026(d):
    """21 Dec 2026: four civil marriage register images read (supplied by John McCarthy, saved in
    tools/research/sources/registers/). They settle Richard Daniel junior's father, Hannah Power's father,
    Robert Daniel's father, and George Daniel of Raheenarran's father. Runs once."""
    P, F = d["people"], d["families"]
    if "IPOWERJOHN1859" in P or "I262567801132" not in P:
        return
    SRC = "Civil marriage register (image read 21 Dec 2026)"
    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x
    def person(pid, given, surname, sex, events):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                  "events": events, "media": [], "aka": [], "cites": []}
    def kid(fid, pid):
        if fid in F and pid not in F[fid]["chil"]:
            F[fid]["chil"].append(pid)
            if fid not in P[pid]["famc"]: P[pid]["famc"].append(fid)
    def setmarr(fid, date, sort, note_):
        if fid not in F: return
        for x in F[fid].get("events", []):
            if x["type"] == "MARR":
                x["date"] = date; x["sort"] = sort
                x["note"] = (x.get("note", "") + "; " if x.get("note") else "") + note_
                return
        F[fid].setdefault("events", []).append(e("MARR", "Marriage", date, sort, None, note_))

    PIL = "Piltown Church, Fiddown, Kilkenny, Ireland"
    # ---------- Page 205 of the 1904 Carrick-on-Suir register: entries 17 and 18 ----------
    setmarr("FDANIEL1904", "6 Oct 1904", [1904, 10, 6],
            SRC + ", Piltown Church, parish of Fiddown, Co. Kilkenny, entry 17, 6 October 1904: Richard Daniel, full age, "
            "bachelor, farmer, of Dowling, Piltown, son of Richard Daniel, farmer; Eliza Kennington, full age, spinster, of "
            "Corloughan, Piltown, daughter of Ralph Kennington, farmer. By licence. Witnesses James Kennington and Maggie Kennington")
    setmarr("F23", "27 Oct 1904", [1904, 10, 27],
            SRC + ", Piltown Church, parish of Fiddown, Co. Kilkenny, entry 18, 27 October 1904: James Kennington, full age, "
            "bachelor, farmer, of Corloughan, Piltown, son of Ralph Kennington, farmer; Hannah Power, aged 20, spinster, of "
            "Tobernabrone, Piltown, daughter of JOHN POWER, farmer. By licence. Witnesses John Lyndon and Ellie Kennington")
    note("IDANIELRICHARD1904", "PROVEN 21 Dec 2026. His marriage register of 6 October 1904 names his father as Richard Daniel, farmer, and gives his own residence as Dowling, Piltown. That settles him as the son of Richard Daniel of Dowling who died there in 1908, and matches the informant at that death being 'Lizzie Daniel, daughter-in-law'. The register gives his age only as 'full', so his birth year is still open between about 1873 and 1878.")
    note("I262557103919", "Her marriage register of 6 October 1904 names her father as Ralph Kennington, farmer, and her residence as Corloughan. Her brother James and his future wife's sister-in-law Maggie Kennington were the witnesses; James married Hannah Power on the next entry of the same page three weeks later.")

    # ---------- Hannah Power's parents ----------
    TOB = "Tobernabrone, Fiddown, Kilkenny, Ireland"
    person("IPOWERJOHN1859", "John", "Power", "M", [
        e("BIRT", "Birth", "abt 1859", [1859, 0, 0], "Co. Kilkenny, Ireland", "Aged 42 in the 1901 census"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], TOB,
          "Census 1901 (Tobernabrone house 3): John Power, 42, farmer, in his widowed father William's household, with his wife Margaret, 43")])
    person("IPOWERMARGARET1858", "Margaret", "Power", "F", [
        e("BIRT", "Birth", "abt 1858", [1858, 0, 0], None, "Aged 43 in the 1901 census"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], TOB, "Census 1901: Margaret Power, 43, daughter-in-law in William Power's household at Tobernabrone")])
    F["FPOWERJOHN"] = {"id": "FPOWERJOHN", "husb": "IPOWERJOHN1859", "wife": "IPOWERMARGARET1858", "chil": [], "events": []}
    P["IPOWERJOHN1859"]["fams"].append("FPOWERJOHN"); P["IPOWERMARGARET1858"]["fams"].append("FPOWERJOHN")
    kid("FPOWERJOHN", "I262567801132")
    person("IPOWERANNIE1889", "Annie", "Power", "F", [
        e("BIRT", "Birth", "abt 1889", [1889, 0, 0], TOB, "Aged 12 in the 1901 census"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], TOB, "Census 1901: Annie Power, 12, at Tobernabrone")])
    kid("FPOWERJOHN", "IPOWERANNIE1889")
    person("IPOWERWILLIAM1825", "William", "Power", "M", [
        e("BIRT", "Birth", "abt 1825", [1825, 0, 0], "Co. Kilkenny, Ireland", "Aged 76 in the 1901 census"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], TOB,
          "Census 1901 (Tobernabrone house 3): William Power, 76, widower, farmer, head, with his son John, John's wife Margaret, "
          "two daughters, four grandchildren and his brother Richard, 60. Church of Ireland")])
    F["FPOWERWILLIAM"] = {"id": "FPOWERWILLIAM", "husb": "IPOWERWILLIAM1825", "wife": None, "chil": [], "events": []}
    P["IPOWERWILLIAM1825"]["fams"].append("FPOWERWILLIAM")
    kid("FPOWERWILLIAM", "IPOWERJOHN1859")
    note("I262567801132", "ANSWERED 21 Dec 2026. Her marriage register of 27 October 1904 gives her age as 20 and names her father as JOHN Power, farmer, of Tobernabrone, not the William Power who headed the house. So she was the daughter of John Power (42 in 1901) and Margaret, and William Power (76) was her grandfather. The 1901 enumerator wrote 'daughter' against her in a three-generation household, which is what made it ambiguous. Her age of 20 in October 1904 fits her birth on 13 July 1884 exactly. A John Power signed as a witness.")
    note("IPOWERJOHN1859", "Added 21 Dec 2026 from his daughter Hannah's 1904 marriage register, which names her father as John Power, farmer, of Tobernabrone, and from the 1901 census, where he is 42 and living in his widowed father William's house at Tobernabrone with his wife Margaret. His own parentage beyond William has not been looked for.")
    note("IPOWERWILLIAM1825", "Added 21 Dec 2026. Head of the Tobernabrone household in 1901, aged 76 and a widower, with his son John, John's wife and children, and his own brother Richard, 60. He was Hannah Power's grandfather, not her father, as her 1904 marriage register shows.")
    note("IPOWERANNIE1889", "Added 21 Dec 2026 from the 1901 census, where she is 12 at Tobernabrone, most likely Hannah's younger sister. The relationship is from the census column alone.")

    # ---------- Robert Daniel's father ----------
    setmarr("FDANIEL1919", "26 Nov 1919", [1919, 11, 26],
            SRC + ", Piltown Church, parish of Fiddown, Co. Kilkenny, entry 31, 26 November 1919: Robert Daniel, full age, "
            "bachelor, farmer, of Blackbog, son of Thos. Daniel, farmer; Ellen Kennington, full age, spinster, of The Avenue, "
            "Piltown, daughter of Ralph Kennington, farmer. By licence, by R. M. Boyd. Witnesses Henry H. Daniels and M. G. "
            "Kennington. Certified by R. M. Killett, Rector of Piltown, 8 January 1920")
    note("IDANIELROBERT1919", "PROVEN 21 Dec 2026. His marriage register of 26 November 1919 names his father as 'Thos. Daniel, farmer' and his own residence as Blackbog, which settles him as the son of Thomas Daniel and Eliza Norwood of Blackbog. The date in the register is the 26th, a day earlier than the 27th previously held. One witness was Henry H. Daniels, very probably Henry A. Daniel of Raheenarran, George's son; the other was M. G. Kennington, the bride's niece Margaret Gertrude.")

    # ---------- George Daniel of Raheenarran: his father was HENRY, not James ----------
    setmarr("FDANIELGEORGE1891", "15 Oct 1891", [1891, 10, 15],
            SRC + ", Parish Church, parish of Ballingarry, Co. Tipperary, Callan registrar's district, entry 26, 15 October 1891: "
            "George Daniel, full age, bachelor, farmer, of Kilmoganny, son of HENRY DANIEL, farmer; Annie E. Switzer, full age, "
            "spinster, of Lisnamrock(?), daughter of Philip Switzer, farmer. Church of Ireland, by licence, by N. J. Warner, "
            "curate of the parish. Witnesses Thomas H. Brown and Hannah Switzer")
    kid("FDANHENJR", "IDANIELGEORGE1852")
    person("ISWITZERPHILIP", "Philip", "Switzer", "M", [
        e("OCCU", "Occupation", "15 Oct 1891", [1891, 10, 15], "Co. Tipperary, Ireland", "Farmer, named in his daughter Annie's marriage register")])
    F["FSWITZERPHILIP"] = {"id": "FSWITZERPHILIP", "husb": "ISWITZERPHILIP", "wife": None, "chil": [], "events": []}
    P["ISWITZERPHILIP"]["fams"].append("FSWITZERPHILIP")
    kid("FSWITZERPHILIP", "ISWITZERANNIE1870")
    note("IDANIELGEORGE1852", "ANSWERED 21 Dec 2026, and not as expected. His marriage register of 15 October 1891 names his father as HENRY Daniel, farmer, and gives George's own residence as Kilmoganny. He was therefore NOT a son of James Daniel of Raheenarran, as the Carr household next door had suggested. The only Henry Daniel of the right generation in the tree is Henry Daniel junior (born about 1810, married Eliza Deacon in 1832, died 1896 in the Carrick-on-Suir district), who had no children recorded; George fits him as a son, and the register implies Henry was still living in October 1891. Attached to that couple as probable. It also means the Raheenarran Daniels were a separate branch farming beside James's daughter Sarah, which fits the Henry Daniel junior DNA already noted on John Daniel of Raheen.")
    note("ISWITZERANNIE1870", "Her marriage register of 15 October 1891 names her father as Philip Switzer, farmer, and gives her as Annie E. Switzer of Lisnamrock(?). The marriage was at Ballingarry parish church, Co. Tipperary, which was probably her home parish, and a Hannah Switzer was a witness. The Jane Switzer, 79, born Co. Tipperary, staying with the family at Raheenarran in 1911 and dying in the Callan district in 1912 aged 80 is most likely Philip's widow.")
    note("IDANIELWILLIAMP1858", "George Daniel of the neighbouring Raheenarran house turned out to be a son of Henry Daniel, not James (marriage register, 15 Oct 1891, read 21 Dec 2026). William and his brother Michael, born about 1838, are therefore likely to be Henry's sons too, which would make all three brothers, but no register has yet been read for William. His own marriage entry of 25 March 1908 in the Callan district (cima-2031445) has still not been seen. That record carries TWO images, 5654774.pdf and 5654772.pdf; 5654774 was read on 21 Dec 2026 and holds a different entry (John Quigley and Elizabeth Jane Ruck, 16 January 1908), so the entry wanted is on 5654772.pdf.")
    note("IQUIGLEYHANNAH1875", "A lead from image 5654774.pdf, the first of the two attached to her own marriage record, which holds a different entry: John Quigley, gardener, of Ballyquin, Carrick-on-Suir, son of James Quigley, farmer, married Elizabeth Jane Ruck at Owning church in the parish of Fiddown on 16 January 1908, with a Hannah Quigley as witness. Ballyquin is in Co. Waterford, which matches Hannah's birthplace in the 1911 census, and the brother who lived with her at Raheenarran was a William Quigley. So her father was probably James Quigley of Ballyquin, with John as a brother. Her own marriage entry has still to be read.")
    note("IDANHENRYJR", "His son George was identified on 21 Dec 2026 from George's 1891 marriage register, which names the father as Henry Daniel, farmer. Until then this couple had no children recorded. George farmed at Raheenarran, beside James Daniel's family, and William Prior Daniel and his brother Michael (born about 1838) are likely to be Henry's sons as well.")
    LOG.append("Four marriage register images read (21 Dec 2026): Richard Daniel junior proven son of Richard Daniel of Dowling; Hannah Power proven daughter of JOHN Power of Tobernabrone, not William; Robert Daniel proven son of Thomas Daniel of Blackbog; George Daniel of Raheenarran shown to be a son of HENRY Daniel, not James, and attached to Henry Daniel junior and Eliza Deacon. Five people added.")


def register_william_prior_21dec2026(d):
    """21 Dec 2026: the right image of the two on cima-2031445 read. William Prior Daniel's marriage of
    25 March 1908 names his father as Henry Daniel, the same father as George Daniel's 1891 marriage, so the
    two Raheenarran farmers were brothers. Runs once."""
    P, F = d["people"], d["families"]
    W = "IDANIELWILLIAMP1858"
    if W not in P or "FDANHENJR" not in F or W in F["FDANHENJR"]["chil"]:
        return
    F["FDANHENJR"]["chil"].append(W)
    if "FDANHENJR" not in P[W]["famc"]: P[W]["famc"].append("FDANHENJR")
    for x in F.get("FDANIELWILL1908", {}).get("events", []):
        if x["type"] == "MARR":
            x["place"] = "Clonegam, Waterford, Ireland"
            x["note"] = ("Civil marriage register (image read 21 Dec 2026), the parish church of Clonegam, Co. Waterford, "
                         "entry 86, 25 March 1908: William Prior Daniel, full age, WIDOWER, farmer, of Raheenarran, Kilmaganny, "
                         "son of Henry Daniel, farmer; Hannah Quigley, full age, spinster, of Ballyquin, Portlaw, daughter of "
                         "James Quigley, farmer. By licence, by William W. Flemyng, rector. Witnesses Joseph W. Brown and "
                         "Florence Gloria Garlick. Certified by Cecil Warde Greenstreet, curate of Clonegam, 27 November 1908")
    for x in P[W]["events"]:
        if x["type"] == "BIRT":
            x["note"] = ("Aged 43 in 1901, 44 in 1911 (understated) and 68 in 1926; born before civil registration began in 1864. "
                         "His full name, Prior, appears in the 1901 census and in his 1908 marriage register")
    note(W, "PROVEN 21 Dec 2026. His marriage register of 25 March 1908 names his father as Henry Daniel, farmer, and his own residence as Raheenarran, Kilmaganny. That is the same father named in George Daniel's 1891 marriage, so George and William were brothers, both sons of Henry Daniel, and the brother Michael (aged 63 in 1901) was a third. The entry also calls him a widower, which confirms that Dora Millar died between the 1901 census and March 1908. The marriage was at Clonegam, Co. Waterford, Hannah's own parish, not in Kilkenny, which is why earlier searches of the Carrick-on-Suir and Kilkenny registers missed it.")
    note("IQUIGLEYHANNAH1875", "PROVEN 21 Dec 2026: her marriage register of 25 March 1908 names her father as James Quigley, farmer, of Ballyquin, Portlaw, Co. Waterford, which matches her census birthplace and the William Quigley who lived with the family at Raheenarran. John Quigley, who married Elizabeth Jane Ruck at Owning two months earlier and whose father was the same James Quigley of Ballyquin, was very probably her brother.")
    note("IDANHENRYJR", "Two of his sons are now identified from their marriage registers: George (1891) and William Prior (1908), both of Raheenarran. A third brother, Michael, born about 1838, was living with William in 1901. Henry himself was still being described as a farmer in 1891 and died in 1896 in the Carrick-on-Suir district.")
    note("IMILLARDORA1872", "Dead by 25 March 1908: her husband William was entered as a widower in the register when he married Hannah Quigley that day.")
    person_name = P[W]
    LOG.append("William Prior Daniel's 1908 marriage register read (21 Dec 2026): his father was Henry Daniel, the same as George Daniel's, so the two Raheenarran farmers were brothers; Hannah Quigley proven daughter of James Quigley of Ballyquin.")


def register_dora_miller_21dec2026(d):
    """21 Dec 2026: William Prior Daniel's first marriage register (Bagenalstown, 25 Nov 1897) read. It names
    Henry Daniel as his father a third time and gives Dora's father as David Miller. Runs once."""
    P, F = d["people"], d["families"]
    DO = "IMILLARDORA1872"
    if DO not in P or "IMILLERDAVID" in P:
        return
    P[DO]["surname"] = "Miller"
    P[DO].setdefault("aka", [])
    if "Dora Millar" not in P[DO]["aka"]: P[DO]["aka"].append("Dora Millar")
    P["IMILLERDAVID"] = {"id": "IMILLERDAVID", "given": "David", "surname": "Miller", "sex": "M",
        "famc": [], "fams": ["FMILLERDAVID"], "media": [], "aka": [], "cites": [],
        "events": [{"type": "OCCU", "label": "Occupation", "date": "25 Nov 1897", "sort": [1897, 11, 25],
                    "place": "Dunleckney, Carlow, Ireland",
                    "note": "Farmer of Dunleckney parish, named in his daughter Dora's marriage register, which he also witnessed"}]}
    F["FMILLERDAVID"] = {"id": "FMILLERDAVID", "husb": "IMILLERDAVID", "wife": None, "chil": [DO], "events": []}
    if "FMILLERDAVID" not in P[DO]["famc"]: P[DO]["famc"].append("FMILLERDAVID")
    for x in F.get("FDANIELWILL1897", {}).get("events", []):
        if x["type"] == "MARR":
            x["place"] = "Bagenalstown, Dunleckney, Carlow, Ireland"
            x["note"] = ("Civil marriage register (image read 21 Dec 2026), Bagenalstown, parish of Dunleckney, Co. Carlow, "
                         "entry 20, 25 November 1897: Wm Prior Daniel, full age, bachelor, farmer, of Raheenarran, Kilmoganny, "
                         "son of Henry Daniel, farmer; Dora Miller, full age, spinster, of Dunleckney parish, daughter of "
                         "David Miller, farmer. Church of Ireland, by licence. Witnesses David Miller and Gertr. Eaton Brown")
    note(DO, "Her surname is written Miller, not Millar, in her marriage register of 25 November 1897, both for her and for her father David Miller, farmer, of Dunleckney parish, Co. Carlow; the civil index spells it Millar. She was living in Dunleckney parish at the marriage and died between the 1901 census and March 1908, when William remarried as a widower.")
    note("IMILLERDAVID", "Added 21 Dec 2026 from his daughter Dora's marriage register (Bagenalstown, 25 November 1897), which names him as David Miller, farmer, and which he witnessed.")
    note("IDANIELWILLIAMP1858", "His first marriage register (Bagenalstown, Co. Carlow, 25 November 1897) calls him a bachelor of Raheenarran, Kilmoganny, and names his father as Henry Daniel, farmer. That is the third register to give Henry as the father of the Raheenarran brothers, after George's in 1891 and William's own second marriage in 1908, so the identification no longer rests on one entry.")
    note("IDANHENRYJR", "Three marriage registers now name a Henry Daniel, farmer, as the father of the Raheenarran brothers: George's in 1891 and William Prior's in 1897 and 1908. None gives a townland, so the link to this Henry still rests on his being the only Henry of that generation in the tree.")
    LOG.append("William Prior Daniel's first marriage register read (21 Dec 2026): Bagenalstown, 25 Nov 1897, a bachelor of Raheenarran, son of Henry Daniel; Dora's surname corrected to Miller and her father David Miller added.")


def registers_read2_21dec2026(d):
    """21 Dec 2026, second reading session: the 1873 Piltown birth page and the 1920 and 1922 death pages read
    directly. Gives Kate Dillon's death, confirms James Kennington's birth, and rules out the 1873 Richard
    Daniel. Runs once."""
    P, F = d["people"], d["families"]
    K = "I262552335905"
    if K not in P or any(x["type"] == "DEAT" for x in P[K]["events"]):
        return
    P[K]["events"].append({"type": "DEAT", "label": "Death", "date": "10 Apr 1920", "sort": [1920, 4, 10],
        "place": "Kilfinane, Limerick, Ireland",
        "note": "Civil death register (image read 21 Dec 2026), Kilfinane registrar's district, Kilmallock union, Co. Limerick, "
                "entry 221: died 10 April 1920 at Kilfinane, aged 83, widow, 'shopkeeper widow'; cause old age, no recent medical "
                "attendance; informant Mary O'Dea (reading uncertain), her mark, present at death, Kilfinane; registered 16 April 1920."})
    note(K, "Her death is settled, 21 Dec 2026: 10 April 1920 at Kilfinane, aged 83, a widow entered as 'shopkeeper widow', of old age. "
            "Everything matches the Kate McCarthy who kept a shop at 29 Main Street, Kilfinnane, in the 1911 census aged 73, and the age "
            "points to a birth about 1837, close to her baptism in March 1836. The other candidate, Kate McCarthy who died in 1922 aged 80, "
            "is ruled out: the registrar's certificate at the foot of that page shows the entry belongs to the CHARLEVILLE district in Co. Cork, "
            "not Kilfinane. Her age of 55 in the 1901 census remains the odd one out and is simply wrong.")
    note("I262552727415", "His birth register has been read (21 Dec 2026): entry 375 in the Piltown register, born 20 March 1873 at Avenue, "
            "son of Moses Kennington of Avenue, farmer, and Jane Kennington formerly Gamble; his mother was the informant and registered "
            "the birth on 18 April 1873. It confirms the date already held and names both parents in an original record.")
    note("IDANIELRICHARD1904", "The 1873 Carrick-on-Suir birth once offered as his (cibi-10721001) has been read and is NOT him: entry 379 of "
            "the Piltown register is Richard, born 15 April 1873 at Graigavine, son of Patrick Daniel, labourer, of Graigavine, and Kate Daniel "
            "formerly Dwyer, a Roman Catholic labouring family. His own birth is therefore still unfound; the censuses leave it between about "
            "1873 and 1878, and the Church of Ireland family at Dowling should be looked for in other years of the Piltown register.")
    LOG.append("Register images read directly in the browser (21 Dec 2026): Kate Dillon died 10 April 1920 at Kilfinane aged 83, a shopkeeper widow; James Kennington's 1873 birth confirmed from the original; the 1873 Richard Daniel birth ruled out as a different family.")



def margaret_daniel_split_21dec2026(d):
    """21 Dec 2026 (John asked for this to be tidied). Margaret Daniel had been attached as a daughter of BOTH Richard
    senior and Margaret Leader AND Richard junior and Lizzie Kennington. The records describe two different women:
    Margaret, 19 in 1901, daughter of Richard senior (probably the granddaughter who registered Patrick Daniel's death
    in 1895), and Margaret B., 4 in 1911 and 19 in 1926, daughter of Richard junior and Lizzie. Split them. Runs once."""
    P, F = d["people"], d["families"]
    if "IDANIELMARGARETB1907" in P or "IDANIELMARGARET1882" not in P:
        return
    DOW = "Dowling, Fiddown, Kilkenny, Ireland"
    m = P["IDANIELMARGARET1882"]
    f = F.get("FDANIEL1904")
    if f and "IDANIELMARGARET1882" in f["chil"]:
        f["chil"].remove("IDANIELMARGARET1882")
    m["famc"] = [x for x in m["famc"] if x != "FDANIEL1904"]
    r1926 = [e for e in m["events"] if e["type"] == "RESI" and "1926" in (e.get("date") or "")]
    m["events"] = [e for e in m["events"] if e not in r1926]
    P["IDANIELMARGARETB1907"] = {"id": "IDANIELMARGARETB1907", "given": "Margaret B.", "surname": "Daniel", "sex": "F",
        "famc": ["FDANIEL1904"], "fams": [], "media": [], "aka": [], "cites": [],
        "events": [{"type": "BIRT", "label": "Birth", "date": "abt 1907", "sort": [1907, 0, 0], "place": DOW,
                    "note": "Aged 4 in the 1911 census and 19 in the 1926 census"}] + r1926}
    if f:
        f["chil"].insert(0, "IDANIELMARGARETB1907")
    note("IDANIELMARGARETB1907", "Split off 21 Dec 2026 from her aunt Margaret (born about 1882), with whom she had been merged. She is the Margaret aged 4 in Richard and Lizzie Daniel's house in 1911 and 'Margaret B.', 19, assisting on the farm in 1926, so born about 1907, the eldest of their three daughters.")
    note("IDANIELMARGARET1882", "Daughter of Richard Daniel senior and Margaret Leader only. She had been wrongly attached to her brother Richard and Lizzie as well; their daughter Margaret B. (born about 1907) is a different person and now has her own entry.")
    LOG.append("Margaret Daniel split (21 Dec 2026): Margaret (b. about 1882), daughter of Richard Daniel and Margaret Leader, and her niece Margaret B. (b. about 1907), daughter of Richard Daniel junior and Lizzie Kennington, had been merged into one person with two sets of parents.")
    note("IKENRALPH1870_BG", "John (21 Dec 2026): certainly a relative and should be placed on the tree in time; his parents are still to be established.")



def ballyglassoon_kenningtons_21dec2026(d):
    """21 Dec 2026: the Ballyglassoon Kenningtons placed. Register images read: Moses Kennington's death (1894),
    Richard Kennington and Eliza Gamble's marriage (1867), their son Ralph's birth (1870), Richard's death (1910),
    and the 1915 marriage and children of Ralph the blacksmith. Runs once."""
    P, F = d["people"], d["families"]
    if "IKENMOSES1812" in P or "IKENRALPH1870_BG" not in P:
        return
    BG = "Ballyglassoon, Fiddown, Kilkenny, Ireland"
    AV = "The Avenue, Bessborough, Piltown, Kilkenny, Ireland"

    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x

    def person(pid, given, surname, sex, events):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                  "events": events, "media": [], "aka": [], "cites": []}

    def fam(fid, h, w, ev=None):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": [], "events": [ev] if ev else []}
        for x in (h, w):
            if x: P[x]["fams"].append(fid)

    def child(fid, pid):
        F[fid]["chil"].append(pid)
        if fid not in P[pid]["famc"]: P[pid]["famc"].append(fid)

    # Moses (Ralph) of Ballyglassoon, c.1812-1894
    person("IKENMOSES1812", "Moses", "Kennington", "M", [
        e("BIRT", "Birth", "abt 1812", [1812, 0, 0], None, "Aged 82 at death in October 1894"),
        e("RESI", "Residence", "abt 1850", [1850, 0, 0], BG, "Griffith's Valuation: probably the \"Moses Kennington (Ralph)\" holding about 18 acres at Ballyglassoon"),
        e("DEAT", "Death", "6 Oct 1894", [1894, 10, 6], BG,
          "Civil death register (image read 21 Dec 2026), Piltown registrar's district, Carrick-on-Suir union, Co. Kilkenny, 1894, entry 279: "
          "Moses Kennington died 6 October 1894 at Ballyglassoon, parish of Fiddown; male, widower, 82, farmer; cause cancer of the groin, "
          "six months, certified; informant Ralph Kennington, son, present at death, Ballyglassoon; registered 19 October 1894 (irishgenealogy.ie cide-4003396)."),
        e("PROB", "Probate", "Nov 1909", [1909, 11, 0], None, "Administration of his estate (\u00a396 15s) granted to Ralph Kennington, farmer")])
    fam("FKENMOSES1812", "IKENMOSES1812", None)
    if "I262557289520" in P:
        fam("FKENRALPH1789", "I262557289520", None)
        child("FKENRALPH1789", "IKENMOSES1812")
    person("IKENRALPH1839", "Ralph", "Kennington", "M", [
        e("BIRT", "Birth", "abt 1840", [1840, 0, 0], BG, "Aged 57 in 1901, 72 in 1911 and 77 at death"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], BG, "1901 census: Ralph Kennington 57, head, farmer, not married, Church of Ireland; with his sister Catherine 52"),
        e("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], BG, "1911 census: Ralph Kennington 72, single farmer"),
        e("DEAT", "Death", "10 Apr 1917", [1917, 4, 10], BG, "Bachelor farmer, aged 77")])
    child("FKENMOSES1812", "IKENRALPH1839")
    person("IKENCATHERINE1849", "Catherine", "Kennington", "F", [
        e("BIRT", "Birth", "abt 1849", [1849, 0, 0], BG, "Aged 52 in 1901"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], BG, "1901 census: sister of the head, Ralph Kennington, unmarried")])
    child("FKENMOSES1812", "IKENCATHERINE1849")

    # Richard the blacksmith and Eliza Gamble
    person("IKENRICHARD1843", "Richard", "Kennington", "M", [
        e("BIRT", "Birth", "abt 1843", [1843, 0, 0], None, "Aged 67 at death in 1910 (50 in the 1901 census)"),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], BG, "1901 census: Richard Kennington 50, head, blacksmith, married, Church of Ireland; son Ralph 29, blacksmith; servant John Aylward 17"),
        e("DEAT", "Death", "11 Sep 1910", [1910, 9, 11], "Clover Pond, Bessborough Park, Piltown, Kilkenny, Ireland",
          "Civil death register (image read 21 Dec 2026), Piltown district, Carrick-on-Suir union, 1910, entry 481: died 11 September 1910 at "
          "Clover Pond, Bessborough Park, Piltown; Richard Kennington, late The Avenue; male, married, 67, blacksmith; cause found drowned; "
          "informant Ralph Kennington, son of deceased, found the body, The Avenue; registered 20 September 1910 (irishgenealogy.ie cide-5132642).")])
    person("IGAMBLEELIZA1845", "Eliza", "Gamble", "F", [
        e("RESI", "Residence", "1867", [1867, 0, 0], "Cullenagh, Kilmeaden, Waterford, Ireland", "Of Cullenagh when she married; daughter of Francis Gamble, farmer")])
    fam("FKENRICHARD1867", "IKENRICHARD1843", "IGAMBLEELIZA1845",
        e("MARR", "Marriage", "24 Jul 1867", [1867, 7, 24], "Kilmeaden Church, Kilmeaden, Waterford, Ireland",
          "Civil marriage register (image read 21 Dec 2026), Church of Ireland, by licence: Richard Kennington, full age, bachelor, farmer, of "
          "Bessborough, Co. Kilkenny, father ... Kennington (first name left blank), farmer; Eliza Gamble, spinster, of Cullenagh, daughter of "
          "Francis Gamble, farmer. Witnesses Edward Blackmore and Joseph Thompson (irishgenealogy.ie cima-3127000)."))
    if "I262557289516" in P:
        fam("FKENJOHN1785", "I262557289516", None)
        child("FKENJOHN1785", "IKENRICHARD1843")
    r = P["IKENRALPH1870_BG"]
    r["events"] = [x for x in r["events"] if x["type"] != "BIRT"]
    r["events"].insert(0, e("BIRT", "Birth", "15 Jul 1870", [1870, 7, 15], AV,
        "Civil birth register (image read 21 Dec 2026), Carrick-on-Suir district, 1870, entry 474: Ralph, born 15 July 1870 at the Avenue; "
        "father Richard Kennington, Avenue, farmer; mother Eliza Kennington formerly Gamble; informant the mother; registered 2 September 1870 (cibi-8211432)."))
    r["events"].append(e("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], BG, "1911 census: Ralph Kennington 40, blacksmith"))
    r["events"].append(e("DEAT", "Death", "1947", [1947, 0, 0], None, "Year from the Kennington family chronology; register not yet read"))
    child("FKENRICHARD1867", "IKENRALPH1870_BG")
    person("IKENELIZABETH1876", "Elizabeth", "Kennington", "F", [
        e("BIRT", "Birth", "13 Mar 1876", [1876, 3, 13], AV, "Civil birth register: born 13 March 1876 at the Avenue; father Richard Kenington, smith; mother Eliza formerly Gamble (cibi-9192612, entry 279)"),
        e("DEAT", "Death", "1894", [1894, 0, 0], None, "Elizabeth Kennington, aged 18, Carrick-on-Suir district (cide-3964772); identification probable")])
    child("FKENRICHARD1867", "IKENELIZABETH1876")

    AVB = "Civil birth register, Piltown district, Carrick-on-Suir union (image read 21 Dec 2026): "
    for pid, g, s, dt, so, txt in [
            ("IKENSON1868", "Richard", "M", "9 Jul 1868", [1868, 7, 9], "1868, entry 180: male, no name entered, born 9 July 1868 at the Avenue; father Richard Kennington, Avenue, farmer; mother Eliza formerly Gamble. Indexed as Richard (cibi-7388389)."),
            ("IKENROBERT1871", "Robert", "M", "5 Dec 1871", [1871, 12, 5], "1871: Robert, born 5 December 1871 at the Avenue; father Richard Kennington, Avenue, farmer; mother Eliza formerly Gamble; informant Eliza Kennington, her mark, mother (cibi-10743929)."),
            ("IKENMARYANNE1873", "Mary Anne", "F", "2 Nov 1873", [1873, 11, 2], "1873, entry 465: Mary Anne, born 2 November 1873 at the Avenue; father Richard Kennedy [sic, corrected to Kennington], Avenue, smith; mother Eliza Kennington formerly Gamble (cibi-8750103, amendment cibi-10271979)."),
            ("IKENSUSAN1880", "Susan", "F", "9 Mar 1880", [1880, 3, 9], "1880: Susan, born 9 March 1880 at the Avenue; father Richard Kennington, Avenue, farmer; mother Eliza Kennington formerly Gamble; informant Eliza Kennington, mother; registered 30 April 1880 (cibi-8788460).")]:
        person(pid, g, "Kennington", s, [e("BIRT", "Birth", dt, so, AV, AVB + txt)])
        child("FKENRICHARD1867", pid)
    F["FKENRICHARD1867"]["chil"].sort(key=lambda c: P[c]["events"][0]["sort"] if P[c]["events"] else [9999])
    mj = P.get("I262553185320")
    if mj:
        for x in mj["events"]:
            if x["type"] == "BIRT":
                x["date"], x["sort"] = "1 Nov 1878", [1878, 11, 1]
                x["note"] = AVB + "1878, entry 166: Mary Jane, born 1 November 1878 at the Avenue; father Moses Kennington, Avenue; mother Jane Kennington formerly Gamble (cibi-9278301)."
    note("I262553185316", "Her maiden name Gamble is confirmed by the Piltown birth registers: Mary Jane (1 November 1878) and a cancelled 1869 entry (a son born 11 December 1869 at the Avenue, father Moses Kennington, mother Jane formerly Gamble) both name her. Eliza Gamble, who married Richard Kennington of the Avenue in 1867, was a daughter of Francis Gamble of Cullenagh, so the two Kennington wives were Cullenagh Gambles, probably cousins.")
    note("I262557103932", "His birth entry has been read: Piltown (Whitechurch) register 1867, entry 483, a son of Ralph Kennington, Corlahan, farmer, and Margaret formerly Lyndon (cibi-7704139).")
    note("IKENCATHERINE1849", "Possibly the Kate Kennington who died in the Carrick-on-Suir district in 1902 aged 54 (cide-4561709); not yet read.")
    note("IGAMBLEELIZA1845", "Searched 21 Dec 2026: no death 1868\u20131945 under Kennington, Kenington or Kinnington in Carrick-on-Suir, Waterford, Thomastown, Kilkenny, Callan, Clonmel or Dungarvan, and not found in the 1901 or 1911 census. Richard was 'married' in 1901 but she was not in his house. Her father Francis is not yet placed among the Cullenagh Gambles; a son of George Gamble (d. 1813), and so a brother of Richard Gamble (1812\u20131907), would fit, but this is unproven.")

    # Ralph the blacksmith and Maria Power
    person("IPOWERMARIA1894", "Maria", "Power", "F", [
        e("BIRT", "Birth", "abt 1894", [1894, 0, 0], None, "Aged 32 in the 1926 census")])
    fam("FKENRALPH1915", "IKENRALPH1870_BG", "IPOWERMARIA1894",
        e("MARR", "Marriage", "10 Apr 1915", [1915, 4, 10], None, "Civil marriage index: Ralph Kennington and Maria Power, Carrick-on-Suir district (cima-1709908)"))
    kids = [("IKENETHEL1915", "Ethel Jane", "F", "21 Dec 1915", [1915, 12, 21], "cibi-1328505"),
            ("IKENWILLIAM1917", "William Henry", "M", "6 Apr 1917", [1917, 4, 6], "cibi-1641720"),
            ("IKENMARGARETA1918", "Margaret Alice", "F", "9 Nov 1918", [1918, 11, 9], "cibi-1657609"),
            ("IKENEMILY1920", "Emily", "F", "31 Mar 1920", [1920, 3, 31], "cibinf-1795882"),
            ("IKENJOHN1921", "John", "M", "27 May 1921", [1921, 5, 27], "cibi-1902981")]
    for pid, g, s, dt, so, rid in kids:
        person(pid, g, "Kennington", s, [e("BIRT", "Birth", dt, so, None,
            "Civil birth index, Carrick-on-Suir district, mother's surname Power (" + rid + "); in the 1926 census at Ballyglassoon")])
        child("FKENRALPH1915", pid)
    ph = P.get("IKENPHYLLIS1926")
    if ph:
        ph["events"] = [x for x in ph["events"] if x["type"] != "BIRT"]
        ph["events"].insert(0, e("BIRT", "Birth", "6 Dec 1925", [1925, 12, 6], BG, "Civil birth index, Thomastown district, mother's surname Power (cibi-2073627); aged 0 in the 1926 census"))
        child("FKENRALPH1915", "IKENPHYLLIS1926")

    note("IKENMOSES1812", "Proven 21 Dec 2026 to be the father of Ralph Kennington, the bachelor farmer of Ballyglassoon: Ralph registered his death as \"son, present at death\". Probably \"Moses Kennington (Ralph)\" of Griffith's Valuation, so a son of Ralph Kennington (b. about 1789); that link is probable, not proven. Not the Piltown shoemaker Moses.")
    note("IKENRICHARD1843", "Son of John Kennington, blacksmith of The Avenue (d. 1865): the Fiddown gravestone to John was put up by his son Richard, and the family chronology names Richard, blacksmith and farmer at The Avenue, as the husband of Eliza Gamble. John was dead by 1867, which is why the marriage entry leaves the father's first name blank. He worked beside his cousin Ralph, the bachelor farmer, at Ballyglassoon.")
    note("IKENRICHARD1843", "Children found in the Piltown birth registers (images read 21 Dec 2026), all born at the Avenue to Richard Kennington and Eliza formerly Gamble: an unnamed son 9 July 1868 (entry 180, indexed as Richard), Ralph 15 July 1870, Robert 5 December 1871, Mary Anne 2 November 1873 (father first written 'Kennedy', corrected), Elizabeth 13 March 1876 and Susan 9 March 1880 (informant Eliza, mother).")
    note("IGAMBLEELIZA1845", "No Irish death found for her 1868\u20131925 under Kennington or Kenington. She was the informant at her son Ralph's birth in 1870. Her father Francis Gamble of Cullenagh is probably connected to the Gambles of Cullenagh already in the tree (Richard Gamble, 1812\u20131907), but this has not been checked.")
    note("IKENRALPH1870_BG", "Placed 21 Dec 2026: son of Richard Kennington, blacksmith, and Eliza Gamble. He found his father drowned in Clover Pond, Bessborough Park, in September 1910. In 1915 he married Maria Power; all six children in the 1926 census have been matched to civil birth entries.")
    LOG.append("Ballyglassoon Kenningtons placed (21 Dec 2026): Moses (d. 1894) proven father of the bachelor Ralph; Richard Kennington and Eliza Gamble (m. 1867) proven parents of Ralph the blacksmith (b. 1870), whose 1915 marriage to Maria Power and six children were added.")


def kennington_carr_deaths_21dec2026(d):
    """21 Dec 2026: three death registers read (Kate Kennington 1902, Ralph Kennington 1947, Henry Carr 1894),
    plus notes on WikiTree's Carr lead and Fr Roger Kickham. Runs once."""
    P = d["people"]
    if "IKENCATHERINE1849" not in P or any(x["type"] == "DEAT" for x in P["IKENCATHERINE1849"]["events"]):
        return
    BG = "Ballyglassoon, Fiddown, Kilkenny, Ireland"
    P["IKENCATHERINE1849"]["events"].append({"type": "DEAT", "label": "Death", "date": "25 Mar 1902", "sort": [1902, 3, 25], "place": BG,
        "note": "Civil death register (image read 21 Dec 2026), Piltown district, Carrick-on-Suir union, 1902, entry 364: Kate Kennington died 25 March 1902 at Ballyglassoon; female, spinster, 54, daughter of a farmer; chronic disease of liver, 4 years, certified; informant Margaret McGrath, present at death, Ballyglassoon; registered 4 April 1902 (irishgenealogy.ie cide-4561709)."})
    note("IKENCATHERINE1849", "Her death is the 'Kate Kennington' of Ballyglassoon, spinster, 54, a farmer's daughter, who died 25 March 1902: the same age and place as Catherine, sister of the bachelor Ralph, in the 1901 census. Identification probable.")
    r = P.get("IKENRALPH1870_BG")
    if r:
        r["events"] = [x for x in r["events"] if x["type"] != "DEAT"]
        r["events"].append({"type": "DEAT", "label": "Death", "date": "26 Nov 1947", "sort": [1947, 11, 26], "place": BG,
            "note": "Civil death register (image read 21 Dec 2026), Piltown district, Thomastown superintendent registrar's district, 1947, entry 69: Ralph Kennington died 26 November 1947 at Ballyglassoon; male, married, 78, blacksmith; senile decay, cardiac failure, certified; informant Phyllis Kennington, daughter of deceased, present at death, Ballyglassoon; registered 29 November 1947 (irishgenealogy.ie cide-2596801)."})
    h = P.get("ICARRHENRY1828")
    if h:
        h["events"] = [x for x in h["events"] if x["type"] != "DEAT"]
        h["events"].append({"type": "DEAT", "label": "Death", "date": "30 Sep 1894", "sort": [1894, 9, 30], "place": "Lisbigney, Ballinakill, Laois, Ireland",
            "note": "Civil death register (image read 21 Dec 2026), Abbeyleix district, 1894, entry 257: Henry Carr died 30 September 1894 at Lisbigney; male, married, 66, farmer; heart disease, 3 months, uncertified, no medical attendant; informant Mary Carr, widow, present at death, Lisbigney; registered 26 November 1894."})
        note("ICARRHENRY1828", "Origin lead (21 Dec 2026): WikiTree (Carr-17143, Carr-17144, Warren-22051, profile manager D Sparrow) gives Henry's birthplace as Scotland and Mary Warren's as England, and lists possible Scottish births of a Henry Carr in 1824 and 1827 on FamilySearch. No source is given for either birthplace, and his death entry does not name one (Irish death registers never do). Not adopted; to check: the FamilySearch candidates, a Scottish Presbyterian or Church of Scotland link at Abbeyleix, and Rebecca Carr, a witness at his 1855 marriage. WikiTree also suggests further children: James (1872, Dublin \u2013 1905, Abbeyleix), Evelyn Alice (married 1884) and Annie Maria.")

    if h:
        note("ICARRHENRY1828", "Marriage register read 21 Dec 2026 (Abbeyleix, 1855, entry 45): married 6 December 1855 in Abbeyleix parish church by licence; Henry Carr, full age, bachelor, steward, of Aghaboe, son of Henry Carr, farmer; Mary Warren, full age, spinster, of Lisbigney, Abbeyleix, daughter of William Warren, farmer; witnesses F. J. Carter and Rebecca Carr. A steward at Aghaboe was most likely employed at Aghaboe House.")
        note("ICARRHENRY1828", "Scottish baptisms checked on FamilySearch, 21 Dec 2026. The two candidates WikiTree offers are ruled out because the 1855 marriage names his father as Henry: Henry Carr, born 15 July 1827 at Hamilton, Lanarkshire, son of Hugh Carr and Magdalan Liddle (1:1:CMWZ-1X2M), and Henry Carr, born 14 December 1823 at Dumfries, son of James Carr and Emily McCaig (1:1:XT1B-WH1). The third (1:1:XY9B-1P8) cannot be displayed on this account. No Henry Carr baptised in Scotland 1818\u20131834 to a father Henry is indexed. The only near matches are spelled Kerr: Penicuik and Newlands 1825 (Henry Kerr and Margaret Paterson) and Aberdeen 1822 (Henry Kerr and Mary Johnston). Nothing links either to Laois. No Scottish Rebecca Carr or Kerr with a father Henry was found either. Searching for a middle initial T found no Irish match. A Scottish origin remains unproven.")
    if "ICARRJOHNT1865" in P:
        note("ICARRJOHNT1865", "WikiTree (Carr-17144) says he married Catherine Susannah Johnstone at Belfast about 1889, was in Tasmania before 1903, and died in 1935, and that his sons Frederic Ambrose and Warren Henry Carr both became clergy, one in New South Wales and the other in NSW and then Tasmania. Unsourced there apart from his birth; not yet checked.")
    if "I262557482027" in P:
        note("I262557482027", "A separate man, or a possible correction: Mark Humphrys' Kickham pages describe a Fr Roger Kickham, born about 1807, who matriculated at Maynooth on 25 August 1827, was ordained on 24 May 1834, taught at Castleknock College from its opening in 1835 and was one of the founding Irish Vincentians (C.M.). He was in Cork city in 1855\u201356, when he and other clergy leased the Mansion House on Henry Street that became the Mercy Hospital. His parents are not given. This tree's Roger, son of Charles of Mullinahone, is given as born 1795 and dead in 1842, neither date sourced; if those dates are wrong he could be the priest. https://humphrysfamilytree.com/Kickham/fr.roger.html")
    LOG.append("Death registers read 21 Dec 2026: Kate (Catherine) Kennington 1902, Ralph Kennington the blacksmith 1947 (informant his daughter Phyllis), Henry Carr 1894. WikiTree's Scottish origin for Henry Carr noted as an unsourced lead; Fr Roger Kickham (Vincentian, b. c.1807) noted.")


def carr_aghaboe_21dec2026(d):
    """21 Dec 2026: Carr registers read at Abbeyleix (Evelyn Alice's 1884 marriage, George Andrew's 1889 marriage)
    and the Aghaboe and Griffith's leads on Henry Carr's origin. Runs once."""
    P, F = d["people"], d["families"]
    if "ICARREVELYN" in P or "FCARR1855" not in F:
        return
    P["ICARREVELYN"] = {"id": "ICARREVELYN", "given": "Evelyn Alice", "surname": "Carr", "sex": "F", "famc": [], "fams": [],
        "events": [], "media": [], "aka": [], "cites": []}
    F["FCARR1855"]["chil"].append("ICARREVELYN"); P["ICARREVELYN"]["famc"].append("FCARR1855")
    P["IASHEJOHNR"] = {"id": "IASHEJOHNR", "given": "John Richard", "surname": "Ashe", "sex": "M", "famc": [], "fams": ["FASHE1884"],
        "events": [{"type": "OCCU", "label": "Occupation", "date": "1884", "sort": [1884, 0, 0], "note": "Farmer; son of Thomas Ashe, gardener"}],
        "media": [], "aka": [], "cites": []}
    P["ICARREVELYN"]["fams"].append("FASHE1884")
    F["FASHE1884"] = {"id": "FASHE1884", "husb": "IASHEJOHNR", "wife": "ICARREVELYN", "chil": [], "events": [{"type": "MARR", "label": "Marriage",
        "date": "10 Jul 1884", "sort": [1884, 7, 10], "place": "Abbeyleix, Laois, Ireland",
        "note": "Civil marriage register (image read 21 Dec 2026), Abbeyleix, 1884, entry 30: married 10 July 1884 in the parish church of Abbeyleix, Church of Ireland, by licence; John Richard Ashe, full age, bachelor, farmer, of Milltown, Mallow(?), son of Thomas Ashe, gardener; Evelyn Alice Carr, full age, spinster, of Abbeyleix, daughter of Henry Carr, farmer; witnesses Henry Carr and Charles Ashe (irishgenealogy.ie cima-2293793)."}]}
    g = P["ICARRGEORGE1868"]
    g["given"] = "George Andrew"
    P["IJOHNSTONEHENRIETTA"] = {"id": "IJOHNSTONEHENRIETTA", "given": "Henrietta R.", "surname": "Johnstone", "sex": "F", "famc": [], "fams": ["FCARRGEORGE1889"],
        "events": [{"type": "OCCU", "label": "Occupation", "date": "1889", "sort": [1889, 0, 0], "place": "Ballinakill, Laois, Ireland", "note": "Organist, of Ballinakill; daughter of John Johnstone, agent. Born in Dublin about 1868 (1901 census)"}],
        "media": [], "aka": [], "cites": []}
    g["fams"].append("FCARRGEORGE1889")
    F["FCARRGEORGE1889"] = {"id": "FCARRGEORGE1889", "husb": "ICARRGEORGE1868", "wife": "IJOHNSTONEHENRIETTA", "chil": [], "events": [{"type": "MARR", "label": "Marriage",
        "date": "24 Jun 1889", "sort": [1889, 6, 24], "place": "All Saints Church, Ballinakill, Laois, Ireland",
        "note": "Civil marriage register (image read 21 Dec 2026), Abbeyleix district, 1889, entry 21: married 24 June 1889 at All Saints, Ballinakill, parish of Dysartgalen, Church of Ireland, by licence; George Andrew Carr, full age, bachelor, steward, of Lisbigney, son of Henry Carr, farmer; Henrietta Johnstone, full age, spinster, organist, of Ballinakill, daughter of John Johnstone, agent; witnesses Catherine S. Johnstone and Jno. T. Carr (irishgenealogy.ie cima-2156102)."}]}
    note("ICARRJOHNT1865", "Witness, as 'Jno. T. Carr', at his brother George Andrew's wedding to Henrietta Johnstone in 1889, beside Catherine S. Johnstone. That fits WikiTree's statement that he married a Catherine Susannah Johnstone about 1889; she was probably Henrietta's sister.")
    note("ICARREVELYN", "Placed as a daughter of Henry Carr and Mary Warren: her 1884 marriage names her father as Henry Carr, farmer, of Abbeyleix, and he was a witness. Her birth was before civil registration (1864), so it is not yet confirmed. WikiTree suggested her as a possible daughter.")
    note("ICARRHENRY1828", "Local leads on his origin, 21 Dec 2026. (1) The Carrs were an established Church of Ireland gentry and clerical family at Aghaboe, where Henry was a steward in 1855: Thomas Carr was vicar of Aghaboe in 1744; Aghaboe House was the seat of 'Rev. Dr Carr' in 1777; Thomas Carr held 593 acres around Aghaboe in 1797; Rev. Thomas Carpenter Carr of Aghaboe married Frances Susanna Mongan in 1812; a George Carr is named at Aghaboe in 1841; and in Griffith's Valuation (Queen's County, about 1850) Thomas Carr was still lessor of the Keelough and Farraneglish glebe lands in Aghaboe (laoishouses.wordpress.com, 'More Minor than Major'). (2) Griffith's also lists a Henry Carr occupying land at Ballyroan, parish of Ballyroan, barony of Cullenagh, leased from Wm. N. Guinness, a few miles from Abbeyleix. That Henry is a candidate for the father, 'Henry Carr, farmer', named in the 1855 marriage. Neither link is proven, but together they point to an Irish Carr family in Queen's County rather than a Scottish one. Ruled out: Henry Kerr, who died at Abbeyleix on 23 December 1881 aged 74 (no occupation; informant Mary Kate Kerr); John Carr, a labourer who died in Abbeyleix workhouse in 1878; and Maudlin Carr, a foundling who died in 1872.")
    LOG.append("Carr family (21 Dec 2026): Evelyn Alice Carr (m. John Richard Ashe 1884) and George Andrew Carr's marriage to Henrietta Johnstone (1889) added from registers; Aghaboe Carrs and Griffith's Henry Carr of Ballyroan noted as leads on Henry Carr's origin.")


def hints_review_21dec2026(d):
    """21 Dec 2026: Ancestry record hints for John's direct ancestors (generations 2 to 4) reviewed.
    Matching records were accepted on Ancestry as citations; new details are added here. Runs once."""
    P = d["people"]
    c = P.get("I262552053080")
    if not c or any(e.get("place") == "Mount Jerome Crematorium, Dublin, Ireland" for e in c["events"]):
        return
    c["events"].append({"type": "CREM", "label": "Cremation", "date": "Jun 2001", "sort": [2001, 6, 0], "place": "Mount Jerome Crematorium, Dublin, Ireland",
        "note": "Irish Independent obituaries index (Ancestry): Catherine Kickham McCarthy, of Mount Merrion, Co. Dublin, wife of Robert; cremated at Mount Jerome."})
    c["events"].append({"type": "RESI", "label": "Residence", "date": "2001", "sort": [2001, 0, 0], "place": "Mount Merrion, Dublin, Ireland",
        "note": "Irish Independent obituaries index (Ancestry), 2001."})
    note("I262552727468", "Find a Grave (Ancestry index) gives her death as 30 April 1930, buried at Turkstown; the tree has 2 May 1930, the date of her burial in Jim Kennington's register notes. The civil index puts the death in the June quarter of 1930 (Thomastown district). The register entry would settle the day.")
    note("I262552326857", "Her marriage to Maurice Fitzgerald is dated 22 February 1870 in the Catholic parish register (Ancestry, Ireland Catholic Parish Registers) and 23 February 1870 in the tree. In the 1851 Co. Cork census collection she is Catherine Byrnes, about 5, at Graig, with her parents Eugene and Bridget Byrnes, which agrees with the tree's parents.")
    note("I262552053082", "Ancestry hints for a Reginald McCarthy at Burslem (1911 England census) and a Gerald McCarthy at Garrane More, Grean (1901 census, parents Patrick and Hanaria) were checked and ignored: neither fits his Kilfinane birth or his parents.")
    note("I262557081310", "The 1911 census hint for 'Ralph Kennington, 72, Ballyglassoon' belongs to his cousin the bachelor Ralph (c.1840\u20131917); this Ralph died in 1905. Ignored on Ancestry.")
    LOG.append("Ancestry record hints reviewed for John's direct ancestors (generations 2\u20134), 21 Dec 2026: matching records accepted as citations only; wrong-person hints ignored; new details added for Catherine Kickham (cremation, Mount Merrion).")


def josias_chancery_21dec2026(d):
    """21 Dec 2026: Irish Chancery bill book entry naming Josias Kennington (1697/8). Runs once."""
    if "I262558356155" not in d["people"] or any("Chancery" in n for n in NOTES.get("I262558356155", [])):
        return
    note("I262558356155", "Probably this Josias: a 'Josias Kennington' is one of about 60 defendants in a bill in the Irish Court of Chancery entered 18 February 1697 (1697/8). The plaintiff was Thomas Phillips, Esq.; the first defendants named are Elizabeth, Countess Dowager of Anglesey, William, Lord Viscount Charlemont, and Robert Pooley, Esq., followed by a long list of what look like tenants or occupiers. Answers were filed by several defendants in 1699\u20131700. The bill book does not say which lands were in dispute; the bill itself (National Archives of Ireland, Chancery bills) would. Source: Chancery Bill Books, NAI, via Ancestry, Ireland Court of Chancery Records 1633\u20131851, image 61 of 911 (pages 145\u2013146).")
    LOG.append("Josias Kennington found as a defendant in a 1697/8 Chancery bill (Thomas Phillips v. the Countess Dowager of Anglesey and others), 21 Dec 2026.")


def thomas_gamble_nsw_21dec2026(d):
    """21 Dec 2026: Thomas Gamble (b. 1844, son of Richard Gamble of Cullenagh) traced to New South Wales from
    Ancestry record hints (marriage index, newspaper notice, death index, Find a Grave, birth index, WWI record). Runs once."""
    P, F = d["people"], d["families"]
    t = P.get("IGAMBLETHOMAS1844")
    if not t or "IWEBSTERMATILDA" in P:
        return
    NSW = "New South Wales, Australia"
    for x in t["events"]:
        if x["type"] == "DEAT":
            x["place"] = "Campbelltown, New South Wales, Australia"
            x["note"] = (x.get("note") or "") + " Australian death index: Thomas Gamble, 1923, Campbelltown, New South Wales, father Richard, mother Kathleen [sic, for Catherine]. Find a Grave: born 1844, Ireland; died 17 August 1923, City of Campbelltown; buried St Peter's Anglican Church cemetery, Campbelltown."
    t["events"].append({"type": "BURI", "label": "Burial", "date": "Aug 1923", "sort": [1923, 8, 0], "place": "St Peter's Anglican Church Cemetery, Campbelltown, New South Wales, Australia", "note": "Find a Grave memorial 182473261 (via Ancestry index)"})
    t["events"].append({"type": "EMIG", "label": "Emigration", "date": "Sep 1872", "sort": [1872, 9, 0], "place": "Melbourne, Victoria, Australia", "note": "PROBABLE: Victoria passenger lists, a Thomas Gamble, about 28 (born about 1844), sailed from Liverpool and arrived at Melbourne in September 1872. Not confirmed as him."})
    P["IWEBSTERMATILDA"] = {"id": "IWEBSTERMATILDA", "given": "Matilda Emily", "surname": "Webster", "sex": "F", "famc": [], "fams": ["FGAMBLETHOMAS1884"], "events": [], "media": [], "aka": [], "cites": []}
    t["fams"].append("FGAMBLETHOMAS1884")
    F["FGAMBLETHOMAS1884"] = {"id": "FGAMBLETHOMAS1884", "husb": "IGAMBLETHOMAS1844", "wife": "IWEBSTERMATILDA", "chil": [], "events": [{"type": "MARR", "label": "Marriage", "date": "24 Mar 1884", "sort": [1884, 3, 24], "place": "Liverpool, New South Wales, Australia",
        "note": "NSW marriage index 1884 (Liverpool district): Thomas Gamble and Matilda E. Webster. Newspaper marriage notice (Australian newspaper vital notices index): Thomas, son of Mr R. Gamble of Kilmeaden, Co. Waterford, Ireland, married Matilda Emily Webster on 24 March 1884."}]}
    for pid, g, txt in [("IGAMBLENORMAN", "Norman John Webster", "Named as the son of Thomas Gamble in Australian World War I service records."),
                        ("IGAMBLERICHARDM", "Richard Minto", "Named as the son of Thomas Gamble and Emma Matilda [sic] Webster Gamble in the Sydney Anglican parish registers."),
                        ("IGAMBLEROY", "Roy L.", "NSW birth index: Roy L. Gamble, son of Thomas and Matilda E. Gamble. A family tree on Ancestry gives his name as Roy Linwood.")]:
        P[pid] = {"id": pid, "given": g, "surname": "Gamble", "sex": "M", "famc": ["FGAMBLETHOMAS1884"], "fams": [], "events": [], "media": [], "aka": [], "cites": []}
        F["FGAMBLETHOMAS1884"]["chil"].append(pid)
        note(pid, txt)
    for pid, evs in [("IGAMBLERICHARDM", [("BIRT", "Birth", "1885", [1885, 0, 0], None, "Year from the Sydney Anglican register entry on Ancestry")]),
                     ("IGAMBLEROY", [("BIRT", "Birth", "1890", [1890, 0, 0], None, "NSW birth index, 1890")]),
                     ("IGAMBLENORMAN", [("BIRT", "Birth", "1892", [1892, 0, 0], "Campbelltown, New South Wales, Australia", "Find a Grave index"),
                                        ("DEAT", "Death", "21 Nov 1960", [1960, 11, 21], None, "Find a Grave index"),
                                        ("BURI", "Burial", "1960", [1960, 0, 0], "North Ryde, New South Wales, Australia", "Find a Grave index")])]:
        for t, lab, dt, so, pl, n in evs:
            e = {"type": t, "label": lab, "date": dt, "sort": so, "note": n}
            if pl: e["place"] = pl
            P[pid]["events"].append(e)
    note("IGAMBLETHOMAS1844", "Emigrated to Australia (probably arriving at Melbourne in 1872) and settled in New South Wales. He married Matilda Emily Webster in 1884 \u2014 the newspaper notice names him as the son of Mr R. Gamble of Kilmeaden, Co. Waterford, which ties him to this family \u2014 and died at Campbelltown in 1923. Found through Ancestry record hints, 21 Dec 2026.")
    LOG.append("Thomas Gamble (1844\u20131923) traced to New South Wales: marriage to Matilda Emily Webster (1884), three sons, death and burial at Campbelltown (21 Dec 2026).")


HINTS_SIBLINGS_22DEC = [
 [
  "I262552053397",
  "BURI",
  "Jan 1918",
  "Rouen, Seine-Maritime, France",
  "Find a Grave (Ancestry index): Pvt Albert Edward Carr, buried at Rouen. WWI pension ledger names his mother as Sarah Carr; Soldiers Died in the Great War: born and resident Kilmoganny, died 19 Jan 1918, France and Flanders. Find a Grave gives his birth as 17 March 1896 (the tree has 17 May)."
 ],
 [
  "I262552326770",
  "RESI",
  "18 Apr 1926",
  "Barnadown, Kilkenny, Ireland",
  "1926 census (Ancestry index): James Carr, about 31, at Barnadown, with his wife Teresa and a son William."
 ],
 [
  "I262552054146",
  "MARR",
  "Jun 1936",
  "Dublin South, Ireland",
  "Civil marriage index: John Laurence Kickham, June quarter 1936, Dublin South district. Spouse not named in the index."
 ],
 [
  "I262552054149",
  "RESI",
  "18 Apr 1926",
  "St Mary's Terrace (Marlborough Terrace), Wicklow, Ireland",
  "1926 census (Ancestry index): Rosemarie Kickham, about 13, born Cork, at St Mary's Terrace, Wicklow, away from the family home in Enniscorthy (probably at school)."
 ],
 [
  "I262552326992",
  "RESI",
  "18 Apr 1926",
  "Curragh Camp, Kildare, Ireland",
  "1926 census (Ancestry index): John Maurice McCarthy, about 29, at the Curragh Camp."
 ],
 [
  "I262552337659",
  "NOTE",
  None,
  None,
  "US records via Ancestry hints (22 Dec 2026): Thomas Patrick McCarthy, born 10 August 1905 in Limerick (Social Security Death Index and his 1940 WWII draft card); in Kings County, New York, in 1950; married Christine M. Rogers (Social Security claims index, which names a son Anthony); died June 1968, living at Hempstead/Levittown, Nassau County, Long Island (death record gives 13 June 1968). A man of the name in the 1930 census of Manhattan, who had come to the US in 1926, is someone else: ours was at Mortlestown on census night 1926, played for Limerick until 1938, and sailed from Cobh on 30 July 1938."
 ],
 [
  "I262552335783",
  "NOTE",
  None,
  None,
  "Lead from Ancestry hints (22 Dec 2026, not yet checked): an Irish birth index entry for a Thomas P. K. Barry whose mother's surname was MacCarthy, and a marriage of a Catherine Barry in the Kilmallock district in December quarter 1926, suggest Kathleen may have married a Barry. Needs the register entries."
 ]
]

def hints_siblings_22dec2026(d):
    """22 Dec 2026: details from Ancestry record hints for siblings of John's direct ancestors. Runs once."""
    P = d["people"]
    if any(e.get("src") == "hints_sib_22dec" for e in P.get("I262552053397", {}).get("events", [])):
        return
    LAB = {"BURI": "Burial", "RESI": "Residence", "MARR": "Marriage"}
    for pid, typ, date, place, txt in HINTS_SIBLINGS_22DEC:
        p = P.get(pid)
        if not p:
            continue
        if typ == "NOTE":
            note(pid, txt)
            continue
        y = int(date[-4:]) if date and date[-4:].isdigit() else 0
        p["events"].append({"type": typ, "label": LAB[typ], "date": date, "sort": [y, 0, 0], "place": place, "note": txt, "src": "hints_sib_22dec"})
    LOG.append("Ancestry record hints for siblings of John's direct ancestors (22 Dec 2026): new burials, residences, a marriage and notes added.")


HINTS_HINTS_SIB2 = [['I262553183441', 'BURI', '8 Jun 1987', 'Deansgrange Burial Ground, Dublin, Ireland', 'Ireland Cemetery Collection and Find a Grave (Ancestry indexes): Maurice McCarthy, died 4 June 1987, buried Deansgrange, 8 June 1987; Find a Grave names his wife as Rita. The 1922 National Army census lists him at Strand Barracks, Limerick, born about 1903, next of kin his mother Mrs N. McCarthy, Kilfinnane.'], ['I262557654412', 'MARR', 'Mar 1949', 'Kilkenny, Ireland', 'Civil marriage index: Moses Kennington, March quarter 1949, Kilkenny district. Spouse not named in the index.'], ['I262553955276', 'MARR', 'Mar 1878', 'Callan, Kilkenny, Ireland', "Civil marriage index: Anna Maria Daniel, March quarter 1878, Callan district. The 1901, 1911 and 1926 censuses show her as Annie M. Walsh, wife of William Walsh, at Mount Oliver, Rathsaran, Queen's County; a daughter Maryanne's baptism and a US Social Security claim for a daughter Henrietta Walsh name her and William as parents."], ['I262553955280', 'MARR', 'Sep 1889', 'Dublin North, Ireland', 'Civil marriage index: Abraham Daniel, September quarter 1889, Dublin North district (his wife was Melinda). Gravestone index: died 17 Dec 1945, buried Taney (Dundrum).'], ['I262557103919', 'DEAT', '6 Feb 1959', 'County Kilkenny, Ireland', 'Find a Grave (Ancestry index): Elizabeth Daniels, died 6 February 1959, buried Piltown; the memorial links Richard Daniels, Louise Mary and Rose Daniels. Not yet checked against the civil register.'], ['I262557103919', 'BURI', 'Feb 1959', 'Piltown, Kilkenny, Ireland', 'Find a Grave (Ancestry index).'], ['I262557103922', 'IMMI', 'Jun 1902', 'Boston, Massachusetts, USA', 'Massachusetts arriving passenger lists: Ralph Kennington, about 22, of Piltown, sailed from Queenstown and arrived at Boston in June 1902.'], ['I262557103918', 'NOTE', None, None, 'US records naming him and his wife Hannah Power as parents (Ancestry hints, 22 Dec 2026): a Social Security claims entry for a daughter Margaret (married name beginning McN-), and an Oregon state death record for their son Ralph Kennington. So at least two of their children went to the United States. Not yet followed up.'], ['I262557103920', 'NOTE', None, None, 'Lead (Ancestry hint, 22 Dec 2026): a marriage of an Ellen Kennington in the Carrick-on-Suir district in December quarter 1919. She was at Blackbog in 1926, so this may be her marriage; but her niece Ellen (b. about 1910) was too young, and other Ellen Kenningtons should be ruled out first.'], ['I262553185317', 'NOTE', None, None, "Baptism (Ancestry 'Ireland, Select Births and Baptisms'): Richard Kennington, born 11 December 1869, Piltown. This is the birth recorded in the cancelled 1869 civil entry (a son born 11 Dec 1869 at the Avenue to Moses Kennington and Jane formerly Gamble)."]]

def hints_siblings2_22dec2026(d):
    """Details from Ancestry record hints (hints_sib2). Runs once."""
    P = d["people"]
    if any(e.get("src") == "hints_sib2" for p in P.values() for e in p["events"]) or any("hints_sib2" in n for n in NOTES.get("_done", [])):
        return
    LAB = {"BURI": "Burial", "RESI": "Residence", "MARR": "Marriage", "DEAT": "Death", "IMMI": "Immigration", "BIRT": "Birth"}
    for pid, typ, date, place, txt in HINTS_HINTS_SIB2:
        p = P.get(pid)
        if not p:
            continue
        if typ == "NOTE":
            note(pid, txt)
            continue
        y = int(date[-4:]) if date and date[-4:].isdigit() else 0
        e = {"type": typ, "label": LAB[typ], "date": date, "sort": [y, 0, 0], "note": txt, "src": "hints_sib2"}
        if place: e["place"] = place
        p["events"].append(e)
    NOTES.setdefault("_done", []).append("hints_sib2")
    LOG.append("Ancestry record hints for siblings of John's direct ancestors (hints_sib2): details and notes added.")


HINTS_HINTS_SIB3 = [['I262553185315', 'NOTE', None, None, 'Married John Newman on 4 March 1854 at Fiddown; the entry names her father as Moses Kennington (Ancestry, Ireland Select Marriages). John Newman added as her husband, 22 Dec 2026.'], ['I262553311262', 'MARR', '22 Oct 1865', 'Kilworth, Cork, Ireland', 'Married Timothy Barry (Ancestry, Ireland Select Marriages: Hannah Byrne, father Eugene Byrne, 22 Oct 1865, Kilworth). Baptisms of children Edmund and Eugene Barry name Timothy Barry and Hannah/Johanna Byrne; a son Richard B. Barry died in Missouri (death certificate names his parents). In 1911 she was Hannah Barry, about 70, at Ballylegan, Glanworth West, Co. Cork.'], ['I262553312187', 'MARR', 'Mar 1878', 'Limerick, Ireland', 'Civil marriage index, March quarter 1878, Limerick district; a baptism of their daughter Maria Teresa names his wife as Mary Anne Riordan. Baptised 20 Dec 1846 (Catholic register).'], ['I262553312188', 'NOTE', None, None, 'Became a doctor in London (Ancestry hints, 22 Dec 2026): in the UK Medical Registers at 108 Milkwood Road, Brixton, in 1877; married in the July quarter of 1876 (St George district); listed in directories from 1878 and on the Surrey electoral register in 1906; there are records of a divorce case (England and Wales Civil Divorce Records, 1858–1918) and a probate entry. Died 7 May 1926 at Beddington, Surrey. The divorce file and the marriage entry have not yet been read.']]

def hints_siblings3_22dec2026(d):
    """Details from Ancestry record hints (hints_sib3). Runs once."""
    P = d["people"]
    if any(e.get("src") == "hints_sib3" for p in P.values() for e in p["events"]) or any("hints_sib3" in n for n in NOTES.get("_done", [])):
        return
    LAB = {"BURI": "Burial", "RESI": "Residence", "MARR": "Marriage", "DEAT": "Death", "IMMI": "Immigration", "BIRT": "Birth"}
    for pid, typ, date, place, txt in HINTS_HINTS_SIB3:
        p = P.get(pid)
        if not p:
            continue
        if typ == "NOTE":
            note(pid, txt)
            continue
        y = int(date[-4:]) if date and date[-4:].isdigit() else 0
        e = {"type": typ, "label": LAB[typ], "date": date, "sort": [y, 0, 0], "note": txt, "src": "hints_sib3"}
        if place: e["place"] = place
        p["events"].append(e)
    NOTES.setdefault("_done", []).append("hints_sib3")
    LOG.append("Ancestry record hints for siblings of John's direct ancestors (hints_sib3): details and notes added.")


def newman_22dec2026(d):
    """Mary Kennington (b. 1833) married John Newman, 1854. Runs once."""
    P, F = d["people"], d["families"]
    if "INEWMANJOHN" in P or "I262553185315" not in P:
        return
    P["INEWMANJOHN"] = {"id": "INEWMANJOHN", "given": "John", "surname": "Newman", "sex": "M", "famc": [], "fams": ["FNEWMAN1854"], "events": [], "media": [], "aka": [], "cites": []}
    F["FNEWMAN1854"] = {"id": "FNEWMAN1854", "husb": "INEWMANJOHN", "wife": "I262553185315", "chil": [], "events": [{"type": "MARR", "label": "Marriage", "date": "4 Mar 1854", "sort": [1854, 3, 4], "place": "Fiddown, Kilkenny, Ireland", "note": "Ireland, Select Marriages (Ancestry): Mary Kennington, father Moses Kennington, and John Newman."}]}
    P["I262553185315"]["fams"].append("FNEWMAN1854")


HINTS_HINTS_SIB4 = [['I262553312189', 'MARR', 'Dec 1882', 'Dublin, Ireland', "Civil marriage index (Ailey Mary Fitzgerald, December quarter 1882, Dublin South) and a newspaper marriage notice: married Michael D'Alton. In 1911 she was Ailey Dalton at Garranekeagh, Ballymacshaneboy, Co. Limerick; Find a Grave: Helen Mary D'Alton, died 17 May 1948, Bansha, Co. Tipperary."], ['I262553312193', 'MARR', '27 Nov 1867', 'Kilmallock, Limerick, Ireland', 'Ireland Select Marriages (Elizabeth Fitzgerald, 27 Nov 1867, Co. Limerick) and the civil index (1867, Kilmallock). By 1901 she was Eliza Hurley; in 1911 Eliza Ann Hurley, about 75, married in 1869 [sic].'], ['I262553312191', 'NOTE', None, None, "He was a priest: 'Robt Canon Fitzgerald' in the Irish dog licence registers (Co. Clare). Will calendar: Robert Fitzgerald, died 26 March 1912, Co. Clare."], ['I262553312194', 'MARR', '1871', 'Dublin South, Ireland', "Civil marriage index (Grace Agnes Fitzgerald, 1871, Dublin South) and a newspaper marriage notice: married Richard Pearson; a child Richard's baptism names them. Death index: Grace Pearson, September quarter 1900, Ennis."], ['I262553312202', 'NOTE', None, None, 'Leads from Ancestry hints (22 Dec 2026, not yet checked): a Catholic marriage of an Edward Fitzgerald on 11 June 1872, and a baptism naming Edward Fitzgerald and Mary Joseph Molony as parents.'], ['I262553312195', 'NOTE', None, None, 'Ancestry hints (22 Dec 2026) offer conflicting marriages for her (a Mary Browne at Clare town in 1901 and 1911, a Mary Malone married at Ennis in 1871, a Mary Fitzgerald married to William Henry Molkey); none is confirmed. Her baptism on 21 April 1845 was accepted.']]

def hints_siblings4_22dec2026(d):
    """Details from Ancestry record hints (hints_sib4). Runs once."""
    P = d["people"]
    if any(e.get("src") == "hints_sib4" for p in P.values() for e in p["events"]) or any("hints_sib4" in n for n in NOTES.get("_done", [])):
        return
    LAB = {"BURI": "Burial", "RESI": "Residence", "MARR": "Marriage", "DEAT": "Death", "IMMI": "Immigration", "BIRT": "Birth"}
    for pid, typ, date, place, txt in HINTS_HINTS_SIB4:
        p = P.get(pid)
        if not p:
            continue
        if typ == "NOTE":
            note(pid, txt)
            continue
        y = int(date[-4:]) if date and date[-4:].isdigit() else 0
        e = {"type": typ, "label": LAB[typ], "date": date, "sort": [y, 0, 0], "note": txt, "src": "hints_sib4"}
        if place: e["place"] = place
        p["events"].append(e)
    NOTES.setdefault("_done", []).append("hints_sib4")
    LOG.append("Ancestry record hints for siblings of John's direct ancestors (hints_sib4): details and notes added.")


HINTS_S5 = [['I262557481482', 'MARR', '11 Feb 1868', 'Ireland', "Catholic parish register and Ireland Select Marriages (Ancestry): Bridget Kickham married Thomas Britt on 11 February 1868; a son Laurence Britt's baptism names them. Possible later records (not confirmed): a Bridget Britt married in the Thurles district in 1877, and a Bridget Britt, about 49, died in the Callan district in March quarter 1888."], ['I262557481484', 'MARR', '29 Oct 1866', 'Tullahaught, Kilkenny, Ireland', "Ireland Select Marriages and the civil index (1866, Carrick-on-Suir): William Kickham married Catherine Kelly on 29 October 1866 at Tullahaught; a daughter Johanna's baptism names them. Death index: William Kickham, September quarter 1881, Carrick-on-Suir."], ['I262558570926', 'NOTE', None, None, "Ancestry's Ireland Select Marriages gives her marriage as 23 July 1863 at Kilmeadan (the tree has 25 July). Baptisms of her children (e.g. Francis) name her husband as John Thomson, while the tree has Joseph Thompson; the marriage register would settle both."], ['I262558740405', 'NOTE', None, None, 'Ancestry records accepted 22 Dec 2026: the 1911 and 1926 censuses at Cullenagh, a civil marriage index entry (December quarter 1909, Waterford district), the death index (December quarter 1946, Waterford), a Find a Grave burial at Kilmeadan, and an England and Wales probate calendar entry.'], ['I262555174523', 'NOTE', None, None, "Ancestry records accepted 22 Dec 2026: a Catholic parish baptism naming his wife Mary Power and son John; civil marriage index 1858; Ireland Select Marriages 26 June 1866; death index March quarter 1905. Not yet confirmed: a Griffith's Valuation entry at Barnacole, and a Select Births entry naming Elizabeth Egan as mother."], ['I262555174524', 'NOTE', None, None, 'Ancestry records accepted 22 Dec 2026: married Mary McCullagh 1 February 1859 at Ballinamara; 1901 census; wills calendar; civil death index.']]

def hints_siblings5_22dec2026(d):
    """Details from Ancestry record hints (s5). Runs once."""
    P = d["people"]
    if any(e.get("src") == "s5" for p in P.values() for e in p["events"]) or any("s5" in n for n in NOTES.get("_done", [])):
        return
    LAB = {"BURI": "Burial", "RESI": "Residence", "MARR": "Marriage", "DEAT": "Death", "IMMI": "Immigration", "BIRT": "Birth"}
    for pid, typ, date, place, txt in HINTS_S5:
        p = P.get(pid)
        if not p:
            continue
        if typ == "NOTE":
            note(pid, txt)
            continue
        y = int(date[-4:]) if date and date[-4:].isdigit() else 0
        e = {"type": typ, "label": LAB[typ], "date": date, "sort": [y, 0, 0], "note": txt, "src": "s5"}
        if place: e["place"] = place
        p["events"].append(e)
    NOTES.setdefault("_done", []).append("s5")
    LOG.append("Ancestry record hints for siblings of John's direct ancestors (s5): details and notes added.")


def kennington_worcester_22dec2026(d):
    """Henry Kennington's family: his son Moses emigrated to Massachusetts. Also Mary Kennington m. Doherty 1848,
    John Kickham in California, John Acheson's marriage. Runs once."""
    P, F = d["people"], d["families"]
    if "IKENMOSES1814" in P or "I262557289522" not in P:
        return
    LAB = {"BIRT": "Birth", "BAPM": "Baptism", "MARR": "Marriage", "DEAT": "Death", "RESI": "Residence", "BURI": "Burial"}

    def ev(typ, date, sort, place=None, note_=None):
        e = {"type": typ, "label": LAB[typ], "sort": sort}
        if date: e["date"] = date
        if place: e["place"] = place
        if note_: e["note"] = note_
        return e

    def person(pid, given, surname, sex, events):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [], "events": events, "media": [], "aka": [], "cites": []}

    def family(fid, husb, wife, chil, events):
        F[fid] = {"id": fid, "husb": husb, "wife": wife, "chil": chil, "events": events}
        for x in (husb, wife):
            if x: P[x]["fams"].append(fid)
        for c in chil: P[c]["famc"].append(fid)

    WOR = "Worcester, Massachusetts, USA"
    FID = "Fiddown, Kilkenny, Ireland"
    henry = P["I262557289522"]
    henry["events"] = [e for e in henry["events"] if e["type"] != "DEAT"]
    person("ILINDONMARGARET1810", "Margaret", "Lindon", "F", [])
    person("IKENMOSES1814", "Moses", "Kennington", "M", [
        ev("BIRT", "abt 1814", [1814, 0, 0], "Ireland", "Aged 30 at his marriage in 1847, 41 in 1855, 53 in 1865 and 52 at his death in January 1866"),
        ev("RESI", "1855", [1855, 0, 0], "Hopkinton, Middlesex, Massachusetts, USA", "Massachusetts state census: Moses 41, Mary 38, Margaret 4, James 1"),
        ev("RESI", "1865", [1865, 0, 0], WOR, "Massachusetts state census, Ward 6: Moses 53, Mary 50, Margaret 14, James 11"),
        ev("DEAT", "11 Jan 1866", [1866, 1, 11], WOR, "Worcester death register for 1866, no. 9 (image read 22 Dec 2026): Moses Kennington, male, married, 52, consumption, shoemaker, born in Ireland, parents Henry and Margaret, both born in Ireland"),
        ev("BURI", None, [1866, 0, 0], "Hope Cemetery, " + WOR, "Find a Grave memorial 227396171")])
    person("IEGANMARY1817", "Mary", "Egan", "F", [
        ev("BIRT", "abt 1817", [1817, 0, 0], "Ireland", "Aged 26 at her marriage in 1847 but 71 at her death in 1888"),
        ev("DEAT", "18 Jan 1888", [1888, 1, 18], WOR, "Worcester death register for 1888 (image read 22 Dec 2026): Mary Kennington, widowed, 71, old age, born in Ireland, father Eagan")])
    person("IKENMARGARET1851", "Margaret", "Kennington", "F", [
        ev("BIRT", "abt 1851", [1851, 0, 0], "Ireland", "Born in Ireland by the 1855 and 1865 state censuses; later records say Massachusetts"),
        ev("DEAT", "1932", [1932, 0, 0], WOR, "Massachusetts death index")])
    person("IWHITINGJOSEPH1846", "Joseph M.", "Whiting", "M", [ev("BIRT", "abt 1846", [1846, 0, 0], "Douglas, Massachusetts, USA")])
    person("IKENJAMES1854", "James E.", "Kennington", "M", [
        ev("BIRT", "5 Jan 1854", [1854, 1, 5], "Hopkinton, Middlesex, Massachusetts, USA", "Massachusetts birth records: James, child of Moses and Mary Kennington"),
        ev("RESI", "1900", [1900, 0, 0], WOR, "US census, Ward 5, with his wife Mary; also there in 1910 and 1920. Sons in these censuses: James E., Charles H., Harold J. and Henry J."),
        ev("DEAT", "1925", [1925, 0, 0], WOR, "Massachusetts death index")])
    person("IBURKEMARY1858", "Mary T.", "Burke", "F", [ev("BIRT", "abt 1858", [1858, 0, 0])])
    person("IKENMOSESH1857", "Moses H.", "Kennington", "M", [
        ev("BIRT", "abt 1857", [1857, 0, 0], WOR),
        ev("DEAT", "15 Oct 1861", [1861, 10, 15], WOR, "Massachusetts death records: aged 4, son of Moses and Mary")])
    family("FKENHENRY1810", "I262557289522", "ILINDONMARGARET1810", ["IKENMOSES1814"], [
        ev("MARR", "1810", [1810, 0, 0], "Diocese of Ossory, Ireland", "Ossory marriage licence bond index: Henry Kenington and Margaret Lindon, 1810")])
    family("FKENMOSES1847", "IKENMOSES1814", "IEGANMARY1817", ["IKENMARGARET1851", "IKENJAMES1854", "IKENMOSESH1857"], [
        ev("MARR", "16 Nov 1847", [1847, 11, 16], FID, "Fiddown Church (Jim Kennington's register notes): Moses Kennington, 30, farmer, The Avenue, son of Henry Kennington, shoemaker; Mary Egan, 26, Ballygowan, daughter of James Egan, farmer; witnesses William Egan and Michael Power")])
    family("FWHITING1872", "IWHITINGJOSEPH1846", "IKENMARGARET1851", [], [
        ev("MARR", "19 Oct 1872", [1872, 10, 19], WOR, "Worcester marriage register for 1872, no. 463 (image read 22 Dec 2026): Joseph M. Whiting, 26, shoemaker, born in Douglas, son of John and Sarah W.; Margaret Kennington, 22, daughter of Moses H. and Mary")])
    family("FKENJAMES1884", "IKENJAMES1854", "IBURKEMARY1858", [], [
        ev("MARR", "10 Jan 1884", [1884, 1, 10], WOR, "Massachusetts marriage records: James E. Kennington, 29, born in Hopkinton, son of Moses and Mary; Mary T. Burke")])
    person("IKENMARYDOH", "Mary", "Kennington", "F", [])
    person("IDOHERTYJOSEPH", "Joseph", "Doherty", "M", [])
    F["FKENJOHN1785"]["chil"].insert(0, "IKENMARYDOH")
    P["IKENMARYDOH"]["famc"].append("FKENJOHN1785")
    family("FDOHERTY1848", "IDOHERTYJOSEPH", "IKENMARYDOH", [], [
        ev("MARR", "24 Dec 1848", [1848, 12, 24], FID, "Fiddown Church (Jim Kennington's register notes): Joseph Doherty, widower, wood ranger, Ballyglassoon, son of James Doherty, farmer; Mary Kennington, Ballynametagh, daughter of John Kennington, blacksmith; witnesses Henry Kennington and John Corjacques")])
    P["I262557289516"]["events"].append(ev("RESI", "1828", [1828, 0, 0], "Ballynametagh, Fiddown, Kilkenny, Ireland", "Tithe Applotment Book: John Kennington"))

    note("I262557289522", "Removed a death of 1864 in Massachusetts. It came from a Worcester probate of 5 April 1864, but the page itself (read 22 Dec 2026) names the petitioner, John Kennington of Worcester, as the father of the Henry who died. That John's own death entry of 1871 calls him son of Samuel and Priscilla, so he belongs to another family.")
    note("I262557289522", "A shoemaker, by his son Moses's marriage entry of 1847. A Henry Kennington witnessed Mary Kennington's wedding at Fiddown on 24 December 1848; this may be him. Nothing found so far shows that he left Ireland himself.")
    note("I262557289522", "Possible second son, not added: Edward Kennington of Boston, born in Ireland about 1823-1827, son of Henry and Margaret in his marriage entry of 4 September 1882 (to Mary Hession) and son of Henry in that of 11 July 1854 (to Bridget O'Brien). Only the parents' names link him so far.")
    note("ILINDONMARGARET1810", "Probably of the Lyndon or Linden family of the Fiddown district, into which Henry's nephew Ralph Kennington married in 1860. Her parents have not been found.")
    note("IKENMOSES1814", "Same man in Fiddown and Worcester: the 1847 marriage makes him son of Henry, married to Mary Egan; the Worcester register makes him son of Henry and Margaret, and his widow Mary's father was an Eagan. He emigrated between about 1851 and January 1854. The Moses of Ballyglassoon in Griffith's Valuation is a different man, his cousin (about 1812-1894).")
    note("IEGANMARY1817", "Another member's tree gives her death as 24 April 1888. The register has 18 January 1888.")
    note("I262557289518", "Not accepted: a Boston marriage of 28 November 1866 between Joseph Robinett and Ann Kennington, 28, born in Ireland, daughter of Robert and Mary. Ann's death entry of 1882 says she was born in England, and nothing links her father to this Robert.")
    note("I262557289516", "The date of death is unsettled: this tree has 29 September 1863, while the notes on his son Richard and another member's tree have September 1865.")
    note("IKENMARYDOH", "Added 22 Dec 2026 from Jim Kennington's register notes. Her father, John the blacksmith of Ballynametagh, is probably this John, who is in the tithe book there in 1828.")

    for pid, evs in {
        "I262557481470": [ev("RESI", "1860", [1860, 0, 0], "Sawyers Bar, Klamath County, California, USA", "US census: John Kickham, 35, miner, with Hanora 35, Thomas 7, Kate 4, Mary 2 and John, one month"),
                          ev("RESI", "1880", [1880, 0, 0], "Gilroy, Santa Clara, California, USA", "US census: John Kickham, 57, farmer, wife Hanora 55, children Thomas 27, Mary 22, John 20, Henry 16 and Fannie 12"),
                          ev("RESI", "1900", [1900, 0, 0], "San Ysidro, Santa Clara, California, USA", "US census: John Kickham, 84, born March 1816, married 53 years, came to America in 1836; wife Hanora, sons Thomas P. and Henry W.")],
        "I262557481474": [ev("BAPM", "19 Jun 1825", [1825, 6, 19], "Ballydavid, Tipperary, Ireland", "Catholic parish register: Ellen, daughter of Thomas Kickham and Elenor Neil, Ballydavid")],
        "I262558570921": [ev("MARR", "23 Jun 1856", [1856, 6, 23], "St Audoen, Dublin, Ireland", "Ireland Select Marriages: John Acheson, son of Robert, to Ellen Coffey. A marriage licence abstract of 21 June 1856 gives his home as Briskey, Kilmacthomas, Co. Waterford")],
    }.items():
        if pid in P: P[pid]["events"] += evs
    note("I262557481470", "The ages in the American records wander: they make him born between 1814 and 1825. The death index entry of 28 August 1907 (born about 1816) agrees best with his baptism on 5 May 1814. He became a citizen at San Jose on 15 May 1867.")
    note("I262557482012", "Lead, not accepted: a Catholic baptism of John, son of Michael Kickham and Catherine Egan. The date and place need checking.")
    note("I262557482016", "Lead, not accepted: a Catholic baptism of Philip, son of Michael Walsh and Catherine Kickham. The date and place need checking.")
    LOG.append("Henry Kennington (b. about 1790): wrong 1864 Massachusetts death removed; wife Margaret Lindon, son Moses of Worcester, Massachusetts, and Moses's family added. Mary Kennington, wife of Joseph Doherty (1848), added. Details for John and Ellen Kickham and John Acheson.")



def olive_kennington_22dec2026(d):
    """Olive Kennington of The Avenue, Piltown, is Ralph and Maria's daughter Margaret Alice (b. 1918). Runs once."""
    P = d["people"]
    p = P.get("IKENMARGARETA1918")
    if not p or "Olive" in p.get("aka", []):
        return
    p["aka"].append("Olive")
    note("IKENMARGARETA1918", "Known as Olive. The Munster Express of 28 December 1934 reports a children's Christmas party on Sunday 16 December at the home of Mrs R. Kennington, The Avenue, Piltown, where Olive, Emily and Phyllis Kennington of The Avenue danced, and Olive and Emily acted in two plays. Mrs R. Kennington is Maria, wife of Ralph the blacksmith, and Emily and Phyllis are her daughters. Of the four daughters in the 1926 census only Ethel Jane and Margaret Alice are left to be Olive.")
    note("IKENMARGARETA1918", "That Olive was Margaret Alice, not Ethel Jane, rests on another Ancestry member's tree, which has a Margaret Olive, daughter of Ralph Kennington and Maria Power, born in 1918. The birth index reads 'Margaret Alice'; the register image should show whether 'Alice' is a misreading of 'Olive'. The school sewing prize of 1932 points the same way: Margaret Alice was 13 then, while Ethel Jane was 16.")
    note("IKENMARGARETA1918", "At 13 she won first prize for sewing in the Piltown school classes (Kilkenny People, 24 September 1932). She left for England on Friday night, 13 December 1935, aged 17, to take up an appointment; the Munster Express of 20 December 1935 called her a fearless horsewoman with the Kilkenny and Kilmoganny hunts.")
    note("IKENMARGARETA1918", "PROBABLE marriage: the same member's tree makes her the wife of Edward O'Dea, living at Piltown in 1946, and gives her death as 20 January 2002 at Kilmeadan, Co. Waterford. An Olive O'Dea witnessed her brother John's wedding at Piltown on 19 January 1948 (Jim Kennington's notes). No marriage or death record has been seen.")
    note("IPOWERMARIA1894", "As Mrs R. Kennington, The Avenue, she organised a Christmas tree and concert for more than sixty local children at her home on Sunday 16 December 1934 (Munster Express, 28 December 1934, page 8).")
    LOG.append("Margaret Alice Kennington (b. 1918) identified as Olive Kennington of The Avenue, Piltown, from newspaper cuttings found by John.")


def kennington_cuttings_22dec2026(d):
    """Two Kennington court reports found by John: the 1939 motor bicycle summons and the Tinakelly assault case (Munster Express, 24 May 1890)."""
    for pid, text in [
        ("IKENRICHARD1908", "Summoned for having no rear light or identification mark on his motor bicycle on 23 November 1939 (Munster Express, 22 December 1939, page 7: 'Richard Kennington, Ballygown, Piltown'). The address identifies him. It is not his first cousin Richard Percival (Percy) Kennington, who had married in 1935 and lived at Blackbog."),
        ("IKENRICHARD1843", "Munster Express, 24 May 1890, page 1 (found by John): at Piltown Petty Sessions Richard Kennington, a blacksmith, charged James Kennington with assaulting him on the high road at Tinakelly on 31 March, and James brought a cross-case. Richard said he was sixteen days unable to shoe a horse. Identified by his forge, his wife Eliza and his sons Robert and Ralph, who all match. He denied ever having been convicted of assaulting Moses Kennington. The report gives no decision."),
        ("IGAMBLEELIZA1845", "Gave evidence as 'Mrs. Eliza Kennington', wife of the complainant, when Richard charged James Kennington with assault at Piltown Petty Sessions (Munster Express, 24 May 1890, page 1; found by John)."),
        ("IKENRALPH1870_BG", "Gave evidence for his father Richard in the Tinakelly assault case at Piltown Petty Sessions, saying Moses Kennington's place was 35 to 40 yards from their forge door (Munster Express, 24 May 1890, page 1; found by John)."),
        ("IKENROBERT1871", "Named in the Tinakelly assault case at Piltown Petty Sessions as the son who helped his injured father Richard home (Munster Express, 24 May 1890, page 1; found by John)."),
        ("I262552727415", "He is almost certainly the James Kennington charged at Piltown Petty Sessions with assaulting Richard Kennington, the blacksmith, on the high road at Tinakelly on 31 March 1890. James brought a cross-case, saying Richard called him a perjurer and struck him with a stick, and that he answered with one blow of his fist. The report places him in his father's yard and Moses Kennington's place 35 to 40 yards from Richard's forge, which fits James, son of Moses, of Ballyglassoon. No decision is given."),
        ("I262553184620", "He is almost certainly the Moses Kennington whose place was 35 to 40 yards from Richard Kennington's forge in the report of the Tinakelly assault case (Munster Express, 24 May 1890, page 1; found by John). An older Moses Kennington (c.1812-1894) also lived at Ballyglassoon, but no son James is known for him."),
    ]:
        if pid in d["people"]:
            note(pid, text)
    LOG.append("Newspaper cuttings found by John added (22 Dec 2026): Richard Kennington of Ballygowan's motor bicycle summons, 1939, and the Tinakelly assault case (Munster Express, 24 May 1890) between Richard the blacksmith and James Kennington.")



def kennington_newspapers_22dec2026(d):
    """Newspaper notices from the Irish Newspaper Archives: John's Piltown cuttings and the Blackbog search. Runs once."""
    P, F = d["people"], d["families"]
    if "IKENELLEN1919" not in P or "Violet" in P["IKENELLEN1919"].get("aka", []):
        return
    LAB = {"DEAT": "Death", "BURI": "Burial", "MARR": "Marriage"}

    def setev(pid, typ, date, sort, place, txt):
        p = P[pid]
        old = [e for e in p["events"] if e["type"] == typ]
        e = {"type": typ, "label": LAB[typ], "date": date, "sort": sort, "note": txt}
        if place: e["place"] = place
        if old:
            i = p["events"].index(old[0])
            keep = {k: v for k, v in old[0].items() if k == "cites"}
            p["events"][i] = {**({"place": old[0]["place"]} if old[0].get("place") and not place else {}), **e, **keep}
        else:
            p["events"].append(e)

    AV = "The Avenue, Piltown, Kilkenny, Ireland"
    PC = "Piltown, Kilkenny, Ireland"
    # Percy's family
    P["IKENELLEN1919"].setdefault("aka", []).append("Violet")
    setev("IKENELLEN1919", "DEAT", "Mar 1939", [1939, 3, 0], AV, "Munster Express, 31 March 1939: Miss Violet Kennington, The Avenue, died aged 19 after a brief illness")
    setev("IKENELLEN1919", "BURI", "Mar 1939", [1939, 3, 0], "Graigavine, Clonmore, Kilkenny, Ireland", "Buried on a Thursday at Graigueavine Cemetery (Munster Express, 31 March 1939)")
    note("IKENELLEN1919", "PROBABLY the same person as Violet Kennington, who died in March 1939 aged 19. The mourners were James (father), Moses and Percy (brothers), Margaret and Jenny (sisters). Five children were at home in 1926: Moses, Percy, 'Jamie', Margaret and Ellen (7). Ellen is the right age and is the only one missing from the mourners, so Violet was probably her second or everyday name. Percy's obituary of 1993 also names a late sister Violet. A death entry (Carrick-on-Suir district, March 1939) would settle it.")
    P["IKENJAMIE1915"]["given"] = "Jenny"
    P["IKENJAMIE1915"].setdefault("aka", []).append("Jamie (1926 census)")
    note("IKENJAMIE1915", "Her name was Jenny: 'Jamie' in the 1926 transcription is a misreading. Jenny Kennington was a mourner for her sister Violet in 1939, and Percy's obituary (Kilkenny People, 12 November 1993) lists his sisters as 'Jenny, England' and 'Margaret Newman, Waterford'.")
    note("IKENMARGARETNEWMAN", "Confirmed as a daughter of James and Maggie: Percy's obituary (Kilkenny People, 12 November 1993) names his surviving sister as Margaret Newman, Waterford.")
    setev("I262552727415", "DEAT", "24 Jul 1961", [1961, 7, 24], AV, "Irish Press, 25 July 1961, page 2: died on 24 July 1961 at his residence, The Avenue; funeral the next day (Wednesday 26 July) to Graigavine Cemetery")
    note("I262552727415", "Death date corrected from 25 to 24 July 1961: the notice was printed on the 25th and gives the 24th.")
    note("I262552727415", "The Tinakelly assault case is dated: Munster Express, 24 May 1890, page 1, about an incident of 31 March 1890, when James was 17.")
    note("I262552053010", "Obituary, Kilkenny People, 12 November 1993, page 4: aged 81, originally from The Avenue, Piltown; a well-known and respected farmer with a keen interest in horse racing and card games. His wife Olivia (née Carr, of Raheenarran), brother Moses and sister Violet died before him. He died at Ardkeen Hospital, Waterford (Irish Independent, 9 October 1993); service at Piltown on Monday 11 October.")
    setev("I262552053010", "BURI", "11 Oct 1993", [1993, 10, 11], None, "Irish Independent, 9 October 1993: service at Piltown Church on Monday at 3 o'clock, burial in the adjoining cemetery")
    note("I262552053008", "Died at home at Blackbog on 8 July 1970 (Irish Independent, 9 July 1970, page 15). Two years later her daughter Sara placed an anniversary notice in the Munster Express (14 July 1972).")
    setev("I262557654412", "DEAT", "18 May 1975", [1975, 5, 18], AV, "Irish Independent, 19 May 1975: died suddenly on 18 May 1975")
    note("I262557654412", "Obituary, Kilkenny People, 30 May 1975: aged 69, a well-known figure in sporting circles and a keen follower of racing and coursing.")
    setev("IJONESDOREEN", "DEAT", "9 Apr 1984", [1984, 4, 9], "St Patrick's Hospital, Waterford, Ireland", "Irish Press, 10 April 1984, page 2: Doreen (Dodie), née Jones, The Avenue, wife of the late Moses; buried at Piltown the next day. The remains were removed from St Patrick's Hospital")
    note("I262552053461", "Obituary with photograph, The Argus (Dundalk), 12 August 2009: aged 71, a native of Blackbog; joined the Clanbrassil Street branch of the Ulster Bank in Dundalk in 1963, became deputy manager and returned to Kilkenny in 1988. A keen golfer, involved with the football and hurling clubs. He married Miriam O'Reilly of Carrickmacross.")
    if P["IKENMIRIAM"].get("surname", "").strip() in ("", "?"):
        P["IKENMIRIAM"]["surname"] = "O'Reilly"
    # Ralph the blacksmith's family
    setev("IPOWERMARIA1894", "DEAT", "21 Dec 1974", [1974, 12, 21], "Cullinagh, Kilmeaden, Waterford, Ireland", "Irish Independent, 23 December 1974: died at her daughter's residence, Cullinagh, Kilmeaden; aged 80 (Kilkenny People, 3 January 1975)")
    setev("IPOWERMARIA1894", "BURI", "23 Dec 1974", [1974, 12, 23], PC, "Service at Piltown Church at 2 p.m., burial in the adjoining cemetery")
    note("IPOWERMARIA1894", "Obituary, Kilkenny People, 3 January 1975, page 9: one of the Power family of Tobernabrone, active in social work in the parish. Children: Billy, Ballyglassoon; John, England; Mrs Etta Dawson, Mrs Emilie Bates and Mrs Phyllis Saunders, all in England; and Mrs O. O'Dea, Kilmeaden. Sister of Mrs Kathleen Murray, Dublin, and William Power, Buffalo, USA.")
    note("IKENMARGARETA1918", "SETTLED 22 Dec 2026: Olive was Margaret Alice, not Ethel Jane, and she married an O'Dea. Her mother's obituary (Kilkenny People, 3 January 1975) lists the daughters as Etta Dawson (Ethel Jane), Emilie Bates, Phyllis Saunders and Mrs O. O'Dea of Kilmeaden, at whose home Maria died. Edward as her husband's first name, and her own death in 2002, still rest on another member's tree.")
    note("IKENMARGARETA1918", "Home on a short holiday from England in August 1936 (Munster Express, 21 August 1936, page 8).")
    note("IKENETHEL1915", "Known as Etta; Mrs Dawson, living in England, in January 1975 (her mother's obituary, Kilkenny People, 3 January 1975).")
    note("IKENEMILY1920", "Mrs Emilie Bates, living in England, in January 1975 (her mother's obituary). First for sewing at Piltown School in 1933 (Munster Express, 15 September 1933).")
    note("IKENPHYLLIS1926", "Mrs Phyllis Saunders, living in England, in January 1975 (her mother's obituary, Kilkenny People, 3 January 1975).")
    note("IKENJOHN1921", "'Johnny' was working in Britain and home on holiday in November 1947, just as his father died (Munster Express, 28 November 1947); living in England in January 1975.")
    setev("IKENWILLIAM1917", "DEAT", "abt Oct 1975", [1975, 10, 0], AV, "The Nationalist, 8 November 1975, reports that he died 'recently', aged 56 (he was in fact 58); buried at Piltown")
    note("IKENWILLIAM1917", "Known as Billy. He bought a house at Kilmanahan from the Earl of Bessborough on 18 March 1947, and won possession of it from the tenant, Anastasia Kiely, at Carrick court in September 1948 (Munster Express, 24 September 1948). He lived with his mother and died within a year of her.")
    note("IKENRALPH1870_BG", "Obituary, Munster Express, 5 December 1947, page 8: a skilled blacksmith and farrier with a cheery word for everyone; in his youth the outstanding bowler of the Bessborough cricket team. In January 1930 he won £4 from William Carroll for damage done by ten straying cattle (Munster Express, 24 January 1930).")
    note("IKENRICHARD1843", "The papers show an unhappy house. The assault case against young James Kennington next door is from the Munster Express of 24 May 1890, page 1. In April 1898 his wife, married to him for 31 years, summoned him for beating her and putting her out on 25 April; the case was adjourned for a month (Munster Express, 30 April 1898). The report calls her Bridget, but the length of the marriage points to Eliza Gamble, whom he married in 1867. It also names a daughter Catherine, about 22, whose name does not match the birth register; she may be Elizabeth, born 1876.")
    note("IKENRICHARD1843", "Neighbours' quarrels: in 1888 Moses Kennington summoned him for destroying a boundary fence (Munster Express, 31 March 1888). Second prize for a heifer calf at the Iverk Show in 1899 (The Nationalist, 6 September 1899).")
    note("I262553184620", "Moses of The Avenue appears in the Munster Express in 1888, against Richard Kennington over a boundary fence, and in July 1890, when the Templeorum branch charged him with being in the company of 'the notorious Carrigan'; he said he had 'a sup taken' and promised never to offend again (19 July 1890).")
    # Corlohan and Ballygowan
    setev("I262567801132", "DEAT", "6 Jul 1939", [1939, 7, 6], "Corloughan, Fiddown, Kilkenny, Ireland", "Munster Express, 14 July 1939, page 5: died on Thursday of last week, aged 54; funeral on Saturday to Graigavine")
    note("I262567801132", "Death date corrected from 8 to 6 July 1939; the 8th was her funeral.")
    note("I262557081310", "In 1895 the Munster Express praised his potato crop at Corlohan, sprayed twice, with a strip left unsprayed as a test: 'a visit will repay anybody concerned in the growing of potatoes' (14 September 1895, page 8).")
    note("I262566991156", "He farmed at Corloughan with his wife; a son was born on 3 October 1940 (Kilkenny People, 26 October 1940). The third Piltown ploughing match was held in his field in January 1944. He sold Corloughan, 58 acres, in autumn 1945, bought a small farm at Bawnreigh, Tullahought, and sold that too in December 1946, with a clearance sale in January 1947 (Munster Express). He died in Yorkshire in 1986.")
    setev("IPOWERANNEHANNAH", "DEAT", "27 Oct 1948", [1948, 10, 27], "Ballygowan, Fiddown, Kilkenny, Ireland", "Irish Independent, 28 October 1948, page 1")
    note("IPOWERANNEHANNAH", "Obituary, Munster Express, 5 November 1948: aged 80; sister of Robert and Michael Power, well known in coursing and breeders of many prominent greyhounds; mother of Richard and Robert, Miss Gertie, and Mrs Coady.")
    note("I262557103933", "Death notices: Irish Press, 16 February 1959; Munster Express, 27 February 1959; Kilkenny People, 7 March 1959.")
    note("IKENHANNAH1901", "PROBABLY the Mrs Coady (or Cody) named as a daughter in her mother's obituary of 1948 and her father's of 1959. Her sisters were Gertie, unmarried, and Rosanna, who died in 1919.")
    setev("IKENMARGARETG1898", "DEAT", "10 Sep 1986", [1986, 9, 10], "St Brigid's Hospital, Carrick-on-Suir, Ireland", "Irish Press, 12 September 1986, page 2: Margaret (Gertie), Ballygowan")
    setev("IKENMARGARETG1898", "BURI", "12 Sep 1986", [1986, 9, 12], PC, "Irish Press, 12 September 1986")
    P["IKENMARGARETG1898"].setdefault("aka", []).append("Gertie")
    setev("IKENRICHARD1908", "DEAT", "26 Dec 1992", [1992, 12, 26], "Kilkenny, Ireland", "Statutory notice, Irish Independent, 1 May 1993: Richard Kennington, late of Rosedale, Kilmacow, formerly of Ballygown, Piltown; probate granted 16 April 1993")
    LOG.append("Kennington newspaper notices, 1865-2009 (John's Piltown cuttings and the Blackbog search): deaths and burials added or corrected, Olive O'Dea confirmed, 'Jamie' corrected to Jenny, Violet identified as probably Ellen.")



def ellie_jenny_josias_22dec2026(d):
    """Ellie and Robert Daniel of Blackbog, Jenny, Sara, Al; Josias's lawsuits; the Kerry Joshuas. Runs once."""
    P = d["people"]
    e0 = P.get("IDANIELROBERT1919")
    if not e0 or any(e["type"] == "DEAT" for e in e0["events"]):
        return
    LAB = {"DEAT": "Death", "BURI": "Burial", "BIRT": "Birth"}

    def setev(pid, typ, date, sort, place, txt):
        ev = {"type": typ, "label": LAB[typ], "date": date, "sort": sort, "place": place, "note": txt}
        for i, e in enumerate(P[pid]["events"]):
            if e["type"] == typ:
                P[pid]["events"][i] = {**ev, **({"cites": e["cites"]} if e.get("cites") else {})}
                return
        P[pid]["events"].append(ev)

    PC = "Piltown, Kilkenny, Ireland"
    BB = "Blackbog, Kilmoganny, Kilkenny, Ireland"
    GR = "Graigavine, Clonmore, Kilkenny, Ireland"
    setev("IDANIELROBERT1919", "DEAT", "Feb 1952", [1952, 2, 0], BB, "Munster Express, 15 February 1952, page 6: died at his residence, Blackbog, aged over 82, after ailing for some time")
    setev("IDANIELROBERT1919", "BURI", "Feb 1952", [1952, 2, 0], "Fiddown, Kilkenny, Ireland", "Munster Express, 15 February 1952: buried at Fiddown")
    note("IDANIELROBERT1919", "The paper's age (over 82) would put his birth about 1869; the censuses of 1901 and 1926 put it about 1874.")
    note("IDANIELROBERT1919", "A William Daniels, 'an extensive farmer' of Blackbog, died there on Sunday 24 March 1935 and was buried at Piltown (Munster Express, 29 March 1935). How he was related has not been worked out.")
    setev("I262557103920", "DEAT", "27 Apr 1966", [1966, 4, 27], BB, "Irish Independent, 28 April 1966, page 15: Ellen Daniels, Blackbog, Piltown")
    setev("I262557103920", "BURI", "29 Apr 1966", [1966, 4, 29], GR, "Irish Independent, 28 April 1966: service at Piltown Church on Friday, then burial at Graigavine")
    note("I262557103920", "Known to the family as Aunt Ellie. John McCarthy understands that she owned Blackbog before her nephew Percy Kennington, his grandfather (2026). It fits: she and Robert had no children, Robert died there in 1952 and she died there in 1966. The deeds or her will would show when it passed to Percy.")
    note("I262552053010", "Family memory (John McCarthy, 2026) is that Blackbog came to him from his aunt Ellie, the widow of Robert Daniel. She died there in April 1966.")
    setev("IKENJAMIE1915", "DEAT", "abt Jan 2004", [2004, 1, 0], "Carrick-on-Suir, Tipperary, Ireland", "Munster Express, 6 February 2004, page 8: died 'some weeks ago' at the Suir Mount nursing home, aged 88")
    setev("IKENJAMIE1915", "BURI", "abt Jan 2004", [2004, 1, 0], PC, "Munster Express, 6 February 2004: buried beside St Paul's Church, Piltown")
    P["IKENJAMIE1915"].setdefault("aka", []).append("Jane Kennington")
    note("IKENJAMIE1915", "Jenny was Jane Kennington, whose obituary is in the Munster Express of 6 February 2004: she worked in Nottingham until she retired, toured Europe and the Holy Land, came back to live in Waterford about 2002, and was 'the last existing member of the Kennington family, The Avenue'. Her age, 88, matches the daughter aged 11 in the 1926 census, and Percy's obituary of 1993 has his sister Jenny in England.")
    # Percy and Olivia's children
    setev("IKENSARA", "DEAT", "21 Mar 2024", [2024, 3, 21], "Withybush Hospital, Haverfordwest, Pembrokeshire, Wales", "Death notice, rip.ie, published 8 April 2024")
    setev("IKENSARA", "BURI", "12 Apr 2024", [2024, 4, 12], PC, "Death notice, rip.ie: service at St Paul's Church, Piltown, and burial in the adjoining cemetery")
    note("IKENSARA", "Married name Breen confirmed by her death notice: Sara Breen, née Kennington, of Pembroke, late of Blackbog; died peacefully after a brief illness (https://rip.ie/death-notice/sara-breen-kilkenny-kilmoganny-552605).")
    setev("IKENAL", "BIRT", "abt 1936", [1936, 0, 0], "Ireland", "Aged 79 at his death in February 2016")
    setev("IKENAL", "DEAT", "21 Feb 2016", [2016, 2, 21], "St Martin's Road, Monkton, Pembroke, Pembrokeshire, Wales", "Tenby Observer, 26 February 2016, obituary columns: Albert Edward Kennington, aged 79, suddenly but peacefully at home")
    P["IKENAL"]["given"] = "Albert Edward (Al)"
    note("IKENAL", "Full name Albert Edward Kennington; he died at home in Monkton, Pembroke, on 21 February 2016 aged 79 (https://www.tenby-today.co.uk/news/obituary-columns-462251). Name and death confirmed by his nephew John McCarthy, 22 Dec 2026. He shared the name with his mother's brother, Albert Edward Carr. His age puts his birth in 1936 or early 1937, so he was probably the second child of Percy and Olivia, after Bobby (order from John McCarthy).")
    # John the blacksmith
    note("I262557289516", "His wife was Ann Mathews. A John Kennington and Ann Mathews took out a marriage licence bond in the diocese of Waterford and Lismore in 1812, and the Indianapolis death certificates of three children, Catherine, Robert and Jane, name their parents as John Kennington and Ann Mathews. Richard, born about 1843, would be one of the youngest, close in age to Jane.")
    note("IGAMBLEELIZA1845", "She left Richard and went to America in 1899, the year after the separation case. The 1900 census finds her at Deloss Street, Indianapolis, keeping house for her son Robert Henry, with no full year yet in the country; it gives seven children born and four living. She died in Indianapolis on 16 March 1922. The certificate calls her the widow of Richard and names her parents as Francis Gamble and Mary Jane Atchison (image read 23 Dec 2026).")
    # Ralph and Josias
    note("I262558352597", "Probably this Ralph: a Ralph Kennington is the first defendant in a bill in the Court of Exchequer entered on 14 August 1733 by Pierce Hughes. The others were George Nixon, Walter Power and his wife, Redmond Fitzgerald and his wife, and Mary, widow of Edmond Prendergast. The bill book does not say what the case was about.")
    note("I262558356155", "He spent years at law with Thomas Palmer, his father's successor at Kenmare. As 'Josias Kennington, clerk' he sued Palmer and several Kerry men in the Exchequer on 2 May 1684; Palmer sued him and Nicholas Mahony on 27 November 1699; and he sued Palmer again on 9 May 1702 (Exchequer bill books, images read 22 Dec 2026). Both held or claimed the livings around Kenmare and Kilgarvan, so tithes or church lands were probably at stake.")
    note("I262558356155", "The Chancery case of 1697 had an earlier round: on 14 February 1694/5 Edmond Waddick sued Thomas Phillips, James, Earl of Anglesey, the Countess Dowager of Anglesey, Richard Lock and Josias Kennington in the Exchequer. He was probably involved as a clerk or agent.")
    note("I262558356155", "Possible family: on 9 November 1703 Thomas Collins sued a Joshua Kennington and a Thomas Kennington, with Arthur and Terence Lavary, Denis Carthy, Dermod Cullane and others. Joshua may be a slip for Josias, or a relative; Thomas may be the Thomas of Faranagatt known in 1717.")
    note("I262558356155", "The name lived on in his old parishes. Joshua Kennington, born about 1773 at Kiltallagh near Castlemaine, was a sergeant in the Kerry Militia for 37 years, was pensioned in October 1835 and died on 4 January 1848 aged 74. A James Kennington, corporal in the same regiment, was born about 1773 in what looks like the same parish. Later Joshuas were a Tralee shopkeeper (1846), a farmer near Tralee (1886) and an emigrant from Abbeydorney to Ohio (about 1865). They are probably descendants of the Kerry clergy family, but no record yet joins them to it, so they are not on the tree. See tools/research/kerry_kenningtons.md.")
    LOG.append("Aunt Ellie and Robert Daniel of Blackbog, Jenny (Jane) Kennington, Sara Breen and Al Kennington: deaths added. New Exchequer cases for Josias and Ralph Kennington. Kerry Joshuas noted as possible kin.")


def odea_power_22dec2026(d):
    """Jenny's and Olive's death notices, Edward O'Dea, and John Power of Tobernabrone's family. Runs once."""
    P, F = d["people"], d["families"]
    if "IODEAEDWARD" in P:
        return
    LAB = {"DEAT": "Death", "BURI": "Burial", "BIRT": "Birth"}

    def setev(pid, typ, date, sort, place, txt):
        ev = {"type": typ, "label": LAB[typ], "date": date, "sort": sort, "note": txt}
        if place:
            ev["place"] = place
        P[pid]["events"] = [e for e in P[pid]["events"] if e["type"] != typ] + [ev]

    PC = "Piltown, Kilkenny, Ireland"
    TB = "Tobernabrone, Fiddown, Kilkenny, Ireland"
    KM = "Kilmeaden, Waterford, Ireland"
    setev("IKENJAMIE1915", "DEAT", "27 Nov 2003", [2003, 11, 27], "Carrick-on-Suir, Tipperary, Ireland", "Death notice, Irish Independent, 29 November 2003, page 35: Jane (Jenny) Kennington, Suirmount Nursing Home, Carrickbeg, late of The Avenue, Piltown, and Nottingham. Aged 88 (Munster Express, 6 February 2004)")
    setev("IKENJAMIE1915", "BURI", "30 Nov 2003", [2003, 11, 30], PC, "Irish Independent, 29 November 2003: service at St Paul's Church, Piltown, on Sunday, then burial in the adjoining cemetery")
    note("IKENJAMIE1915", "Her death was first entered as about January 2004, from an obituary printed ten weeks late. The death notice gives 27 November 2003.")
    o = "IKENMARGARETA1918"
    setev(o, "DEAT", "20 Jan 2002", [2002, 1, 20], "Cullinagh, Kilmeaden, Waterford, Ireland", "Death notice, Waterford Today, 23 January 2002, page 37: Mrs Olive O'Dea, née Kennington, of Cullinagh, died on Sunday 20 January. The place of death is not stated; Cullinagh was her home")
    setev(o, "BURI", "23 Jan 2002", [2002, 1, 23], KM, "Waterford Today, 23 January 2002: funeral service at Kilmeaden Church and burial in the adjoining cemetery")
    P["IODEAEDWARD"] = {"id": "IODEAEDWARD", "given": "Edward", "surname": "O'Dea", "sex": "M", "famc": [], "fams": ["FODEA1945"], "events": [], "media": [], "cites": []}
    F["FODEA1945"] = {"id": "FODEA1945", "husb": "IODEAEDWARD", "wife": o, "chil": [], "events": [{"type": "MARR", "label": "Marriage", "date": "Oct-Dec 1945", "sort": [1945, 10, 0], "place": "Derby, Derbyshire, England", "note": "England and Wales civil marriage index, last quarter of 1945, Derby, vol. 7b, page 1886: Margaret O. Kennington and Edward O'Dea"}]}
    P[o]["fams"].append("FODEA1945")
    note(o, "Edward O'Dea and her death on 20 January 2002 are now confirmed by records: the marriage index for Derby, late 1945, has Margaret O. Kennington and Edward O'Dea, and Waterford Today of 23 January 2002 has her death notice.")
    note(o, "A lead: Neil Richardson's book Dark Times, Decent Men: Stories of Irishmen in World War II (2012) tells the story of a man called Sam who moved from the Royal Navy to the Army at Worcester in 1943, and names an Olive Kennington of Piltown who inherited a farm in Waterford (review by Kevin Myers, Irish Independent, 10 November 2012). This looks like Olive, and Sam may be her husband Edward under another name. The book itself has not been read.")
    note("IODEAEDWARD", "Husband of Olive (Margaret Alice) Kennington; they lived at Cullinagh, Kilmeaden. His own family has not been traced. He may be the 'Sam' of Neil Richardson's Dark Times, Decent Men (2012); see Olive's notes.")
    # John Power of Tobernabrone
    j = "IPOWERJOHN1859"
    src = "Munster Express, 22 April 1955, page 8"
    setev(j, "DEAT", "abt 15 Apr 1955", [1955, 4, 15], TB, src + ": died at his residence, Tobernabrone, aged 96, 'practically the oldest inhabitant in the southern area'. Taken to church on the Saturday, 16 April")
    setev(j, "BURI", "16 Apr 1955", [1955, 4, 16], "Fiddown, Kilkenny, Ireland", src + ": service at Piltown Church on Saturday evening, read by the Rev. Mr Waterstone, then burial at Fiddown")
    note(j, "Obituary, Munster Express, 22 April 1955: father of Michael, Tobernabrone; William, USA; Mrs Kennington, The Avenue; and Mrs J. Murray, Ranelagh, Dublin. His daughter Hannah had died in 1939 and is not mentioned. Annie Power sent a wreath, so she was probably still living and unmarried.")
    P["IPOWERMARIA1894"]["famc"] = ["FPOWERJOHN"]
    F["FPOWERJOHN"]["chil"].append("IPOWERMARIA1894")
    note("IPOWERMARIA1894", "Parents found 22 Dec 2026: the obituary of John Power of Tobernabrone (Munster Express, 22 April 1955) names Mrs Kennington of The Avenue as his daughter. That makes her a sister of Hannah Power, who had married James Kennington of Corloughan in 1904. Two Kennington cousins married two Power sisters.")
    note("I262567801132", "Her sister Maria married Ralph Kennington, the Ballyglassoon blacksmith, in 1915 (their father's obituary, Munster Express, 22 April 1955).")
    for pid, g, sx, n in (("IPOWERMICHAEL_TB", "Michael", "M", "Of Tobernabrone in 1955."), ("IPOWERWILLIAM_TB", "William", "M", "In the USA in 1955; of Buffalo in 1975 (his sister Maria's obituary, Kilkenny People, 3 January 1975)."), ("IPOWERKATHLEEN_TB", "Kathleen", "F", "Mrs J. Murray, of Ranelagh, Dublin, in 1955, and still in Dublin in 1975 (Kilkenny People, 3 January 1975).")):
        P[pid] = {"id": pid, "given": g, "surname": "Power", "sex": sx, "famc": ["FPOWERJOHN"], "fams": [], "events": [], "media": [], "cites": []}
        F["FPOWERJOHN"]["chil"].append(pid)
        note(pid, "Named as a child of John Power in his obituary (Munster Express, 22 April 1955). " + n)
    LOG.append("Jenny Kennington's death corrected to 27 November 2003. Olive O'Dea's death (20 January 2002) and marriage to Edward O'Dea (Derby, 1945) confirmed. John Power of Tobernabrone d. 1955 aged 96; Maria, wife of Ralph the blacksmith, was his daughter and Hannah Power's sister; three more children added.")


def oneill_fenians_22dec2026(d):
    """Newspapers for direct ancestors: the O'Neills of Killeagh and the Fenian rising, the Kickhams of Enniscorthy, Kilfinane. Runs once."""
    P, F = d["people"], d["families"]
    if "IONEILLNORAH" in P:
        return
    LAB = {"DEAT": "Death", "BURI": "Burial", "BIRT": "Birth", "RESI": "Residence", "OCCU": "Occupation"}

    def ev(pid, typ, date, sort, place, txt, value=None, replace=True):
        e = {"type": typ, "label": LAB[typ], "date": date, "sort": sort, "note": txt}
        if place:
            e["place"] = place
        if value:
            e["value"] = value
        if replace:
            P[pid]["events"] = [x for x in P[pid]["events"] if x["type"] != typ]
        P[pid]["events"].append(e)

    def person(pid, g, sn, sx, fam):
        P[pid] = {"id": pid, "given": g, "surname": sn, "sex": sx, "famc": [fam], "fams": [], "events": [], "media": [], "aka": [], "cites": []}
        F[fam]["chil"].append(pid)

    OBIT = "Southern Star, 26 August 1911, page 1"
    KLL = "Killeagh, Cork, Ireland"
    KIN = "Kinsale, Cork, Ireland"
    ph = "IONEILLPHILIP"
    note(ph, OBIT + ": 'Notable Fenian's Death'. Chief mourners: James O'Neill, vice-chairman of the County Council, Kinsale (brother); Mrs Norah Walsh, Midleton (sister); Rev. Bro. O'Neill, Athy, Philip, Killeagh, Michael, Castlemartyr, Patrick, Midleton, and John, Killeagh (sons); Mrs A. Curtin (aunt); Eamonn, Philip and Hugh O'Neill, Kinsale (nephews); Mrs B. Kickham, Youghal (niece); P. Kickham, Youghal. The cousins include Curtins, McCarthys, O'Neills, Mr and Mrs Gumbleton, J. Terry, and Gleesons of Waterford and Kinsale. The niece is Bridget Ahern, who had married Patrick Kickham the year before, so this confirms that her mother Kate was Philip's sister.")
    note(ph, "Not claimed: at the trials of May 1867 the Attorney-General said a farmer named Philip O'Neill had recognised Captain McClure at Ballydaniel on 3 March 1867 (Cork Examiner, 23 May 1867). Another Philip O'Neill lived at Ballydaniel itself (Land League list, Cork Examiner, 23 December 1880), so this was probably him.")
    ja = "IONEILLJAMES1850"
    ev(ja, "DEAT", "24 Oct 1922", [1922, 10, 24], "Mercy Home, Cork, Ireland", "Evening Echo, 24 October 1922, page 1; Southern Star, 28 October 1922, page 4. The date of 1 October in another Ancestry tree is wrong")
    ev(ja, "BURI", "26 Oct 1922", [1922, 10, 26], "Clontead, Kinsale, Cork, Ireland", "Evening Echo, 24 October 1922: Requiem Mass at Kinsale on the Thursday, then burial at Clontead")
    ev(ja, "OCCU", "1922", [1922, 0, 0], KIN, "Founder of James O'Neill and Sons, Ltd (Southern Star, 28 October 1922)", "Merchant; vice-chairman of Cork County Council")
    note(ja, "Identified by his brother Philip's funeral report (" + OBIT + "). He probably married a Miss Gleeson: Richard Gleeson of Ballybricken, Waterford, was his sons' uncle (Waterford News, 29 October 1937).")
    person("IONEILLNORAH", "Norah", "O'Neill", "F", "FONEILLED")
    ev("IONEILLNORAH", "RESI", "Aug 1911", [1911, 8, 16], "Midleton, Cork, Ireland", OBIT + ": Mrs Norah Walsh, Midleton, sister of Philip O'Neill")
    note("IONEILLNORAH", "Known only from her brother Philip's funeral report, which calls her Mrs Norah Walsh of Midleton.")
    person("IONEILLJOHN_BOSTON", "John", "O'Neill", "M", "FONEILLED")
    ev("IONEILLJOHN_BOSTON", "DEAT", "6 Oct 1877", [1877, 10, 6], "First Street, South Boston, Massachusetts, USA", "Cork Examiner, 29 October 1877, page 2, from the Irish World of New York")
    ev("IONEILLJOHN_BOSTON", "BURI", "8 Oct 1877", [1877, 10, 8], "Calvary Cemetery, Boston, Massachusetts, USA", "Cork Examiner, 29 October 1877, page 2")
    note("IONEILLJOHN_BOSTON", "A possible brother, not proved. John O'Neill of Killeagh was with Peter O'Neill Crowley and John McClure in 1867 and left a widow and four children in South Boston. James O'Neill's son wrote in 1933 that his father was 'brother of two of the survivors of Kilclooney Wood'. Philip would be one, and this John fits as the other, but no record names his parents. His Massachusetts death record would.")
    P["IGLEESONMRS"] = {"id": "IGLEESONMRS", "given": "[first name unknown]", "surname": "Gleeson", "sex": "F", "famc": [], "fams": ["FONEILLJAMES"], "events": [], "media": [], "aka": [], "cites": []}
    note("IGLEESONMRS", "Wife of James O'Neill of Kinsale. Her surname is inferred: Richard Gleeson of Ballybricken, Waterford, was her son Philip's uncle (Waterford News, 29 October 1937), and Gleesons of Waterford and Kinsale were at Philip O'Neill's funeral in 1911. Her first name has not been found.")
    F["FONEILLJAMES"] = {"id": "FONEILLJAMES", "husb": ja, "wife": "IGLEESONMRS", "chil": [], "events": []}
    P[ja]["fams"].append("FONEILLJAMES")
    person("IONEILLEAMONN", "Eamonn", "O'Neill", "M", "FONEILLJAMES")
    ev("IONEILLEAMONN", "BIRT", "1882", [1882, 0, 0], KIN, "Published biographies")
    ev("IONEILLEAMONN", "DEAT", "1954", [1954, 0, 0], None, "Published biographies")
    ev("IONEILLEAMONN", "OCCU", "1940", [1940, 5, 20], KIN, "Obituary of his cousin Brigid Kickham, The Nationalist (Clonmel), 1 June 1940", "T.D. for West Cork; Leas-Cheann Comhairle of the Dail")
    person("IONEILLPHILSR", "Philip", "O'Neill", "M", "FONEILLJAMES")
    P["IONEILLPHILSR"]["aka"] = ["Phil O'Neill", "Sliabh Ruadh"]
    ev("IONEILLPHILSR", "DEAT", "Oct 1937", [1937, 10, 0], None, "Waterford News, 29 October 1937, page 4: 'the passing recently of the late Mr. Phil O'Neill'")
    ev("IONEILLPHILSR", "OCCU", "1937", [1937, 0, 0], None, "Wrote on Gaelic games as 'Sliabh Ruadh' (Waterford News, 29 October 1937)", "Journalist and writer")
    person("IONEILLHUGH", "Hugh", "O'Neill", "M", "FONEILLJAMES")
    ev("IONEILLHUGH", "OCCU", "1941", [1941, 9, 2], "Collins Barracks, Cork, Ireland", "He married his cousin's daughter Catherine Kickham to Robert McCarthy at Cahir, 2 September 1941 (The Nationalist, 17 September 1941)", "Priest; army chaplain")
    note("IONEILLHUGH", "The priest whose name was hard to read in the 1941 Cahir marriage register is this man: Rev. Hugh O'Neill, C.F., cousin of the bride.")
    person("IONEILLBROTHER", "Rev. Brother E. B.", "O'Neill", "M", "FONEILLPHILIP")
    note("IONEILLBROTHER", "A Christian Brother: at Athy in 1911 (" + OBIT + ") and at O'Connell Schools, Dublin, in 1940 (The Nationalist, 1 June 1940). The 1911 report gives no initials; the two are taken to be the same man.")
    person("IONEILLPHILIP_JR", "Philip", "O'Neill", "M", "FONEILLPHILIP")
    note("IONEILLPHILIP_JR", "Son, of Killeagh, in 1911 (" + OBIT + "). Philip and Mrs O'Neill of Killeagh were at Brigid Kickham's funeral in 1940 (Southern Star, 1 June 1940).")
    person("IONEILLPATRICK_PH", "Patrick", "O'Neill", "M", "FONEILLPHILIP")
    note("IONEILLPATRICK_PH", "Son, of Midleton, in 1911 (" + OBIT + ").")
    note("IONEILLEDMUND", "Peter O'Neill Crowley of Ballymacoda, killed at Kilclooney Wood on 31 March 1867, was a relative: Edmund's grandson wrote in 1933 of his father James as the 'kinsman' of the dead man (The Liberator, Tralee, 4 February 1933). How they were related is not stated. Edmund is buried in the Hill Cemetery at Ballymacoda, O'Neill Crowley's home parish, which points the same way.")
    note("IONEILLKATE", "Confirmed as Philip O'Neill's sister by the report of his funeral (" + OBIT + "), where Mrs B. Kickham of Youghal, her daughter, is named as his niece.")
    # Kickham
    pk = "I262552054140"
    note(pk, "Waterford News, 5 May 1950, page 6: a native of Castlejohn, managing director of J. Donohoe, Ltd, whose father 'was a cousin of Charles J. Kickham, author and poet'. This supports the descent in this tree, where John Kickham's grandfather Thomas and the novelist's grandfather Charles Joseph were brothers.")
    note(pk, "His death on 30 April 1950 is confirmed by the notice in the Irish Independent, 1 May 1950. The probate date of 23 January 1950 in the tree must therefore be wrong, probably for 1951.")
    person("IKICKHAMBETTY", "Mary (Betty)", "Kickham", "F", "F3")
    P["IKICKHAMBETTY"]["aka"] = ["Sister M. Eucharia"]
    ev("IKICKHAMBETTY", "BIRT", "abt 1917", [1917, 0, 0], None, "Aged 9 in the 1926 census return, where she is 'Mary'")
    ev("IKICKHAMBETTY", "OCCU", "1940", [1940, 5, 20], "Rathfarnham Abbey, Dublin, Ireland", "Her mother's obituary, The Nationalist (Clonmel), 1 June 1940", "Loreto nun, as Sister M. Eucharia")
    note("IKICKHAMBETTY", "The youngest daughter. As Betty Kickham of Abbey House, a pupil of the Loreto Convent, she was commended in a national essay competition in May 1932 (Irish Press, 3 May 1932). Taking the 'Mary' of 1926, Betty and Sister Eucharia as one girl is an inference from the order of the children.")
    note("I262552054144", "Known as Lia. Her mother's obituary of June 1940 already calls her Madam van Hengel (The Nationalist, 1 June 1940), before the marriage dated 1 March 1941 in the tree, so that date needs checking.")
    # Kilfinane
    m = F["F50"]["events"][0]
    m["place"] = "St John's Cathedral, Limerick, Ireland"
    m["note"] = "Cork Examiner, 8 February 1896, page 1: at St John's Cathedral, Limerick, by the Rev. Robert Fitzgerald, cousin of the bride, Thomas P. McCarthy, Kilfinane, to Nora, only daughter of the late Maurice Fitzgerald, Mortalstown. The tree had Kilfinane as the place"
    note("I262553311260", "Cork Constitution, 22 September 1857, page 1: a Eugene Byrne of Bridgefield, Kilworth, offered himself as High Constable and cess collector for Condons and Clangibbon, having been 'officially connected' with the district for fourteen years; the same paper of 11 February 1854 has him re-elected rate collector. Probably this man, but his address elsewhere is Graigue. The printed letter seems to be dated 1867, though the archive files the paper under 1857.")
    LOG.append("The O'Neills of Killeagh: Philip was Head Centre of the Killeagh Fenians in 1867 and his funeral report of 1911 proves that Kate O'Neill Ahern was his sister. James of Kinsale (d. 24 October 1922) and his sons Eamonn, Philip and Hugh added, with Norah Walsh, three more sons of Philip, and John of South Boston as a possible brother. Betty Kickham added. Thomas McCarthy and Nora Fitzgerald were married at St John's Cathedral, Limerick, not Kilfinane.")


def oneill_ballymacoda_22dec2026(d):
    """The Ballymacoda lead for Edmund O'Neill's parents. Runs once."""
    if any("Aughavine" in n for n in d["notes"].get("IONEILLEDMUND", [])):
        return
    note("IONEILLEDMUND", "A lead for his parents (22 Dec 2026, tentative): the O'Neills of Aghavine and Ballydaniel, near Ballymacoda. A list of tenant farmers calling a meeting of the Tenant League (Cork Examiner, 13 November 1850, page 1) has 'Philip O'Neil, Aughavine', 'Philip O'Neill, Ballydaniel' and 'James Neil Warren'. Aghavine is where Peter O'Neill Crowley was born in 1832, in his mother's family, and Edmund's family called Crowley a kinsman. Edmund called his eldest known son Philip, with a Philip Neile as godfather, and is said to be buried at Ballymacoda. Mr and Mrs Gumbleton, cousins at his son's funeral in 1911, fit this too: Hanna O'Neill, daughter of the late James O'Neill of Cooladeri, Ballymacoda, had married James Gumbleton of Ballydaniel in 1885 (Cork Examiner, 22 April 1885). If so, he was perhaps a son of a Philip O'Neill of Aghavine. The other tree that makes him a son of a Philip O'Neill gives a birthplace at Aghada instead. No record yet names his parents. To check: the tithe books for Aghavine, the Ballymacoda baptisms, and the Rev. William Rice's Memoir of Rev. Peter O'Neill (Cork, 1900).")
    LOG.append("A lead for Edmund O'Neill's parents: the O'Neill farmers of Aghavine and Ballydaniel, Ballymacoda, the mother's family of Peter O'Neill Crowley. Not yet proved, so no parents added.")


def gamble_daniel_22dec2026(d):
    """Thomas and Stephen Gamble of Cullinagh in the newspapers; Elizabeth Prudence Daniel's death. Runs once."""
    P = d["people"]
    e = "IDANIELELIZP1900"
    if any(x["type"] == "DEAT" for x in P[e]["events"]):
        return
    P[e]["given"] = "Elizabeth Prudence"
    src = "Munster Express, 15 July 1949, page 8; death notice, Irish Independent, 9 July 1949, page 1"
    P[e]["events"] += [
        {"type": "DEAT", "label": "Death", "date": "8 Jul 1949", "sort": [1949, 7, 8], "place": "Kilkenny, Ireland", "note": src + ": at the county hospital, Kilkenny, aged 49; of Raheenarran, unmarried. Her brothers and a sister survived her"},
        {"type": "BURI", "label": "Burial", "date": "10 Jul 1949", "sort": [1949, 7, 10], "place": "Piltown, Kilkenny, Ireland", "note": src + ": service by the Rev. T. H. C. McFall"}]
    note("IDANIELWILLIAMP1858", "Won prizes for horses and a bull at local shows, 1897 to 1901: second for the brood mare Nancy Brown in September 1897 (Munster Express, 11 September 1897, page 8), and first for the bull May Boy in 1901 (Munster Express, 14 September 1901, page 8).")
    t = "The bible's account of the other branch is borne out by newspapers. Richard Gamble wrote that the Thomas and Stephen of his own day came from William, the second son. Thomas Gamble of Cullinagh was elected a coroner for Co. Waterford in August 1832 (Tralee Mercury, 11 August 1832, page 4) and held inquests until his death at Kilmeaden in November 1849 (Cork Examiner, 19 November 1849, page 3). In August 1838 he and Stephen were attacked and beaten on the way home from Carrick fair, with the Langleys of Ballyduff, whose eviction of a tenant was the cause (Cork Constitution, 23 August 1838). Stephen's part of Cullinagh, 174 acres, was sold in the Incumbered Estates Court on 11 May 1855 for 3,300 pounds (Freeman's Journal, 12 May 1855, page 4). It was held on a lease 'renewable for ever', which matches the bible's 1695 lease 'and that forever'."
    note("IGAMBLEWILLIAM_C", t)
    note("I262557103200", t)
    LOG.append("Thomas Gamble the coroner (d. November 1849) and Stephen Gamble, of the junior Cullinagh branch, found in the newspapers; they support the Cullinagh bible's pedigree. Elizabeth Prudence Daniel d. 8 July 1949.")


def ahern_strand_22dec2026(d):
    """The Aherns of Strand Street, Youghal, in the newspapers. Runs once."""
    k = "I262553312930"
    if any("The Baths" in n for n in d["notes"].get(k, [])):
        return
    note(k, "Newspapers under other spellings (22 Dec 2026). In July 1886 Michael Ahearn of Strand Street advertised 'comfortable apartments and two detached cottages' facing the sea (Cork Constitution, 3 July 1886, page 9). In April 1893 Michael Ahern of Strand Street sold the whole contents of a house with a drawing room, dining room, three sitting rooms and eight bedrooms, because it was being sub-let (Cork Examiner, 26 April 1893, page 2). By August a Mrs or Miss O'Connor had it open as Strand House, 'late Ahern's' (Cork Examiner, 21 August 1893, page 2). This is probably our Michael: the family lived in Strand Street in 1882 and Patrick Kickham sold property there in 1917. A firm of boat builders called Michael Ahern and Son was in the same street, though, so another Michael is possible.")
    note(k, "A probable brother: Daniel Ahern, carpenter and boat builder, of The Baths, Strand Street. The 1901 census has him at 13 Strand Street, aged 69, with his wife Mary, 67, and children Margaret, 30, Norah, 28, Bridget, 26, Daniel, 25, a carpenter, Ellie, 23, and John, 21. The family kept the hot sea-water baths, let lodgings and hired out boats from at least 1892 to 1917. The reason to connect him is that 'the Misses Ahearne, Youghal' are listed among the cousins at the funeral of Michael's daughter Brigid Kickham in 1940 (The Nationalist, Clonmel, 1 June 1940), and the unmarried Miss Aherns of the Baths fit. Not proved, so he has not been added to the tree. Daniel's marriage or death record could name his father; if it says Michael Ahern, farmer, that would settle it.")
    LOG.append("The Aherns of Strand Street, Youghal: Michael's seaside lodging house (1886-93) and a probable brother, Daniel, boat builder and keeper of the hot baths.")


def oneill_boston_22dec2026(d):
    """Massachusetts registers prove John O'Neill of Boston, and find a second emigrant brother, Thomas. Runs once."""
    P, F = d["people"], d["families"]
    if "FONEILLBOSTON" in F:
        return
    BO, SB, KIL = "Boston, Massachusetts, USA", "South Boston, Massachusetts, USA", "Killeagh, Cork, Ireland"
    DR = "Massachusetts death register, Boston, 1877, page 214, no. 5728 (Ancestry 2101/5522992; image read 22 Dec 2026)"
    TD = "Return of a death, City of Somerville, 1909, no. 833 (Ancestry 2101/2554154; image read 22 Dec 2026)"
    TM = "Massachusetts marriage register, Boston, 18 April 1872 (Ancestry 2511/6435925; image read 22 Dec 2026)"
    JM = "Massachusetts marriage register, Boston, 21 September 1869 (Ancestry 2511/6884132; image read 22 Dec 2026)"
    C80 = "1880 United States census, 126 Broadway, Boston (Ancestry 6742/44081404, index)"

    def person(pid, given, surname, sex, famc=None):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [famc] if famc else [], "fams": [], "events": [], "media": [], "aka": [], "cites": []}
        if famc: F[famc]["chil"].append(pid)

    def ev(pid, t, label, date, sort, place, note_, value=None):
        x = {"type": t, "label": label, "date": date, "sort": sort, "note": note_}
        if place: x["place"] = place
        if value: x["value"] = value
        P[pid]["events"].append(x)

    def fam(fid, h, w, date, sort, place, note_):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": [], "events": [{"type": "MARR", "label": "Marriage", "date": date, "sort": sort, "place": place, "note": note_}]}
        P[h]["fams"].append(fid); P[w]["fams"].append(fid)

    j = "IONEILLJOHN_BOSTON"
    for x in P[j]["events"]:
        if x["type"] == "DEAT":
            x["place"] = "543 First Street, South Boston, Massachusetts, USA"
            x["note"] = DR + "; Cork Examiner, 29 October 1877, page 2"
    ev(j, "BIRT", "Birth", "abt Apr 1841", [1841, 4, 0], KIL, "Aged 36 years 6 months in October 1877; 28 at marriage in September 1869. The Cork Examiner says he was of Killeagh")
    ev(j, "OCCU", "Occupation", "21 Sep 1869", [1869, 9, 21], BO, JM, "Stone cutter")
    ev(j, "OCCU", "Occupation", "6 Oct 1877", [1877, 10, 6], SB, DR, "Storekeeper")
    person("IOCONNORELLEN", "Ellen", "O'Connor", "F")
    ev("IOCONNORELLEN", "BIRT", "Birth", "abt 1840", [1840, 0, 0], "Ireland", "Aged 29 in September 1869; parents William and Joanna")
    fam("FONEILLBOSTON", j, "IOCONNORELLEN", "21 Sep 1869", [1869, 9, 21], BO, JM + ". Married by the Rev. Wm J. Corcoran")
    d["notes"][j] = [n for n in d["notes"].get(j, []) if not n.startswith("A possible brother, not proved")]
    note(j, "Proved as Kate's and Philip's brother, 22 Dec 2026. The Boston death register for 6 October 1877 has John O'Neil, storekeeper, 543 First Street, married, aged 36 years 6 months, born in Ireland, son of Edmond and Mary. The date and street are those the Cork Examiner gave for John O'Neill of Killeagh, the companion of Peter O'Neill Crowley. His marriage in 1869 also names his parents as Edmund and Mary. With James's son's statement of 1933 that his father was 'brother of two of the survivors of Kilclooney Wood', this makes Philip and John the two brothers. The register gives the cause of death as 'alcoholismus' and pleurisy; the newspaper did not mention it.")
    note(j, "His four children are not yet identified. A John O'Neil was born in Boston on 4 December 1873 to a John and Ellen, but the index gives no maiden name and there were many couples of that name.")

    t = "IONEILLTHOMAS1842"
    person(t, "Thomas", "O'Neill", "M", "FONEILLED")
    ev(t, "BAPM", "Baptism", "13 Dec 1842", [1842, 12, 13], KIL, "Killeagh Catholic register: Thomas, son of Edmund Neile and Mary Mcarthy (Ancestry 61039/6043699, index)")
    ev(t, "OCCU", "Occupation", "18 Apr 1872", [1872, 4, 18], BO, TM, "Labourer")
    ev(t, "OCCU", "Occupation", "1880", [1880, 6, 1], "126 Broadway, South Boston, Massachusetts, USA", C80, "Carpenter")
    ev(t, "OCCU", "Occupation", "5 Nov 1909", [1909, 11, 5], "Somerville, Massachusetts, USA", TD, "Saw mill hand")
    ev(t, "DEAT", "Death", "5 Nov 1909", [1909, 11, 5], "31 Kingston Street, Somerville, Massachusetts, USA", TD + ". Heart disease; died suddenly. Informant Mrs Nora O'Neill")
    ev(t, "BURI", "Burial", "8 Nov 1909", [1909, 11, 8], "St Paul's Cemetery, Arlington, Massachusetts, USA", TD)
    person("ICONDONHONORA", "Honora (Nora)", "Condon", "F")
    ev("ICONDONHONORA", "BIRT", "Birth", "abt 1847", [1847, 0, 0], "Ireland", "Aged 25 in April 1872; parents Simon and Margaret")
    ev("ICONDONHONORA", "RESI", "Residence", "Nov 1909", [1909, 11, 5], "31 Kingston Street, Somerville, Massachusetts, USA", TD)
    fam("FONEILLTHOMAS", t, "ICONDONHONORA", "18 Apr 1872", [1872, 4, 18], BO, TM)
    for pid, g, sx, tp, lab, date, sort, n in [
        ("IONEILLMARGARET1876", "Margaret", "F", "BIRT", "Birth", "abt 1876", [1876, 0, 0], C80 + ": aged 4"),
        ("IONEILLEDWARDPHILIP", "Edward Philip", "M", "BIRT", "Birth", "abt 1878", [1878, 0, 0], "Aged 29 at marriage in November 1907; 3 in 1880; baptised in South Boston in 1879 (Ancestry 61585/1282160, index)"),
        ("IONEILLJAMES1879", "James", "M", "BIRT", "Birth", "abt 1879", [1879, 0, 0], C80 + ": aged 1"),
        ("IONEILLTHOMAS1881", "Thomas", "M", "BIRT", "Birth", "25 Nov 1881", [1881, 11, 25], "Baptised 29 November 1881, South Boston (Ancestry 61585/131617474 and 131634957, index)"),
        ("IONEILLCATHERINE1883", "Catherine", "F", "BAPM", "Baptism", "12 Sep 1883", [1883, 9, 12], "Ancestry 61585/131618507, index")]:
        person(pid, g, "O'Neill", sx, "FONEILLTHOMAS")
        ev(pid, tp, lab, date, sort, SB, n)
    person("IOCONNORMARY1907", "Mary", "O'Connor", "F")
    fam("FONEILLEDWARDPH", "IONEILLEDWARDPHILIP", "IOCONNORMARY1907", "27 Nov 1907", [1907, 11, 27], "Somerville, Massachusetts, USA", "Massachusetts marriage register; parents Thomas O'Neill and Norah Condon (Ancestry 2511/4531704, index)")
    note(t, "Found 22 Dec 2026. The Somerville death return names his parents in full, Edmund O'Neill and Mary McCarthy, and his wife Nora. He is the Thomas baptised at Killeagh on 13 December 1842. The 1872 Boston marriage has the same father and mother, and his son Edward Philip's marriage at Somerville in 1907 names Norah Condon as the mother, which joins the South Boston family to the Somerville death. He gave his age low, as many did: 28 in 1872 (he was 29), 36 in 1880 and 62 at death (he was 66).")
    LOG.append("Two O'Neill brothers proved in Massachusetts: John of South Boston, the Fenian (died 6 October 1877), and Thomas of Somerville (1842-1909), sons of Edmund O'Neill and Mary McCarthy. Thomas's wife, five children and a daughter-in-law added.")


def familysearch_deeds_22dec2026(d):
    """Deeds found through FamilySearch full text: Ralph at Milltown, Captain Thomas, and Eliza Gamble's family. Runs once."""
    P, F = d["people"], d["families"]
    if "IGAMBLEFRANCIS" in P:
        return
    CUL = "Cullinagh, Kilmeaden, Waterford, Ireland"
    D77 = "Recital in a deed of 4 November 1876, registered 1877 (Registry of Deeds, FamilySearch 3Q9M-CSK3-3SDQ-K, transcript)"
    D75 = "Post-nuptial settlement, 25 January 1875 (Registry of Deeds, registered 8 February 1875, no. 92; FamilySearch 3Q9M-CSK3-4SXL-4, image read)"
    r = "I262558352597"
    P[r]["events"].append({"type": "RESI", "label": "Residence", "date": "bef Jun 1748", "sort": [1748, 6, 28], "place": "Milltown, Knocktopher barony, Kilkenny, Ireland",
        "note": "Probably this Ralph. Lease from George Nixon to John Tovey, 28 June 1748, of Milltown and Mocully, 612 plantation acres, 'as the same was lately held by Ralph Kennington' (Registry of Deeds, registered February 1748/9; FamilySearch 3Q9M-CSNH-WG2Z, image read)"})
    note(r, "Probably this Ralph, 22 Dec 2026: on 28 June 1748 George Nixon of Newtown, Co. Wexford, leased the towns and lands of Milltown and Mocully, in the barony of Knocktopher, to John Tovey of Lismatigue, 'in as full and ample manner as the same was lately held by Ralph Kennington'. The rent was £90 a year. The lease says 612 plantation acres, but deeds of 1703 and 1761 give 170 acres with 200 acres of common, so much of it was rough ground. George Nixon was also sued with Ralph Kennington in the Exchequer in 1733, so the Exchequer defendant and the Milltown tenant were surely the same man. No other Ralph Kennington is known in Kilkenny then, but no record ties this one to Rathkieran by name.")
    t = "I262558356274"
    note(t, "Captain Thomas Kennington, 13 June 1657: he sold to Edmond Leach of Dublin, for £330, 400 acres in the barony of Cremorne, Co. Monaghan. The land had been allotted to him 'in Colonel John Foulkes's Regiment for his service in Ireland', with arrears he had bought from other officers and soldiers (recited in Leach's deed to Sir John Cole, 19 May 1662; FamilySearch 3Q9M-CSL4-2QJH-W, image read 22 Dec 2026). Eleven months later Leach and Thomas Kennington were sued together with Arthur Weldon, Thomas's landlord. So Captain Thomas and the Belturbet merchant of October 1657 were very probably one man. Whether he was also the minister is still not proved.")
    fr, wm = "IGAMBLEFRANCIS", "IGAMBLEWILLIAM1874"
    for pid, g, s, x in ((fr, "Francis", "Gamble", "M"), (wm, "William", "Gamble", "M"), ("ITHOMPSONJANE1875", "Jane", "Thompson", "F")):
        P[pid] = {"id": pid, "given": g, "surname": s, "sex": x, "famc": [], "fams": [], "events": [], "media": [], "aka": [], "cites": []}
    P[fr]["events"] += [{"type": "RESI", "label": "Residence", "date": "31 May 1855", "sort": [1855, 5, 31], "place": CUL, "note": "Joint grantee of Cullinagh from Lord Doneraile, with Stephen and Richard Gamble and Robert Gunston. " + D77},
        {"type": "WILL", "label": "Will", "date": "24 May 1873", "sort": [1873, 5, 24], "note": "Left his property to his son William. " + D77},
        {"type": "DEAT", "label": "Death", "date": "3 May 1874", "sort": [1874, 5, 3], "note": D77}]
    P[wm]["events"].append({"type": "RESI", "label": "Residence", "date": "25 Jan 1875", "sort": [1875, 1, 25], "place": CUL, "note": D75})
    F["FGAMBLEFRANCIS"] = {"id": "FGAMBLEFRANCIS", "husb": fr, "wife": None, "chil": ["IGAMBLEELIZA1845", wm], "events": []}
    F["FGAMBLEWILLIAM1875"] = {"id": "FGAMBLEWILLIAM1875", "husb": wm, "wife": "ITHOMPSONJANE1875", "chil": [], "events": [{"type": "MARR", "label": "Marriage", "date": "bef 25 Jan 1875", "sort": [1875, 1, 24], "note": D75 + ". Her portion was £400"}]}
    P[fr]["fams"].append("FGAMBLEFRANCIS")
    for c in ("IGAMBLEELIZA1845", wm): P[c]["famc"].append("FGAMBLEFRANCIS")
    P[wm]["fams"].append("FGAMBLEWILLIAM1875"); P["ITHOMPSONJANE1875"]["fams"].append("FGAMBLEWILLIAM1875")
    note("IGAMBLEELIZA1845", "Her father Francis Gamble is now identified, 22 Dec 2026. He was one of the three Gambles to whom Lord Doneraile granted Cullinagh in 1855, with Stephen and Richard. He made his will on 24 May 1873 and died on 3 May 1874. When his heir William settled the farm in January 1875, the other parties included Richard Kennington of Bessborough, farmer and blacksmith, with his wife Elizabeth; Richard Power of the Black Bog, farmer, with his wife Anne; and Joseph Thompson, baker, of John Street, Waterford, with his wife Sarah. Anne Power and Sarah Thompson were probably Eliza's sisters, with claims on the farm under their father's will. The deed does not say so.")
    note("I262558570926", "Two Sarahs may be mixed here (22 Dec 2026). A deed of January 1875 has a Joseph Thompson, baker, of John Street, Waterford, with his wife Sarah, who seems to be a daughter of Francis Gamble. This Sarah, Richard's daughter, was reported in 1863 as marrying John Thompson of Cullenagh, on 23 July, and her children's baptisms say John too. The marriage of 25 July 1863 to Joseph may therefore be the other Sarah's. The marriage register should settle it; nothing has been changed yet.")
    LOG.append("Deeds: Ralph Kennington lately tenant of 612 acres at Milltown, Knocktopher (1748); Captain Thomas Kennington sold his Monaghan land to Edmond Leach (1657); Francis Gamble of Cullinagh (d. 3 May 1874), Eliza Kennington's father, and his son William added.")


def josias_dublin_23dec2026(d):
    """Josias Kennington's children in the register of St Nicholas Within, Dublin (found by John). Runs once."""
    P, F, J = d["people"], d["families"], "I262558356155"
    if "IKENTHEOBALD1689" in P:
        return
    CH = "St Nicholas Within, Dublin, Ireland"
    SRC = "Register of St Nicholas Within, Dublin, printed p. %s (irishgenealogy.ie, nicholaswithin-japmd11-bur-%s, page read 23 Dec 2026): '%s'"
    for pid, g, sx, tp, lab, date, sort, n in [
        ("IKENTHEOBALD1689", "Theobald", "M", "BURI", "Burial", "7 Oct 1689", [1689, 10, 7], SRC % ("196*", "14", "Theobald, son of the Rev. Mr. Josias Kenington")),
        ("IKENDEBORAH1690", "Deborah", "F", "BURI", "Burial", "15 Feb 1690", [1690, 2, 15], SRC % ("196*", "14", "Deborah Kennington daughter of Josias Kennington") + ". Listed under 1689, old style"),
        ("IKENCATHERIN1690", "Catherine", "F", "BIRT", "Birth", "13 Mar 1690", [1690, 3, 13], "Ireland, Select Births and Baptisms (Ancestry 2533/4001574): Catherin Kennington, baptised 20 March 1690. The index names no parents"),
        ("IKENJANE1690", "Jane", "F", "BURI", "Burial", "30 Jul 1690", [1690, 7, 30], SRC % ("197*", "15", "Jane Kennington daughter of Josias Kennington")),
        ("IKENJANE1692", "Jane", "F", "BURI", "Burial", "12 Jun 1692", [1692, 6, 12], SRC % ("198*", "16", "Jane, daughter of the Rev. Josias Kennington")),
        ("IKENTHOMAS1694", "Thomas", "M", "BURI", "Burial", "21 Jan 1694", [1694, 1, 21], SRC % ("198*", "16", "Thomas, son of the Rev. Josiah Kennington") + ". Listed under 1693, old style")]:
        P[pid] = {"id": pid, "given": g, "surname": "Kennington", "sex": sx, "famc": ["F78"], "fams": [], "events": [{"type": tp, "label": lab, "date": date, "sort": sort, "place": CH, "note": n}], "media": [], "aka": [], "cites": []}
        F["F78"]["chil"].append(pid)
    P[J]["events"].append({"type": "RESI", "label": "Residence", "date": "1689-1694", "sort": [1689, 10, 7], "place": CH, "note": "Five of his children were buried in this parish, October 1689 to January 1694"})
    note(J, "Five of his children were buried at St Nicholas Within, Dublin, between October 1689 and January 1694: Theobald, Deborah, two called Jane, and Thomas. The first page was found by John McCarthy on 23 Dec 2026. A Catherine Kennington born there on 13 March 1690 was very probably his too, but the index names no parents. Burial pages for March 1686 to August 1699 were read; there are no other Kenningtons.")
    note("I262558352597", "A caution about Josias as his father, 23 Dec 2026. Ralph was said to be 77 when he died in November 1767, which puts his birth between late 1689 and late 1690. If Catherine, born in Dublin on 13 March 1690, was Josias's daughter, Ralph cannot have been born to the same mother in that window unless he was her twin or his age was a year or more out. Ages at death were often wrong, so this weakens the theory without ending it. Ralph is not in the burial register. The baptisms need to be read.")
    LOG.append("Six children added to the Rev. Josias Kennington from St Nicholas Within, Dublin: Theobald, Deborah, Jane, Jane and Thomas (burials 1689-1694) and probably Catherine (born 1690).")


def isaac_1700_23dec2026(d):
    """The Monck-Godfrey marriage of April 1700 (page sent by John). Runs once."""
    J = "I262558356155"
    if any("Monck" in n for n in d["notes"].get(J, [])):
        return
    note(J, "Possibly this Josias: in April 1700 Captain Charles Monck and Madam Deborah Godfrey 'were married by Mr Isaac Kennington, minister' (Register of St Nicholas Without, Dublin, printed 1912, p. 86). No Isaac Kennington has been found among the Irish clergy records searched so far. Deborah Lowther, daughter of a Lord Mayor of Dublin, was the wife of William Godfrey of Bushfield, Co. Kerry, which is in Josias's parish of Kilcolman. If the bride was William's widow, she was Josias's own parishioner, and 'Isaac' is probably a misreading of his name. William's death date and her second marriage are not confirmed.")
    LOG.append("Note on the Monck-Godfrey marriage of April 1700 added to the Rev. Josias Kennington.")


def catherine_1691_23dec2026(d):
    """Catherine Kennington's baptism record (sent by John): father 'Reverand Kennington', 1691. Runs once."""
    p = d["people"].get("IKENCATHERIN1690")
    if not p or any("DU-CI-BA-155776" in (e.get("note") or "") for e in p["events"]):
        return
    e = p["events"][0]
    e["date"], e["sort"] = "13 Mar 1690/91", [1691, 3, 13]
    e["note"] = "Baptised 20 March, St Nicholas Within, Dublin, book 2, p. 11, entry 30; father 'Reverand Kennington' (irishgenealogy.ie, DU-CI-BA-155776). That index says 1691; Ancestry's (2533/4001574) says 1690. In the old calendar the year changed on 25 March, so March 1690 could mean 1691. The page itself has not been seen"
    old = "A caution about Josias as his father"
    for k, new in (("I262558352597", "Josias as his father, corrected 23 Dec 2026. Ralph was said to be 77 when he died in November 1767, which puts his birth between late 1689 and late 1690. Josias's daughter Catherine was born on 13 March of either 1690 or 1691: two indexes disagree. If 1691, Ralph could have been born to the same mother in the first half of that window, up to about June 1690. If 1690, he does not fit unless they were twins or his age was wrong. Ralph is not in the burial register. The baptism page needs to be read."),):
        d["notes"][k] = [n for n in d["notes"].get(k, []) if not n.startswith(old)]
        note(k, new)
    LOG.append("Catherine Kennington: father confirmed as the Rev. Kennington, and her birth year given as 1690/91.")


def nicholas_typescript_23dec2026(d):
    """Typed register of St Nicholas Within on FamilySearch (found by John): Catherine 1691, Mrs Jane 1712. Runs once."""
    P, J, R = d["people"], "I262558356155", "I262558352597"
    if "IKENCATHERIN1690" not in P or any("Mrs Jane" in n for n in d["notes"].get(J, [])):
        return
    e = P["IKENCATHERIN1690"]["events"][0]
    e["date"], e["sort"] = "13 Mar 1691", [1691, 3, 13]
    e["note"] = "Baptised 20 March 1691. Typed register, p. 13: 'Kennington Catherin, dau. of the Reverand Mr, born between 4 and 5 in ye morning of the 13th'. It is the last entry of the old-style year 1690, just before April 1691 (FamilySearch digital library 879027, image 20; irishgenealogy.ie DU-CI-BA-155776)"
    note(J, "The typed register of St Nicholas Within (FamilySearch digital library 879027, found by John McCarthy) says that Theobald, Deborah, both Janes and Thomas were all buried 'in church', not in the yard. Under 21 January 1693/4 it adds 'Mr Kennington's child ough to be hear': the clerk had entered Thomas too early on the page, so this is the same child, not a sixth. It calls Thomas '(1st) son', which may mean the first the clerk had recorded, not the eldest.")
    note(J, "A Mrs Jane Kennington was buried at St Nicholas Within on 17 March 1711/12. She was probably Josias's wife, as he named two daughters Jane, but she could be his mother or another relative: a Jane Kennington sued Thomas Palmer, his father's successor at Kenmare, in 1680. She is not entered in the tree as his wife. His marriage is not in this church's register, 1671-1714.")
    d["notes"][R] = [n for n in d["notes"].get(R, []) if not n.startswith("Josias as his father, corrected")]
    note(R, "Josias as his father, 23 Dec 2026: possible again. Josias's daughter Catherine was born on 13 March 1691, not 1690, so Ralph could be her older brother if he was born between about November 1689 and May 1690, which fits his age at death (77 in November 1767). The baptisms of St Nicholas Within were read from October 1683 to September 1695, except for a few entries of spring 1688, and he is not there. That does not rule him out: of Josias's children only Catherine is there, although the second Jane, buried in 1692, must have been born in 1690-92. No record names Ralph's father.")
    LOG.append("Catherine Kennington's birth corrected to 13 March 1691 from the typed register of St Nicholas Within.")


def bessborough_1802_23dec2026(d):
    """Bessborough settlement of 9 Dec 1802 and the marriage licence bond index pages. Runs once."""
    P, F, M = d["people"], d["families"], "I262557289512"
    if any("9 December 1802" in n for n in d["notes"].get(M, [])):
        return
    SRC = "Registry of Deeds, settlement of 9 December 1802, registered 30 June 1803 (FamilySearch 3Q9M-CSJW-XJL1 and 3Q9M-CSJW-XJ2F, images 224-225)"
    P[M]["events"].append({"type": "RESI", "label": "Tenant of the Earl of Bessborough, dead by December 1802", "date": "bef 9 Dec 1802", "sort": [1802, 12, 9], "place": "Bessborough estate, Kilkenny, Ireland", "note": "'The Representative of Moses Kennington at the yearly rent of £16:4'. " + SRC})
    note(M, "The first record found of this Moses, 23 Dec 2026. The Bessborough family settlement of 9 December 1802 lists the tenants of the Kilkenny estate, among them 'the Representative of Moses Kennington at the yearly rent of £16:4'. A tenant's 'representative' was his heir or executor, so Moses had died by then, which fits the tree's date of about 1795. The list does not give each tenant's townland. It proves that a Moses Kennington lived and died a generation before the three of Ballyglassoon; it does not name his father or his children.")
    note("I262557289513", "The Bessborough settlement of 9 December 1802 lists 'the Representative of Henry Brownrigg' at £37 0s 3d a year among the same tenants as the representative of Moses Kennington. So there was a Brownrigg family on the estate, as the tree's name for Moses's wife needs. Henry's relationship to Mary is not known.")
    note("ILYNDONTHOMAS1811", "The Bessborough settlement of 9 December 1802 lists 'the Representative of Jno Lyndon' at £43 a year among the Kilkenny tenants. So the holder of a Lyndon farm on the estate had been called John, and had died by then. He may have been the father or grandfather of Thomas and Richard senior of Gurtrush, but the list does not say.")
    note(M, "Possible daughters, not added: Elizabeth Kenington and Henry Mons (perhaps Morris), 1798, and Mary Kennington and James Thornton, 1803, both in the marriage licence bond index of Waterford and Lismore. The dates fit, but the index gives no parents.")
    for e in F["F41"]["events"]:
        if e["type"] == "MARR" and "Ossory and Ferns" in (e.get("note") or ""):
            e["note"] = "Marriage licence bonds index, Diocese of Ossory: Moses Kennington and Rose Deacon, 1825, entered under both surnames (images read 23 Dec 2026: FamilySearch 3QS7-L94X-BR7G and 3QSQ-G94X-18BG). The first film is labelled Ferns, but the page is headed Ossory. PROBABLE: name, date and diocese fit; Rose is shown as born about 1800."
    LOG.append("Moses Kennington (d. about 1795): first record found, as a deceased tenant in the Bessborough settlement of December 1802.")


def settlement_1904_23dec2026(d):
    """Marriage settlement of Richard Daniel and Eliza Kennington, 28 Sept 1904. Runs once."""
    T = ("The marriage settlement of Richard Daniel junior and Eliza (Lizzie) Kennington, 28 September 1904, eight days before their wedding (registered 10 October 1904; FamilySearch 3Q9M-CSK3-99NB-K, image read 23 Dec 2026). "
         "Richard Daniel senior and his wife Margaret, 'nee Leader', put into trust their farm at Dowling, 64 acres 1 rood 6 perches, held from Viscount Duncannon at £38 a year, and a house and yard in New Street, Carrick-on-Suir, let to Denis O'Kelly. "
         "The trustees were Ralph Kennington and James Kennington, both farmers of Corloughan. Charlotte Daniel of Dowling, spinster, was also a party.")
    P = d["people"]
    if any("marriage settlement of Richard Daniel" in n for n in d["notes"].get("IDANIELRICHARD1904", [])):
        return
    for k in ("IDANIELRICHARD1904", "I262557103919", "IDANIELRICHARDSR", "IDANIELMARGARET_DW", "I262557081310"):
        assert k in P, k
        note(k, T)


def fulltext_deeds_23dec2026(d):
    """Will calendars of 1905 and 1912, deeds of 1826, 1908 and 1910 (FamilySearch full text). Runs once."""
    P = d["people"]; RA, RI, RO, JO, HA = "I262557081310", "IKENRICHARD1843", "I262557289518", "I262557103933", "IPOWERANNEHANNAH"
    if any("Probate of his will" in n for n in d["notes"].get(RA, [])):
        return
    for e in P[RA]["events"]:
        if e["type"] == "DEAT":
            e["date"], e["sort"] = "21 Sep 1905", [1905, 9, 21]
            e["note"] = "Calendar of wills, Ireland, 1905 (FamilySearch 33SQ-GTMX-DP4, image read 23 Dec 2026). The tree had 23 September, the day of his burial"
    note(RA, "Probate of his will was granted at Kilkenny on 27 October 1905 to the Reverend Thomas E. Winder and the Reverend George W. Greene; effects £455 7s 11d (will calendar 1905, no. 67). 'Late of Corlohan, County Kilkenny, farmer, who died 21 September 1905'. The will itself is not known to survive.")
    note(RI, "Administration of his estate was granted at Kilkenny on 4 July 1912 to Ralph Kennington, blacksmith, his son; effects £72. The calendar gives 10 September 1910 as the date of death; the civil register says 11 September (will calendar 1912, no. 44; FamilySearch 33S7-9TMC-T2V, image read 23 Dec 2026).")
    note(RO, "Possibly this Robert: a Robert Kennington witnessed a lease of 13 March 1826 from Daniel Osborne of Kilmoliver, Co. Kilkenny, Esq., to Simon Blunden, and its memorial, sworn in February 1829 (registered December 1829; FamilySearch 3Q9M-CSJW-4969-G and 3Q9M-CSJW-496S-V, images 37-38, second page's image read 23 Dec 2026). It is the first record found of any Robert Kennington in Kilkenny in that generation. It gives no age or parents.")
    note(JO, "On 11 July 1908 he charged his farms with a debt of £68 at five per cent, owed to James Walsh junior of Templeorum, merchant, and due on 1 December 1908. They were 41 acres 1 rood 8 perches at Ballygown (Ballygowan) and 5 acres 3 roods 28 perches at Dowling, held from the Earl of Bessborough as judicial tenancies (registered 20 July 1908; FamilySearch 3Q9M-CS5H-9SMZ-D, image read 23 Dec 2026).")
    note(HA, "On 13 January 1910 'Hannah Kennington, married woman, of Ballygown' and Robert Power of Rabeenin, farmer, made a deed with the Very Rev. Thomas E. Winder and the Rev. George W. Greene, 'the Trustees'. It charged the land at Ballygown and Dowling with £50 and interest (registered 25 January 1910; FamilySearch 3Q9M-CSJ4-KS3D-3, image read 23 Dec 2026). The same two clergymen were the executors of her father-in-law Ralph in 1905, so the £50 may have come from his estate. Robert Power was probably her brother.")
    LOG.append("Ralph Kennington of Corloughan: date of death corrected from 23 to 21 September 1905 (will calendar); 23 September was his burial.")


def violet_23dec2026(d):
    """Violet (d. 1939) is the Ellen of the 1926 census: the burial list has 'Eleanor Violet'. Runs once."""
    V = "IKENELLEN1919"
    p = d["people"].get(V)
    if not p or any("Eleanor Violet" in n for n in d["notes"].get(V, [])):
        return
    p["given"], p["aka"] = "Eleanor Violet", ["Violet", "Ellen"]
    d["notes"][V] = [n for n in d["notes"].get(V, []) if not n.startswith("PROBABLY the same person as Violet") and "'Jamie' may be a nickname" not in n]
    note(V, "Known as Violet. The 1926 census enters her as Ellen, aged 7, and the Piltown burial list as 'Eleanor Violet Kennington (19 yrs), The Avenue', buried on 30 March 1939 (Jim Kennington's notes). The Munster Express of 31 March 1939 calls her Violet and names James as her father. The three records agree on her age and home, so they are one person. Settled 23 Dec 2026.")
    for e in p["events"]:
        if e["type"] == "BURI":
            e["date"], e["sort"] = "30 Mar 1939", [1939, 3, 30]
            e["note"] = "Burial list in Jim Kennington's notes; the Munster Express, 31 March 1939, says Graigueavine Cemetery, on a Thursday"
    LOG.append("Ellen Kennington (born about 1919) and Violet (died 1939) confirmed as one person, Eleanor Violet, from the burial list; burial dated 30 March 1939.")


def john_answers_23dec2026(d):
    """John's answers after the link review: one removal, three merges, Ballinvrana. Runs once."""
    P, F = d["people"], d["families"]
    W = "I262558357977"
    if W in P:
        for f in F.values():
            f["chil"] = [c for c in f["chil"] if c != W]
        del P[W]
        d["notes"].pop(W, None)
        LOG.append("William Kennington, baptised in Middlesex in 1720, removed: the parents he was attached to were dead by 1649 (John agreed, 23 Dec 2026).")
    EL, GR, MI = "I262553312193", "I262553312194", "I262553312201"
    merge_person(d, "I262562602028", EL, "Eliza Fitzgerald, baptised 13 October 1835, merged with Eliza Anne: the same date and the same parents (Catholic register index: Maurice Fitzgerald and Mary Gubbins).")
    merge_person(d, "I262562601902", GR, "Grace Fitzgerald, baptised 29 March 1839, merged with Grace Agnes: the same date and the same parents (Catholic register index: Maurice Fitzgerald and Mary Gubbins).")
    X = "I262552702876"
    if X in P and "F17" in F and "F49" in F:
        F["F17"]["chil"] = [c for c in F["F17"]["chil"] if c != X]
        P[X]["famc"] = []
        merge_person(d, X, EL, "The 'Eliza Anne' with no surname or dates, once shown as a daughter of Maurice Fitzgerald the younger and Kate Byrne, was this Eliza Anne, his sister. Both entries had the same marriage, 27 November 1867, and the husband there is James Hurley; this Eliza Anne was Eliza Hurley in 1901 and 1911. A daughter of Maurice and Kate could not have married in 1867: they married in 1870, and the notice of Norah's wedding calls her Maurice's only daughter (Cork Examiner, 8 February 1896).")
        own = [e for e in P[EL]["events"] if e["type"] == "MARR"]
        if own:
            F["F49"]["events"][0]["note"] = own[0].get("note", "")
            P[EL]["events"] = [e for e in P[EL]["events"] if e["type"] != "MARR"]
    if MI in P and not any("Ballinvana" in n for n in d["notes"].get(MI, [])):
        note(MI, "'Ballinvrana', his birthplace, is taken to be Ballinvana, in the parish of Athneasy: four of his brothers and sisters (Margaret, Mary Teresa, William and Edward, 1843-48) are recorded there. Ballinvreena, about four kilometres away, is the other possibility: his brother Thomas died there in 1920.")


def hurley_23dec2026(d):
    """Eliza Anne Fitzgerald's husband was William Hurley, son of James: the tree had the father as the husband. Runs once."""
    P, F = d["people"], d["families"]
    JA, WI, EL = "I262552702972", "I262823560074", "I262553312193"
    if WI in P or "F49" not in F:
        return
    P[WI] = {"id": WI, "given": "William", "surname": "Hurley", "sex": "M", "famc": ["FHURLEYJAMES"], "fams": ["F49"],
             "events": [{"type": "DEAT", "label": "Death", "date": "bef 31 Mar 1901", "sort": [1901, 3, 30], "note": "Eliza was a widow in the 1901 census"}], "media": []}
    F["F49"]["husb"] = WI
    F["FHURLEYJAMES"] = {"id": "FHURLEYJAMES", "husb": JA, "wife": None, "chil": [WI], "events": []}
    P[JA]["fams"] = ["FHURLEYJAMES"]
    old = [n for n in d["notes"].get(EL, []) if "the husband there is James Hurley" in n]
    for n in old:
        d["notes"][EL].remove(n)
    note(EL, "The 'Eliza Anne' with no surname or dates, once shown as a daughter of Maurice Fitzgerald the younger and Kate Byrne, was this Eliza Anne, his sister. Both entries had the same marriage, 27 November 1867. A daughter of Maurice and Kate could not have married in 1867: they married in 1870, and the notice of Norah's wedding calls her Maurice's only daughter (Cork Examiner, 8 February 1896).")
    note(EL, "Her husband was William Hurley, not James. The marriage index (Ireland, Select Marriages, FHL film 101520, cn 42; both entries read 23 Dec 2026) has William Hurley, single, father James Hurley, marrying Elizabeth 'Fitzgrald', single, father Maurice, on 27 November 1867. The tree had taken the groom's father for the groom.")
    note(EL, "In 1901 she was a widow of 64 living on house property at 55 William O'Brien Street, Tipperary, with her daughters Nora, 24, and Margaret, 22. In 1911 she was at 3 Dunlicky Road, Kilkee, aged 75, with Nora Gubbins Hurley and Margaret Gubbins Hurley; three of her six children were living. The daughters carry the surname of Eliza's mother, Mary Teresa Gubbins, which confirms that Mrs Hurley was this Eliza Anne.")
    LOG.append("Eliza Anne Fitzgerald's husband (I262553312193) corrected from James Hurley to William Hurley, James's son, from the 1867 marriage index (23 Dec 2026).")


def shows_23dec2026(d):
    """Show prizes, the Blackbog races and the Carrigan case, from the newspapers (23 Dec 2026)."""
    note("I262552727415", "First prize for the best boar (white breed) in the Waterford bacon curers' class at the Iverk show, open to counties Kilkenny and Waterford (Munster Express, 14 September 1901, page 8).")
    note("IKENRALPH1839", "Prizes at the Iverk show, as Ralph Kennington of Ballyglassoon: second for a cow in calf and third for a heifer calf, 1901; third for a heifer calf, 1902; second for a heifer calf, 1904, with a cow highly commended (Munster Express, 14 September 1901, 6 September 1902 and 10 September 1904; Waterford News, 9 September 1904).")
    note("I262553184620", "'The notorious Carrigan' of the 1890 report was very probably Patrick Carrigan of Grannagh, near Kilmacow, boycotted from 1884 for taking a farm from which the O'Hara family had been evicted (Munster Express, 13 September 1884, page 8; 27 June 1885, page 8; 31 May and 19 July 1890, page 1).")
    note("I262566991156", "In November 1944 he was summoned over dog licences; two of the dogs were hound puppies belonging to the Kilmoganny Harriers (Munster Express, 24 November 1944, page 2).")
    note("IDANIELWILLIAMP1858", "One of those who lent the land for the Kilmoganny Harriers' point-to-point races at Blackbog in May 1928 (Kilkenny People, 12 May 1928, page 11).")
    note("IKENMARGARETA1918", "Second prize for white bread at the Piltown show at twelve (Munster Express, 18 September 1931, page 5).")
    note("IKENEMILY1920", "First prize for bread at the Piltown show in 1936 and 1937 (Munster Express, 18 September 1936 and 17 September 1937, page 5), and captain of the Carrick technical school camogie team in November 1936 (Munster Express, 20 November 1936, page 8).")


def races_23dec2026(d):
    """John Daniel(s) of Raheenarran, whose land the Blackbog course crossed (23 Dec 2026). Runs once."""
    J, FA = "IDANIELJOHN1896", "FDANIELGEORGE1891"
    RH = "Raheenarran, Boolyglass, Kilkenny, Ireland"
    if J not in d["people"]:
        d["people"][J] = {"id": J, "given": "John", "surname": "Daniel", "sex": "M", "famc": [FA], "fams": [], "events": [
            {"type": "BIRT", "label": "Birth", "date": "abt 1896", "sort": [1896, 0, 0], "place": RH, "note": "Aged 15 in the 1911 census; 75 at his death in August 1972"},
            {"type": "RESI", "label": "Residence", "date": "2 Apr 1911", "sort": [1911, 4, 2], "place": RH, "note": "Census 1911: John Daniel, 15, scholar, son of George Daniel, farmer"},
            {"type": "DEAT", "label": "Death", "date": "Aug 1972", "sort": [1972, 8, 0], "place": RH, "note": "Kilkenny People, 1 September 1972, page 9: died at home on Friday, probably 25 August"}],
            "media": [], "aka": ["John Daniels"], "cites": []}
        d["families"][FA]["chil"].append(J)
        LOG.append("John Daniel(s) of Raheenarran (about 1896-1972) added as a son of George Daniel, from the 1911 census and his death notice.")
    note(J, "The 'one time famous Blackbog point to point course ran mostly through his land', and in his earlier years he was prominently associated with the Kilmoganny Harriers (Kilkenny People, 1 September 1972, page 9). He is very probably the J. Daniels who lent land for the races in 1928.")
    note(J, "Identified as George's son because the notice names a brother Joseph and a sister Lily; the 1911 household at Raheenarran has John, 15, Joseph, 8, and Elizabeth, 14. The notice also names a brother Frank, who is not in that household. William Prior Daniel, next door, had only Harry and Elizabeth.")
    note("I262552053010", "Remembered in the family for attending the races and liking a wager on the horses (John McCarthy, his grandson, 23 Dec 2026).")


def papers_23dec2026(d):
    """Local newspaper finds: prizes, camogie, a missing light, a sweepstake (23 Dec 2026). Runs once."""
    note("I262552053008", "Fined two shillings at Kilmoganny District Court in October 1927, aged 21, as Olivia Carr of Raheenarran, for using an unlighted vehicle, most likely a bicycle (Kilkenny People, 8 October 1927, page 8).")
    note("IKENEMILY1920", "Scored Carrick technical school's only point, from a seventy, as captain against Mooncoin in November 1936 (Munster Express, 20 November 1936, page 8). Third for apples in the Colonel Vaughan class, September 1934 (Munster Express, 7 September 1934, page 8).")
    note("IKENETHEL1915", "Second for white pot bread at the Piltown show, September 1935 (Munster Express, 20 September 1935, page 5).")
    note("IKENPHYLLIS1926", "First for knitting among the Piltown schoolchildren in September 1937, aged 11 (Munster Express, 17 September 1937, page 5), and a special prize for sewing in 1938 (2 September 1938, page 5). Danced a hornpipe with her sisters at the Christmas party of 1934.")
    note("IKENJOHN1921", "Probably the J. Kennington of Piltown in the Carrick technical school boys' team that beat Mooncoin, late November 1936 (Munster Express, 4 December 1936, page 5).")
    note("IKENRICHARD1908", "Second in the men's whist drive at Piltown in October 1940 (Munster Express, 18 October 1940, page 8). On the committee of the Pioneer branch of the creamery milk suppliers' association, 1954-55 (Munster Express, 12 February 1954 and 8 April 1955).")
    note("I262557654412", "Possibly the 'M. Kennington, Piltown' who drew Quite Naturally in Mooncoin Hurling Club's Grand National sweepstake (Munster Express, 26 March 1954, page 12). Only the initial is given.")


def lights_23dec2026(d):
    """Margaret Ellen's speech exam, the unlit bicycles, and Jim in Dundalk (23 Dec 2026). Runs once."""
    d["people"]["I262552052814"]["given"] = "Margaret Ellen"
    LOG.append("Margaret Kennington's full name entered as Margaret Ellen, from her son John McCarthy (23 Dec 2026).")
    note("I262552052814", "Her full name was Margaret Ellen (John McCarthy, 23 Dec 2026). In May 1953, aged 13, she passed Grade III in the speech examinations of the London Academy of Music and Dramatic Art, with the pupils of the Presentation Convent, Carrick-on-Suir: 'M. E. Kennington' (Munster Express, 29 May 1953, page 3).")
    note("IKENWILLIAM1917", "Fined for cycling without a light in June 1937, and again in October 1942 (Munster Express, 25 June 1937 and 23 October 1942, page 3).")
    note("I262552727415", "Fined for having no lights at night in October 1937, aged 64, and very probably again in October 1942, aged 69, both times as James of Ballyglassoon (Munster Express, 22 October 1937, page 6, and 23 October 1942, page 3).")
    note("I262557654412", "Fined two shillings for an unlighted bicycle and one for no reflector, December 1937 (Munster Express, 24 December 1937, page 7).")
    note("IKENRICHARD1908", "Fined two shillings for no light, November 1941 (Munster Express, 21 November 1941, page 4).")
    note("I262552053461", "In Dundalk he very probably played hurling for Naomh Moninne, who lost the Louth junior final of October 1966 (Dundalk Democrat, 29 October 1966, page 4). For the Ulster Bank he presented the under-10 schools' soccer cup in 1982, the ladies' squash prize in 1986, as assistant manager, and the under-12 hurling cup in 1987 (Dundalk Democrat, 12 June 1982, page 20; 26 April 1986, page 17; 10 October 1987, page 25).")


def briscoe_29dec2026(d):
    """Shayle's parents, and where Percy's parents are buried, after a message from Al's daughter (29 Dec 2026). Runs once."""
    P, F = d["people"], d["families"]
    if "IBRISCOEJOSEPH1882" in P: return
    H, G = "Harristown House, Harristown, Kilkenny, Ireland", "Graigavine, Clonmore, Kilkenny, Ireland"
    def ev(t, label, date, sort, place, n=None):
        x = {"type": t, "label": label, "date": date, "sort": sort, "place": place}
        if n: x["note"] = n
        return x
    def person(pid, given, sur, sex, events):
        P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": [], "fams": ["FBRISCOEBARNES"], "events": events, "media": [], "aka": [], "cites": []}
    person("IBRISCOEJOSEPH1882", "Joseph Rivers", "Briscoe", "M", [
        ev("BIRT", "Birth", "abt 1882", [1882, 0, 0], "Kilkenny, Ireland", "From his age in the 1911 census (index)"),
        ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "Harristown, Kilkenny, Ireland", "Census 1911 (index), Harristown, Muckalee: son of Edward Whitby and Ellen Briscoe"),
        ev("DEAT", "Death", "Aug 1970", [1970, 8, 0], H, "Year and place from the family; month from Rowan Morrison's Briscoe pages"),
        ev("BURI", "Burial", "Aug 1970", [1970, 8, 0], "Piltown, Kilkenny, Ireland", "Rowan Morrison's Briscoe pages")])
    person("IBARNESIDA", "Ida", "Barnes", "F", [ev("DEAT", "Death", "1944", [1944, 0, 0], H, "From the family")])
    F["FBRISCOEBARNES"] = {"id": "FBRISCOEBARNES", "husb": "IBRISCOEJOSEPH1882", "wife": "IBARNESIDA", "chil": ["IBRISCOESHAYLEE"], "events": []}
    P["IBRISCOESHAYLEE"]["famc"] = ["FBRISCOEBARNES"]
    for e in P["I262552727415"]["events"]:
        if e["type"] == "BURI": e.update(place=G, note="Irish Press, 25 July 1961: funeral to Graigavine Cemetery")
    for e in P["I262552727468"]["events"]:
        if e["type"] == "BURI": e.update(place=G, note="Find a Grave (Ancestry index) says Turkstown, which is the same graveyard: the site of Clonmore church is at Graigavine, Turkstown")
    note("I262552727468", "Her burial place is settled as Graigavine (29 Dec 2026). The National Inventory of Architectural Heritage puts Clonmore church and its graveyard at 'Graigavine, Turkstown' (no. 12404219), so the Turkstown of Find a Grave and the Graigavine of the newspapers are one place. Her husband James was buried there in 1961. A granddaughter thought they were at Fiddown, which is the next village.")
    note("I262552727415", "Buried at Graigavine with others of the family. A granddaughter of Percy thought his parents were at Fiddown (29 Dec 2026); the newspaper of 1961 says Graigavine, a couple of miles away.")
    note("I262558352597", "Family tradition at the Avenue, passed on in December 2026, is that the first Kenningtons were in Waterford and are buried in a graveyard high on the right of the road from Waterford to Piltown, marked by a very large cross. The Waterford part agrees with the records of his marriage and his first children. The graveyard may be Rathkieran, near Mooncoin, where the family were buried from the 1760s to the 1850s, but the cross has not been identified.")

def munster_express_29dec2026(d):
    """Two Munster Express reports sent by John: William the farrier (1975) and Doreen Kennington (1984). Runs once."""
    P = d["people"]
    W = "Munster Express, 24 October 1975, page 6"
    for e in P["IKENWILLIAM1917"]["events"]:
        if e["type"] == "DEAT": e.update(date="Oct 1975", sort=[1975, 10, 0], note=f"{W}: died aged 58; also The Nationalist, 8 November 1975")
    P["IKENWILLIAM1917"]["events"].append({"type": "BURI", "label": "Burial", "date": "14 Oct 1975", "sort": [1975, 10, 14], "place": "Piltown, Kilkenny, Ireland", "note": f"{W}: service in Piltown Church 'on Tuesday of last week', which was 14 October, and burial in the adjoining cemetery"})
    note("IKENWILLIAM1917", f"A farrier, of 'a family associated with the business of farrier in the district for generations'. He carried on the trade after his father Ralph died in 1947, up to his last illness. Brother of John (Newbury), Olive O'Dea (Kilmeaden), Emily Bates (Reigate), Ettie Dawson (Oxford) and Phyllis Saunders (The Avenue). Service by Precentor R. J. Hazelton ({W}).")
    note("IKENETHEL1915", f"Mrs Ettie Dawson, of Oxford, in October 1975 ({W}).")
    note("IKENEMILY1920", f"Mrs Emily Bates, of Reigate, Surrey, in October 1975 ({W}).")
    note("IKENJOHN1921", f"Living at Newbury in October 1975 ({W}, which puts Newbury in Wiltshire; it is in Berkshire).")
    note("IKENPHYLLIS1926", f"Mrs Phyllis Saunders, The Avenue, Piltown, in October 1975 ({W}). Her mother's obituary that January had her living in England.")
    note("IJONESDOREEN", "Report of her death, Munster Express, 27 April 1984, page 13: died in St Patrick's Hospital, Waterford, after a brief illness, survived by three sons and six daughters and by her brother, the Rev. Warren Jones of Lisburn, Co. Antrim, who assisted Canon Hazelton at the funeral in Piltown Church.")

MOSES_DODIE = [("IKENJIMMD", "Jim", "M", None), ("IKENTOMMD", "Tom", "M", None), ("IKENROBERTMD", "Robert", "M", None), ("IKENAILEENMD", "Aileen", "F", "Walsh"), ("IKENSARAHMD", "Sarah", "F", "Melbourne"),
               ("IKENJANEMD", "Jane", "F", "Richards"), ("IKENVIOLETMD", "Violet", "F", "Purcell"), ("IKENANNMD", "Ann", "F", "Melbourne"), ("IKENELLENMD", "Ellen", "F", "Melbourne")]


def moses_dodie_children_29dec2026(d):
    """The nine children of Moses and Dodie, named in the report of her death (Munster Express, 27 April 1984).
    John, 29 Dec 2026: any descendants of James 'the Ripper' may be added. Taken as living: names and links only. Runs once."""
    P, F = d["people"], d["families"]
    for pid, g, sx, married in MOSES_DODIE:
        if pid in P: continue
        P[pid] = {"id": pid, "given": g, "surname": "Kennington", "sex": sx, "famc": ["FKENMOSES1949"], "fams": [], "events": [], "media": [], "aka": [f"{g} {married}"] if married else [], "cites": [], "living": True}
        F["FKENMOSES1949"]["chil"].append(pid)
        if pid not in d["living"]: d["living"].append(pid)
    old = " The children's names are left off because they may be living."
    n = d["notes"]["IJONESDOREEN"]; assert any(old in x for x in n)
    d["notes"]["IJONESDOREEN"] = [x.replace(old, "") for x in n]

def castlejohn_kickhams_29dec2026(d):
    """William Kickham's widow and son at Castlejohn, from the census and two newspaper reports sent by John. Runs once."""
    P, F = d["people"], d["families"]
    if "IKICKHAMJOHN1881" in P: return
    CJ = "Castlejohn, County Tipperary, Ireland"
    def ev(t, label, date, sort, n, place=CJ): return {"type": t, "label": label, "date": date, "sort": sort, "place": place, "note": n}
    def person(pid, given, sur, sex, famc, fams, events): P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": famc, "fams": fams, "events": events, "media": [], "aka": [], "cites": []}
    person("IKELLYCATHERINE_K", "Catherine", "Kelly", "F", [], ["FKICKHAMKELLY"], [
        ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "1901 census, Castlejohn, house 11: Catherine Kickham, 56, widow, housekeeper, born Co. Kilkenny, with son John"),
        ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "1911 census, Castlejohn, house 20: Catherine Kickham, 69, widow, born Co. Kilkenny, with son John")])
    person("IKICKHAMJOHN1881", "John", "Kickham", "M", ["FKICKHAMKELLY"], ["FKICKHAMBRIDGET"], [
        ev("BIRT", "Birth", "abt 1881", [1881, 0, 0], "From his census ages, 19 in 1901 and 30 in 1911"),
        ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], "1901 census, Castlejohn: John Kickham, 19, slate maker, son of Catherine"),
        ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "1911 census, Castlejohn: John Kickham, 30, slate miner, single, son of Catherine"),
        ev("DEAT", "Death", "Jul 1945", [1945, 7, 0], "The Nationalist, 21 July 1945, page 3")])
    person("IKICKHAMBRIDGET_CJ", "Bridget", "", "F", [], ["FKICKHAMBRIDGET"], [
        ev("RESI", "Residence", "Apr 1947", [1947, 4, 5], "Munster Express, 23 May 1947, page 3: Mrs Bridget Kickham, Castlejohn, a widow with two children")])
    m = next(e for e in P["I262557481484"]["events"] if e["type"] == "MARR")
    F["FKICKHAMKELLY"] = {"id": "FKICKHAMKELLY", "husb": "I262557481484", "wife": "IKELLYCATHERINE_K", "chil": ["IKICKHAMJOHN1881"], "events": [{k: v for k, v in m.items() if k != "src"}]}
    F["FKICKHAMBRIDGET"] = {"id": "FKICKHAMBRIDGET", "husb": "IKICKHAMJOHN1881", "wife": "IKICKHAMBRIDGET_CJ", "chil": [], "events": []}
    P["I262557481484"]["fams"].append("FKICKHAMKELLY")
    note("I262552579584", "The Kickham widow a few doors away, Catherine, with her son John, was very probably the wife of his brother William: placed 29 Dec 2026.")

def coolquill_kickhams_29dec2026(d):
    """Edmond Kickham of Coolquill and his family, from the census and newspaper reports of 1903 and 1955 sent by John. Runs once."""
    P, F = d["people"], d["families"]
    if "IKICKHAMEDMOND1836" in P: return
    CQ, TA = "Coolquill, Crohane, Tipperary, Ireland", "Tarsna, Crohane, Tipperary, Ireland"
    N03, N55 = "The Nationalist, 25 April 1903, page 3", "Tipperary Star, 4 June 1955, page 6"
    C01, C11 = ["31 Mar 1901", [1901, 3, 31]], ["2 Apr 1911", [1911, 4, 2]]
    def ev(t, label, date, sort, place, n): return {"type": t, "label": label, "date": date, "sort": sort, "place": place, "note": n}
    def person(pid, given, sur, sex, famc, fams, events, aka=()): P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": famc, "fams": fams, "events": events, "media": [], "aka": list(aka), "cites": []}
    person("IKICKHAMEDMOND1836", "Edmond", "Kickham", "M", ["F24"], ["FKICKHAMMAHER"], [
        ev("BAPM", "Baptism", "6 Feb 1836", [1836, 2, 6], "Callan, Kilkenny, Ireland", "FamilySearch index: Edward, son of Laurence Kickham and Catherine Rice; very probably this man"),
        ev("RESI", "Residence", *C01, TA, "1901 census, Tarsna, house 1: Edward Kickham, 62, farmer, married"),
        ev("RESI", "Residence", *C11, TA, "1911 census, Tarsna, house 1: Edmond Kickham, 75, farmer, widower, born Kilkenny")], ["Edward Kickham"])
    person("IMAHERMARGARET_CQ", "Margaret", "Maher", "F", [], ["FKICKHAMMAHER"], [
        ev("BIRT", "Birth", "abt 1845", [1845, 0, 0], "Blenalin, Grangemockler, Tipperary, Ireland", f"In her 58th year when she died ({N03}); 57 in the 1901 census"),
        ev("RESI", "Residence", *C01, TA, "1901 census, Tarsna: Margret Kickham, 57, wife"),
        ev("DEAT", "Death", "19 Apr 1903", [1903, 4, 19], CQ, f"{N03}: 'Sunday, 18th inst.'; the Sunday was the 19th"),
        ev("BURI", "Burial", "Apr 1903", [1903, 4, 21], "Ballingarry, County Tipperary, Ireland", N03)])
    person("IKICKHAMLAURENCE1879", "Laurence", "Kickham", "M", ["FKICKHAMMAHER"], [], [
        ev("BIRT", "Birth", "abt 1879", [1879, 0, 0], TA, "From his census ages, 22 in 1901 and 32 in 1911"),
        ev("RESI", "Residence", *C01, TA, "1901 census, Tarsna: Laurence Kickham, 22, son"),
        ev("RESI", "Residence", *C11, TA, "1911 census, Tarsna: Laurence Kickham, 32, son, single"),
        ev("DEAT", "Death", "25 May 1955", [1955, 5, 25], CQ, N55),
        ev("BURI", "Burial", "27 May 1955", [1955, 5, 27], "Ballingarry, County Tipperary, Ireland", f"{N55}: 'on Friday'")])
    person("IKICKHAMPATRICK1883", "Patrick", "Kickham", "M", ["FKICKHAMMAHER"], [], [
        ev("BIRT", "Birth", "abt 1883", [1883, 0, 0], TA, "Aged 18 in the 1901 census"),
        ev("RESI", "Residence", *C01, TA, "1901 census, Tarsna: Patrick Kickham, 18, son")])
    F["F24"]["chil"].insert(0, "IKICKHAMEDMOND1836")
    F["FKICKHAMMAHER"] = {"id": "FKICKHAMMAHER", "husb": "IKICKHAMEDMOND1836", "wife": "IMAHERMARGARET_CQ", "chil": ["IKICKHAMLAURENCE1879", "IKICKHAMPATRICK1883"], "events": []}

def coolquill_marriage_29dec2026(d):
    """Edmond Kickham's marriage entry (found by John) and Laurence in Griffith's Valuation. Runs once."""
    P, F = d["people"], d["families"]
    if F["FKICKHAMMAHER"]["events"]: return
    F["FKICKHAMMAHER"]["events"].append({"type": "MARR", "label": "Marriage", "date": "9 Feb 1875", "sort": [1875, 2, 9], "place": "Grangemockler, Tipperary, Ireland", "note": "Civil marriage register, Carrick-on-Suir district, no. 14 (cima-2865910; read by John McCarthy): Edmund Kickham, 28, farmer, Coolquill, son of Laurence Kickham, farmer, deceased; Margaret Meagher, 27, Blenaleen, daughter of Patrick Meagher, farmer, deceased"})
    P["IMAHERMARGARET_CQ"]["aka"] = ["Margaret Meagher"]
    P["I262556942324"]["events"].append({"type": "RESI", "label": "Residence", "date": "1850", "sort": [1850, 0, 0], "place": "Castlejohn, County Tipperary, Ireland", "note": "Griffith's Valuation, printed 1850: Lawrence Kickham, Castlejohn, Templemichael; lessor John Maher"})

def coolquill_registers_29dec2026(d):
    """Kickhams of Coolquill in the Ballingarry, Callan and Ballyneale registers. Runs once."""
    P, F = d["people"], d["families"]
    if "IKICKHAMCATHERINE1841" in P: return
    CQ, B = "Coolquill, Crohane, Tipperary, Ireland", "Ballingarry, County Tipperary, Ireland"
    def ev(t, label, date, sort, place, n): return {"type": t, "label": label, "date": date, "sort": sort, "place": place, "note": n}
    def person(pid, given, sur, sex, famc, fams, events): P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": famc, "fams": fams, "events": events, "media": [], "aka": [], "cites": []}
    for e in P["I262552579584"]["events"]:
        if e.get("place") == "Coolgeric, County Tipperary, Ireland": e["place"] = CQ; e["note"] = "Baptised at Ballingarry; the register gives the townland, Coolquil"
    F["F24"]["events"][0]["note"] = "Callan register: witnesses John Rice and Mary Nolan; place T. Main, probably Tullamaine"
    P["I262556942324"]["events"].append(ev("RESI", "Residence", "3 May 1839", [1839, 5, 3], CQ, "Ballingarry register, baptism of his son John"))
    person("IKICKHAMCATHERINE1841", "Catherine", "Kickham", "F", ["F24"], ["FRYANKICKHAM"], [ev("BAPM", "Baptism", "10 Jun 1841", [1841, 6, 10], B, "Ballingarry register: sponsors James Kickham and Mary Graham")])
    c = F["F24"]["chil"]; c.insert(c.index("I262552579584") + 1, "IKICKHAMCATHERINE1841")
    person("IRYANMARTIN_CQ", "Martin", "Ryan", "M", [], ["FRYANKICKHAM"], [])
    person("IBRETTTHOMAS_CQ", "Thomas", "Brett", "M", [], ["FBRETTKICKHAM"], [])
    F["FRYANKICKHAM"] = {"id": "FRYANKICKHAM", "husb": "IRYANMARTIN_CQ", "wife": "IKICKHAMCATHERINE1841", "chil": [], "events": [ev("MARR", "Marriage", "9 Feb 1873", [1873, 2, 9], B, "Ballingarry register: of Coolquil; witnesses Michael Ryan and Kate Cunningham")]}
    F["FBRETTKICKHAM"] = {"id": "FBRETTKICKHAM", "husb": "IBRETTTHOMAS_CQ", "wife": "I262557481482", "chil": [], "events": [ev("MARR", "Marriage", "11 Feb 1868", [1868, 2, 11], B, "Ballingarry register: of Coolquil")]}
    P["I262557481482"]["fams"].append("FBRETTKICKHAM")
    P["I262557481482"]["events"] = [e for e in P["I262557481482"]["events"] if e["type"] != "MARR"]
    b = P["IKICKHAMLAURENCE1879"]["events"][0]; b.update(type="BAPM", label="Baptism", date="26 Oct 1878", sort=[1878, 10, 26], place=B, note="Ballingarry register: parents Ned Kickham and Margaret Maher of Coolquil; sponsors John and Kate Kickham")
    for pid, g, s, dt, so in [('IKICKHAMBRIDGET1871', 'Bridget', 'F', '1 Jan 1871', [1871, 1, 1]), ('IKICKHAMELLEN1875', 'Ellen', 'F', '11 Jul 1875', [1875, 7, 11]), ('IKICKHAMLAURENCE1878W', 'Laurence', 'M', '23 Jul 1878', [1878, 7, 23])]:
        person(pid, g, "Kickham", s, ["FKICKHAMKELLY"], [], [ev("BAPM", "Baptism", dt, so, "Ballyneale, Tipperary, Ireland", "Ballyneale register (index): parents William and Catherine")])
    F["FKICKHAMKELLY"]["chil"] = [k for k in ("IKICKHAMBRIDGET1871", "IKICKHAMELLEN1875", "IKICKHAMLAURENCE1878W")] + F["FKICKHAMKELLY"]["chil"]

def coolquill_civil_marriages_29dec2026(d):
    """Bridget and Catherine Kickham's civil marriage entries. Runs once."""
    P, F = d["people"], d["families"]
    if P["IBRETTTHOMAS_CQ"]["surname"] == "Britt": return
    P["IBRETTTHOMAS_CQ"].update(surname="Britt", aka=["Thomas Brett"])
    P["IBRETTTHOMAS_CQ"]["events"].append({"type": "RESI", "label": "Residence", "date": "11 Feb 1868", "sort": [1868, 2, 11], "place": "Ballincurry, Crohane, Tipperary, Ireland", "note": "Civil marriage entry: farmer, 25, son of John Britt, farmer"})
    F["FBRETTKICKHAM"]["events"][0]["note"] = "Civil marriage register, Callan district (cima-2973218): Bridget, 22, of Coolquill, daughter of Lawrence Kickham, farmer"
    F["FRYANKICKHAM"]["events"][0]["note"] = "Civil marriage register, Callan district (cima-2811139): Catherine, of Coolquill, daughter of Laurence Kickham, farmer, dead"

def laurence_of_coolquill_29dec2026(d):
    """Laurence Kickham's father changed to Edmund of Coolquill at John's word; the Laurence baptised in 1816 becomes his own person. Runs once."""
    P, F = d["people"], d["families"]
    L, E, T, N = "I262556942324", "I262557482024", "IKICKHAMTHOMAS_CQ", "IKICKHAMLAURENCE1816"
    if N in P: return
    CQ = "Coolquill, Crohane, Tipperary, Ireland"
    def ev(t, label, date, sort, place, n): return {"type": t, "label": label, "date": date, "sort": sort, "place": place, "note": n}
    old = [e for e in P[L]["events"] if e["type"] in ("BIRT", "BAPM")]
    P[L]["events"] = [ev("BIRT", "Birth", "abt 1810", [1810, 0, 0], None, "Estimated from his marriage in 1835")] + sorted((e for e in P[L]["events"] if e not in old), key=lambda e: e["sort"])
    del P[L]["events"][0]["place"]
    P[N] = {"id": N, "given": "Laurence", "surname": "Kickham", "sex": "M", "famc": ["F33"], "fams": [], "events": [e for e in old if e["type"] == "BAPM"], "media": [], "aka": [], "cites": []}
    P[N]["events"][0]["place"] = "Mullinahone, Tipperary, Ireland"
    F["F33"]["chil"] = [N if c == L else c for c in F["F33"]["chil"]]
    P[T] = {"id": T, "given": "Thomas", "surname": "Kickham", "sex": "M", "famc": ["FKICKHAMCOOLQUILL"], "fams": [], "events": [ev("RESI", "Residence", "1 Feb 1821", [1821, 2, 1], CQ, "Deed: eldest son of Edmund Kickham of Coolquill")], "media": [], "aka": [], "cites": []}
    F["FKICKHAMCOOLQUILL"] = {"id": "FKICKHAMCOOLQUILL", "husb": E, "wife": None, "chil": [T, L], "events": []}
    P[E]["fams"].append("FKICKHAMCOOLQUILL")
    P[E]["events"].append(ev("RESI", "Residence", "1 Feb 1821", [1821, 2, 1], CQ, "Deed: farmer of Coolquill, to his eldest son Thomas"))
    P[L]["famc"] = ["FKICKHAMCOOLQUILL"]
    if L in d["notes"]: d["notes"][N] = d["notes"].pop(L)
    note(L, "Father changed on 29 Dec 2026 from Thomas Kickham of Mullinahone (with Ellen Neill) to Edmund Kickham of Coolquill, needing verification. The Laurence baptised at Mullinahone in 1816 is now a separate person.")

def kennington_full_text_29dec2026(d):
    """Kennington finds from FamilySearch full text, sent by John: Eliza's maiden name, Ralph's land in 1924. Runs once."""
    P, F = d["people"], d["families"]
    if P["IKENELIZAJ"]["surname"] == "Brown": return
    P["IKENELIZAJ"].update(given="Elizabeth Jane (Eliza)", surname="Brown", aka=["Eliza Kennington", "Elizabeth Jane Kennington"])
    F["FKENJOHN1829"]["events"].append({"type": "MARR", "label": "Marriage", "date": "before 1861", "sort": [1860, 0, 0], "place": "Indianapolis, Indiana, USA", "note": "Christ Church, Indianapolis (Dunn, Indiana and Indianans, 1919, page 1442). Their son Ralph was born in April 1861"})
    P["IKENRALPH1870_BG"]["events"].append({"type": "PROP", "label": "Property", "date": "4 Jul 1924", "sort": [1924, 7, 4], "place": "Ballyglassoon, Fiddown, Kilkenny, Ireland", "note": "Registered as owner of 5 acres 1 rood 16 perches, folio 9523 (Land Registry memorial)"})

def carr_deed_29dec2026(d):
    """The Carr and Daniel deed of 24 October 1892, sent by John. Runs once."""
    P, F = d["people"], d["families"]
    if P["ICARRMARYW"]["given"] == "Mary Alice": return
    CC = "Curraghacronacon, Abbeyleix, Laois, Ireland"
    N = "Deed (Registry of Deeds, 1893, no. 206): "
    def ev(place, note): return {"type": "RESI", "label": "Residence", "date": "24 Oct 1892", "sort": [1892, 10, 24], "place": place, "note": N + note}
    P["ICARRMARYW"]["given"] = "Mary Alice"; P["ICARRMARYW"]["aka"] = ["Mary Warren"]
    P["ICARRMARYW"]["events"].append(ev(CC, "Mary Alice Carr otherwise Warren, wife of Henry Carr"))
    P["ICARRHENRY1828"]["events"].insert(1, ev(CC, "Henry Carr, farmer, 'Curraghcronin otherwise Curraghnacronin otherwise Lisbigney'"))
    P["I262552053402"]["events"].insert(1, ev(CC, "William Warren Carr, gentleman, with his wife Sarah"))
    P["I262552053123"]["events"].append(ev(CC, "Sarah Carr otherwise Daniel"))
    P["I262553955285"]["events"].insert(1, ev("Waterford, Ireland", "James T. Daniel, bank clerk, 4 The Manor"))
    d["notes"]["I262552053402"] = [n.replace("The link to Mary Warren is a strong inference, not yet read from a baptism.", "The deed of 24 October 1892 calls him the son of Henry Carr and Mary Alice Carr otherwise Warren.") for n in d["notes"].get("I262552053402", [])]

def rice_tullamaine_29dec2026(d):
    """Richard Rice and Bridget Healy of Tullamaine, needing verification, and their son John. Runs once."""
    P, F = d["people"], d["families"]
    if "IRICERICHARD1770" in P: return
    T = "Tullamaine, Callan, Kilkenny, Ireland"
    def ev(t, label, date, sort, place, n):
        e = {"type": t, "label": label, "date": date, "sort": sort, "note": n}
        if place: e["place"] = place
        return e
    def person(pid, given, sur, sex, famc, fams, events): P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": famc, "fams": fams, "events": events, "media": [], "aka": [], "cites": []}
    W = "From other researchers' trees (WikiTree); no record seen"
    person("IRICERICHARD1770", "Richard", "Rice", "M", [], ["FRICETULLAMAINE"], [ev("BIRT", "Birth", "abt 1770", [1770, 0, 0], None, W), ev("DEAT", "Death", "6 Feb 1834", [1834, 2, 6], T, W + ". Said to be buried at Grove")])
    person("IHEALYBRIDGET_TM", "Bridget", "Healy", "F", [], ["FRICETULLAMAINE"], [])
    person("IRICEJOHN1802", "John", "Rice", "M", ["FRICETULLAMAINE"], [], [ev("BIRT", "Birth", "1802", [1802, 0, 0], T, W), ev("RESI", "Residence", "3 Dec 1848", [1848, 12, 3], T, "Callan register, baptism of his daughter Kate"), ev("DEAT", "Death", "1883", [1883, 0, 0], None, W)])
    F["FRICETULLAMAINE"] = {"id": "FRICETULLAMAINE", "husb": "IRICERICHARD1770", "wife": "IHEALYBRIDGET_TM", "chil": ["IRICEJOHN1802", "I262557481475"], "events": []}
    P["I262557481475"]["famc"] = ["FRICETULLAMAINE"]

def rice_gympie_29dec2026(d):
    """John Rice's death at Gympie, 1883, and his wife Barbara Hennessy. Runs once."""
    P, F = d["people"], d["families"]
    if "IHENNESSYBARBARA1820" in P: return
    G = "Gympie, Queensland, Australia"
    for e in P["IRICEJOHN1802"]["events"]:
        if e["type"] == "DEAT": e.update(date="5 Jan 1883", sort=[1883, 1, 5], place=G, note="Queensland death index, no. 1297: father Richard Rice, mother Bridget Healy")
    P["IRICEJOHN1802"]["fams"] = ["FRICEHENNESSY"]
    P["IHENNESSYBARBARA1820"] = {"id": "IHENNESSYBARBARA1820", "given": "Barbara", "surname": "Hennessy", "sex": "F", "famc": [], "fams": ["FRICEHENNESSY"], "events": [
        {"type": "BIRT", "label": "Birth", "date": "abt 1820", "sort": [1820, 0, 0], "note": "Aged 88 at her death"},
        {"type": "DEAT", "label": "Death", "date": "28 Jun 1908", "sort": [1908, 6, 28], "place": G, "note": "Gympie cemetery index; Queensland death index, 1908"}], "media": [], "aka": [], "cites": []}
    F["FRICEHENNESSY"] = {"id": "FRICEHENNESSY", "husb": "IRICEJOHN1802", "wife": "IHENNESSYBARBARA1820", "chil": [], "events": [{"type": "MARR", "label": "Marriage", "date": "1841", "sort": [1841, 0, 0], "place": "Tullamaine, Callan, Kilkenny, Ireland", "note": "From WikiTree; the register entry has not been read"}]}

def lyndon_settlement_29dec2026(d):
    """John and Mary Lyndon of Gurtrush and their sons, from the settlement of 1783 sent by John. Runs once."""
    P, F = d["people"], d["families"]
    if "ILYNDONJOHN_GT" in P: return
    GT = "Gortrush, Fiddown, Kilkenny, Ireland"
    N = "Marriage settlement, 3 April 1783 (Registry of Deeds, memorial 237931): "
    def ev(date, sort, n, t="RESI", label="Residence"): return {"type": t, "label": label, "date": date, "sort": sort, "place": GT, "note": n}
    def person(pid, given, sur, sex, famc, fams, events): P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": famc, "fams": fams, "events": events, "media": [], "aka": [], "cites": []}
    A = ("3 Apr 1783", [1783, 4, 3])
    person("ILYNDONJOHN_GT", "John", "Lyndon", "M", [], ["FLYNDONGT"], [ev("19 Aug 1767", [1767, 8, 19], "Lease of 61 acres of Gurtrush from the Earl of Bessborough, for three lives, at 43 pounds a year (recited in memorial 237931)", "PROP", "Lease"), ev("before Apr 1783", [1783, 4, 2], N + "called deceased", "DEAT", "Death")])
    person("ILYNDONMARY_GT", "Mary", "", "F", [], ["FLYNDONGT"], [ev(*A, N + "widow of John Lyndon")])
    person("ILYNDONRICHARDSR", "Richard", "Lyndon", "M", ["FLYNDONGT"], [], [ev(*A, N + "farmer, son of John Lyndon deceased"), ev("15 May 1811", [1811, 5, 15], "Marriage articles (memorial 439963): Richard Lyndon senior, farmer. Very probably the same man")])
    person("ILYNDONJOHN1783", "John", "Lyndon", "M", ["FLYNDONGT"], ["FLYNDONSLOAN"], [ev(*A, N + "farmer, youngest son of John Lyndon deceased")])
    person("ISLOANMARY1783", "Mary", "Sloan", "F", [], ["FLYNDONSLOAN"], [])
    F["FLYNDONGT"] = {"id": "FLYNDONGT", "husb": "ILYNDONJOHN_GT", "wife": "ILYNDONMARY_GT", "chil": ["ILYNDONRICHARDSR", "ILYNDONTHOMAS1811", "ILYNDONJOHN1783"], "events": []}
    F["FLYNDONSLOAN"] = {"id": "FLYNDONSLOAN", "husb": "ILYNDONJOHN1783", "wife": "ISLOANMARY1783", "chil": [], "events": [{"type": "MARR", "label": "Marriage settlement", "date": "3 Apr 1783", "sort": [1783, 4, 3], "place": GT, "note": N + "portion 60 pounds"}]}
    P["ILYNDONTHOMAS1811"]["famc"] = ["FLYNDONGT"]
    P["ILYNDONTHOMAS1811"]["events"].insert(0, ev(*A, N + "farmer, son of John Lyndon deceased"))
    P["ILYNDONJOHN1857"]["events"].append(ev("21 Apr 1900", [1900, 4, 21], "Munster Express, 21 April 1900, page 1: owed 2 pounds 6s 7d to the late James Bowers, grocer, Fiddown"))
    P["ILYNDONJOHN1857"]["events"].sort(key=lambda e: e.get("sort") or [0])

def lyndon_oats_lease_29dec2026(d):
    """The Lyndon lease of 1781 and John Lyndon at Portlaw petty sessions, 1895, sent by John. Runs once."""
    P = d["people"]
    if any("227620" in e.get("note", "") for e in P["ILYNDONMARY_GT"]["events"]): return
    for i in ("ILYNDONMARY_GT", "ILYNDONRICHARDSR", "ILYNDONTHOMAS1811", "ILYNDONJOHN1783"):
        P[i]["events"].insert(0, {"type": "RESI", "label": "Residence", "date": "20 Feb 1781", "sort": [1781, 2, 20], "place": "Gortrush, Fiddown, Kilkenny, Ireland", "note": "Lease to Andrew Oats of Fiddown (Registry of Deeds, memorial 227620)"})
    for e in P["ILYNDONJOHN_GT"]["events"]:
        if e["type"] == "DEAT": e.update(date="before Feb 1781", sort=[1781, 2, 19], note="His widow and sons let part of the farm without him on 20 February 1781 (memorial 227620); called deceased in April 1783 (memorial 237931)")
    P["ILYNDONJOHN1857"]["events"].append({"type": "EVEN", "label": "Fined at petty sessions", "date": "14 Aug 1895", "sort": [1895, 8, 14], "place": "Portlaw, Waterford, Ireland", "note": "Probably him: John Lyndon, Gurtrush, drunk at Portlaw on 16 June 1895"})
    P["ILYNDONJOHN1857"]["events"].sort(key=lambda e: e.get("sort") or [0])

def gamble_deeds_29dec2026(d):
    """The Gambles of Cullinagh from the Registry of Deeds, 1695-1816. Runs once."""
    P, F = d["people"], d["families"]
    if "ICRONYNJANE" in P: return
    CU = "Cullinagh, Kilmeaden, Waterford, Ireland"
    def ev(t, label, date, sort, n, place=CU): return {"type": t, "label": label, "date": date, "sort": sort, "place": place, "note": n}
    def person(pid, given, sur, fam, events): P[pid] = {"id": pid, "given": given, "surname": sur, "sex": "F", "famc": [], "fams": [fam], "events": events, "media": [], "aka": [], "cites": []}
    person("ICRONYNJANE", "Jane", "Cronyn", "FGAMBLE_C0", [])
    person("IGAMBLEANN_1695", "Ann", "", "FGAMBLE_C4", [ev("RESI", "Residence", "30 Apr 1726", [1726, 4, 30], "Wife of Thomas Gamble in his lease to William (memorial 43505)")])
    person("IGAMBLESUSANNA_C4", "Susanna", "", "FGAMBLE_C3", [ev("RESI", "Residence", "3 Mar 1746", [1746, 3, 3], "'Susanna his now wife', in Robert Gamble's marriage settlement")])
    F["FGAMBLE_C0"]["wife"], F["FGAMBLE_C4"]["wife"], F["FGAMBLE_C3"]["wife"] = "ICRONYNJANE", "IGAMBLEANN_1695", "IGAMBLESUSANNA_C4"
    F["FGAMBLE_C0"]["events"].append({"type": "MARR", "label": "Marriage articles", "date": "14 May 1786", "sort": [1786, 5, 14], "place": CU, "note": "Registry of Deeds, memorial 282089"})
    P["IGAMBLERICHARD1744"]["events"] = []
    P["IGAMBLETHOMAS_1695"]["events"] += [ev("PROP", "Lease", "1 Feb 1695", [1695, 2, 1], "Lease of Cullinagh from John Otterington, renewable for ever (memorials 62768 and 67490)"), ev("WILL", "Will", "8 Mar 1734", [1734, 3, 8], "Left Cullinagh to his sons Richard and William (memorial 67490)"), ev("DEAT", "Death", "between 1734 and 1739", [1739, 5, 25], "Dead by 26 May 1739 (memorial 67490)")]
    P["IGAMBLERICHARD_C4"]["events"] += [ev("BIRT", "Birth", "before Feb 1695", [1695, 1, 31], "A life in the lease of 1 February 1695"), ev("PROP", "Lease", "19 Aug 1740", [1740, 8, 19], "New lease of Cullinagh from Lord Doneraile (memorial 536962)"), ev("WILL", "Will", "31 Dec 1764", [1764, 12, 31], "Memorial 217717"), ev("DEAT", "Death", "between 1764 and 1778", [1778, 10, 7], "Will dated 31 December 1764 and registered in November 1778")]
    P["IGAMBLEWILLIAM_C"]["events"] += [ev("PROP", "Lease", "30 Apr 1726", [1726, 4, 30], "Lease of part of Cullinagh from his father Thomas (memorial 43505)"), ev("RESI", "Residence", "16 Jun 1750", [1750, 6, 16], "Marriage articles of his son Thomas (memorial 130013)")]
    P["IGAMBLETHOMAS_C3"]["events"] += [ev("PROP", "Lease", "2 Aug 1776", [1776, 8, 2], "With his brothers, let a mill site to William Phair"), ev("RESI", "Residence", "14 May 1786", [1786, 5, 14], "Marriage articles of Richard Gamble and Jane Cronyn (memorial 282089)")]
    P["IGAMBLERICHARD_C2"]["events"].append(ev("PROP", "Lease", "26 Oct 1793", [1793, 10, 26], "Of the Abbey Lands, Co. Kilkenny, eldest son of Thomas Gamble (memorial 304690)"))
    P["I262557103200"]["events"].append(ev("PROP", "Lease renewed", "20 Oct 1816", [1816, 10, 20], "Minor, son and heir at law of George Gamble deceased (memorial 536962)"))
    P["I262557103200"]["events"].sort(key=lambda e: e.get("sort") or [0])
    OLD = "TENTATIVE: the pedigree rests on one family statement, written in 1889 and copied in 1936."
    for i in ("IGAMBLERICHARD_C4", "IGAMBLETHOMAS_1695", "IGAMBLETHOMAS_C3", "IGAMBLERICHARD_C2", "IGAMBLERICHARD1744"):
        d["notes"][i] = [n.replace(OLD, "Deeds of 1739 to 1816 have since been found; see the text above.").replace(" Named only in the 1889 statement.", "") for n in d["notes"].get(i, [])]

def callaghan_birth_29dec2026(d):
    """Bridget Callaghan's age in the 1851 census. Runs once."""
    p = d["people"]["ICALLAGHANBRIDGET"]
    if any(e["type"] == "BIRT" for e in p["events"]): return
    p["events"].insert(0, {"type": "BIRT", "label": "Birth", "date": "abt 1811", "sort": [1811, 0, 0], "note": "Aged 40 in the 1851 census at Graig, Kilworth, Co. Cork, with her husband Eugene Byrne. The index gives her mother as Johanna Callaghan"})

def hints_round_29dec2026(d):
    """Boston, Killeagh and Kinsale O'Neills, and Margaret and James Kickham, from Ancestry hints. Runs once."""
    P, F = d["people"], d["families"]
    if "IDRUMMYWILLIAM" in P: return
    SO, CA, KI, MU = "Somerville, Massachusetts, USA", "Carlisle, Massachusetts, USA", "Killeagh, Cork, Ireland", "Mullinahone, Tipperary, Ireland"
    BO = "Boston, Massachusetts, USA"
    def ev(p, t, label, date, sort, place, n, value=None):
        e = {"type": t, "label": label, "date": date, "sort": sort, "note": n}
        if place: e["place"] = place
        if value: e["value"] = value
        P[p]["events"].append(e)
    def drop(p, t): P[p]["events"] = [e for e in P[p]["events"] if e["type"] != t]
    def person(pid, given, sur, sex, famc=None):
        P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": [famc] if famc else [], "fams": [], "events": [], "media": [], "aka": [], "cites": []}
        if famc: F[famc]["chil"].append(pid)
    def fam(fid, h, w, events):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": [], "events": events}
        P[h]["fams"].append(fid); P[w]["fams"].append(fid)
    def marr(date, sort, place, n):
        e = {"type": "MARR", "label": "Marriage", "date": date, "sort": sort, "note": n}
        if place: e["place"] = place
        return [e]
    c, m, e, t, h = "IONEILLCATHERINE1883", "IONEILLMARGARET1876", "IONEILLEDWARDPHILIP", "IONEILLTHOMAS1881", "ICONDONHONORA"
    P[c]["given"] = "Catherine Hanora"
    drop(c, "BAPM")
    ev(c, "BIRT", "Birth", "4 Nov 1883", [1883, 11, 4], BO, "Boston birth register, image read")
    ev(c, "BAPM", "Baptism", "9 Dec 1883", [1883, 12, 9], "South Boston, Massachusetts, USA", "Written 12/9/1883; the index turns it into 12 September (Ancestry 61585/131618507)")
    ev(c, "DEAT", "Death", "30 Mar 1948", [1948, 3, 30], None, "Find a Grave")
    ev(c, "BURI", "Burial", "1948", [1948, 4, 0], "Newton Cemetery, Newton, Massachusetts, USA", "Find a Grave")
    person("IDRUMMYWILLIAM", "William Henry", "Drummy", "M")
    fam("FDRUMMY1911", "IDRUMMYWILLIAM", c, marr("8 Oct 1911", [1911, 10, 8], None, "Massachusetts marriage register, 1911 (index)"))
    drop(m, "BIRT")
    ev(m, "BIRT", "Birth", "3 Jan 1876", [1876, 1, 3], BO, "Massachusetts birth register (index)")
    ev(m, "RESI", "Residence", "1930", [1930, 4, 1], CA, "Census 1930 (index), with her mother")
    person("INAPIERWILLIAM", "William L.", "Napier", "M")
    fam("FNAPIER1910", "INAPIERWILLIAM", m, marr("abt 1910", [1910, 0, 0], None, "She was 33 at marriage (census 1930, index)"))
    ev(e, "RESI", "Residence", "1910", [1910, 4, 15], SO, "Census 1910 (index): widowed, with his mother")
    person("IONEILLEDWARD1908", "Edward P.", "O'Neill", "M", "FONEILLEDWARDPH")
    ev("IONEILLEDWARD1908", "BIRT", "Birth", "19 May 1908", [1908, 5, 19], BO, "Aged four days at death")
    ev("IONEILLEDWARD1908", "DEAT", "Death", "23 May 1908", [1908, 5, 23], BO, "Boston death return no. 4955, St Mary's Hospital; image read")
    ev("IOCONNORMARY1907", "DEAT", "Death", "bef Apr 1910", [1910, 4, 0], None, "Her husband was a widower in the 1910 census")
    ev(t, "RESI", "Residence", "1910", [1910, 4, 15], SO, "Census 1910 (index), with his mother: labourer, machine shop")
    ev(h, "RESI", "Residence", "1910", [1910, 4, 15], SO, "Census 1910 (index), Kingston Street: owner, with a mortgage")
    ev(h, "RESI", "Residence", "1930", [1930, 4, 1], CA, "Census 1930 (index): aged 83, with her daughter Margaret Napier")
    ev("IONEILLPATRICK_PH", "BIRT", "Birth", "11 May 1874", [1874, 5, 11], "Co Cork, Ireland", "Ireland, Select Births and Baptisms (index): parents Philip O'Neill and Ellen Keleher")
    q = "IONEILLPHILIP_JR"
    ev(q, "BAPM", "Baptism", "16 Apr 1880", [1880, 4, 16], KI, "Killeagh Catholic register (index)")
    ev(q, "RESI", "Residence", "18 Apr 1926", [1926, 4, 18], KI, "Census 1926 (index)")
    ev(q, "DEAT", "Death", "3 Aug 1966", [1966, 8, 3], None, "Find a Grave; no age given")
    ev(q, "BURI", "Burial", "1966", [1966, 8, 4], KI, "Old Killeagh Cemetery (Find a Grave)")
    ev("IONEILLPHILSR", "BIRT", "Birth", "1885", [1885, 0, 0], "Kinsale, Cork, Ireland", "Civil birth index, Kinsale, July to September 1885")
    ev("IKICKHAMBETTY", "RESI", "Residence", "18 Apr 1926", [1926, 4, 18], "Templeshannon, Enniscorthy, Wexford, Ireland", "Census 1926 (index), with her parents")
    ev("I262557482028", "RESI", "Tenant of 26 acres at Clashakenny under Charles Kickham's lease of 1790, 28 acres more, and a plot at Killaghy", "21 Feb 1851", [1851, 2, 21], MU, "Incumbered Estates rental, estate of William Despard")
    person("IDUNNEJOHN1814", "John", "Dunne", "M")
    ev("IDUNNEJOHN1814", "RESI", "Residence", "14 Aug 1814", [1814, 8, 14], "Kilmaganny, Kilkenny, Ireland", "Mullinahone marriage register")
    fam("FDUNNE1814", "IDUNNEJOHN1814", "I262557482018", marr("14 Aug 1814", [1814, 8, 14], MU, "Mullinahone Catholic register, image read. Witnesses Michael and Mary Kickham and Michael Duggan"))


def powers_29dec2026(d):
    """The Powers of Tobernabrone and Ballygown, and Ralph and Michael Kennington in Ontario, from Ancestry hints. Runs once."""
    P, F, N = d["people"], d["families"], d["notes"]
    if "IPOWERMICHAEL_BG" in P: return
    TB, BG, PC = "Tobernabrone, Fiddown, Kilkenny, Ireland", "Ballygowan, Fiddown, Kilkenny, Ireland", "Piltown Church, Piltown, Kilkenny, Ireland"
    BA = "Barrie, Simcoe, Ontario, Canada"
    def ev(p, t, label, date, sort, place, n, value=None):
        e = {"type": t, "label": label, "date": date, "sort": sort, "note": n}
        if place: e["place"] = place
        if value: e["value"] = value
        P[p]["events"].append(e)
    def drop(p, t): P[p]["events"] = [e for e in P[p]["events"] if e["type"] != t]
    def person(pid, given, sur, sex, famc=None):
        P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": [famc] if famc else [], "fams": [], "events": [], "media": [], "aka": [], "cites": []}
        if famc: F[famc]["chil"].append(pid)
    def fam(fid, h, w, events, chil=()):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": list(chil), "events": events}
        P[h]["fams"].append(fid); P[w]["fams"].append(fid)
        for c in chil: P[c]["famc"] = [fid]
    def marr(date, sort, place, n): return {"type": "MARR", "label": "Marriage", "date": date, "sort": sort, "place": place, "note": n}
    j, m, a, an, k, mi, w = "IPOWERJOHN1859", "IPOWERMARGARET1858", "IPOWERANNEHANNAH", "IPOWERANNIE1889", "IPOWERKATHLEEN_TB", "IPOWERMICHAEL_TB", "IPOWERWILLIAM_TB"
    r, mk = "IKENRALPH1900", "IKENMICHAEL1902"
    person("IPOWERMICHAEL_BG", "Michael", "Power", "M")
    ev("IPOWERMICHAEL_BG", "OCCU", "Occupation", "20 Sep 1881", [1881, 9, 20], BG, "Named in his daughter Margaret's marriage register", "Farmer")
    person("IEGANHANNAH", "Hannah", "Egan", "F")
    fam("FPOWERMICHAEL_BG", "IPOWERMICHAEL_BG", "IEGANHANNAH", [], [m, a])
    F["FPOWERJOHN"]["events"].append(marr("20 Sep 1881", [1881, 9, 20], PC, "Civil marriage register, image read. Witnesses John Barry and John Egan"))
    ev(m, "RESI", "Residence", "2 Apr 1911", [1911, 4, 2], TB, "Census 1911 (index), house 11")
    ev(m, "DEAT", "Death", "bef Mar 1926", [1926, 3, 0], TB, "Civil death index, Thomastown, January to March 1926, aged 68")
    drop(j, "DEAT")
    ev(j, "RESI", "Residence", "18 Apr 1926", [1926, 4, 18], TB, "Census 1926 (index): widower, 67, with Kathleen and Michael")
    ev(j, "DEAT", "Death", "14 Apr 1955", [1955, 4, 14], TB, "Civil death register, image read: widower, 96, retired farmer; informant his son Michael")
    ev("IPOWERWILLIAM1825", "RESI", "Residence", "2 Apr 1911", [1911, 4, 2], TB, "Census 1911 (index), where he is 95")
    drop(a, "BIRT")
    ev(a, "BIRT", "Birth", "8 Sep 1868", [1868, 9, 8], "Whitechurch, Kilkenny, Ireland", "Ireland, Select Births and Baptisms (index): Anne, daughter of Michael Power and Hannah Egan")
    drop(an, "BIRT")
    ev(an, "BIRT", "Birth", "17 Dec 1888", [1888, 12, 17], TB, "Civil birth register, image read")
    ev(an, "RESI", "Residence", "2 Apr 1911", [1911, 4, 2], "Corloughan, Fiddown, Kilkenny, Ireland", "Census 1911 (index): visitor, dressmaker, in James and Hannah Kennington's house")
    ev(an, "DEAT", "Death", "17 Dec 1950", [1950, 12, 17], None, "Cemetery record, and civil death index, Dublin South")
    ev(an, "BURI", "Burial", "19 Dec 1950", [1950, 12, 19], "Deansgrange Burial Ground, Dublin, Ireland", "Cemetery record (index)")
    person("IGILLJOSEPH", "Joseph", "Gill", "M")
    ev("IGILLJOSEPH", "OCCU", "Occupation", "18 Aug 1914", [1914, 8, 18], None, "Marriage register; of Kilcock, Co. Kildare, son of Richard Gill, farmer", "Gardener")
    fam("FGILL1914", "IGILLJOSEPH", an, [marr("18 Aug 1914", [1914, 8, 18], "Kilternan, Dublin, Ireland", "Civil marriage register, image read")])
    ev(k, "BIRT", "Birth", "15 Apr 1900", [1900, 4, 15], TB, "Civil birth register, image read")
    person("IMURRAYJAMES1932", "James", "Murray", "M")
    ev("IMURRAYJAMES1932", "OCCU", "Occupation", "30 Nov 1932", [1932, 11, 30], None, "Marriage register; of 3 Benburb Street, Dublin, son of Francis Murray, farmer", "Shopkeeper")
    fam("FMURRAY1932", "IMURRAYJAMES1932", k, [marr("30 Nov 1932", [1932, 11, 30], "D\u00fan Laoghaire, Dublin, Ireland", "Civil marriage register, St Michael's, image read")])
    ev(mi, "BIRT", "Birth", "28 Oct 1890", [1890, 10, 28], TB, "Civil birth register, image read")
    ev(mi, "DEAT", "Death", "9 Feb 1972", [1972, 2, 9], None, "Find a Grave; probably him")
    ev(mi, "BURI", "Burial", "1972", [1972, 2, 10], "Piltown Church of Ireland, Kilkenny, Ireland", "Find a Grave; probably him")
    P[w]["given"] = "William Henry"
    P[w].setdefault("aka", []).append("William H. Powers")
    ev(w, "BIRT", "Birth", "14 Jun 1902", [1902, 6, 14], TB, "Illinois naturalisation record and draft card (index)")
    ev(w, "NATU", "Naturalisation", "21 Oct 1937", [1937, 10, 21], "Chicago, Cook, Illinois, USA", "Naturalisation index")
    ev(w, "OCCU", "Occupation", "1950", [1950, 4, 1], "Bremen Township, Cook, Illinois, USA", "Census 1950 (index)", "Express marker, Railway Express")
    ev(w, "DEAT", "Death", "1983", [1983, 0, 0], None, "Find a Grave")
    ev(w, "BURI", "Burial", "1983", [1983, 12, 0], "Terre Haute, Indiana, USA", "Roselawn Memorial Park (Find a Grave)")
    person("IPOWERSJOSEPHINE", "Josephine A.", "", "F")
    fam("FPOWERS1930", w, "IPOWERSJOSEPHINE", [marr("9 Jun 1930", [1930, 6, 9], "Valparaiso, Indiana, USA", "Illinois naturalisation record (index)")])
    person("IPOWERLIZZIE1895", "Elizabeth (Lizzie)", "Power", "F", "FPOWERJOHN")
    ev("IPOWERLIZZIE1895", "BIRT", "Birth", "abt 1895", [1895, 0, 0], TB, "Aged 6 in 1901 and 15 in 1911 (census index)")
    ev(r, "MILI", "Military service", "16 Jul 1922", [1922, 7, 16], "Kilkenny, Ireland", "National Army census, November 1922: volunteer, Military Police; next of kin Mrs H. Kennington, Ballygowan")
    ev(r, "IMMI", "Immigration", "2 May 1925", [1925, 5, 2], "Quebec, Canada", "Canadian passenger list (index): from Cobh, bound for Craigvale, Ontario")
    ev(r, "OCCU", "Occupation", "1940", [1940, 0, 0], BA, "Voters list, Simcoe North", "Yard foreman")
    ev(r, "DEAT", "Death", "1969", [1969, 0, 0], None, "Find a Grave")
    ev(r, "BURI", "Burial", "1969", [1969, 1, 0], BA, "Barrie Union Cemetery (Find a Grave)")
    person("IJOHNSTONELIZABETH1905", "Elizabeth", "Johnston", "F")
    ev("IJOHNSTONELIZABETH1905", "BIRT", "Birth", "abt 1905", [1905, 0, 0], "Scotland", "Aged 28 at marriage")
    fam("FKENRALPH1933", r, "IJOHNSTONELIZABETH1905", [marr("15 Jun 1933", [1933, 6, 15], BA, "Ontario marriage certificate, image read. Witnesses Michael Kennington and Margaret Johnston")])
    person("ISWEENEYLORNA", "Lorna Lillian", "Sweeney", "F")
    fam("FKENMICHAEL1935", mk, "ISWEENEYLORNA", [marr("2 Oct 1935", [1935, 10, 2], "Churchill, Simcoe, Ontario, Canada", "Ontario marriages (index)")])
    N["IKENRALPH1839"] = [n.replace("third for a heifer calf, 1902;", "third for a heifer calf, 1902; first for a dairy cow in milk, 1903;").replace("6 September 1902 and 10 September 1904; Waterford News, 9 September 1904", "6 September 1902 and 10 September 1904; Waterford News, 18 September 1903 and 9 September 1904") for n in N["IKENRALPH1839"]]
    N[an] = []
    N[j] = [n.replace(" Annie Power sent a wreath, so she was probably still living and unmarried.", " Annie had died in 1950, so the Annie Power who sent a wreath was someone else.").replace(" His own parentage beyond William has not been looked for.", "") for n in N[j]]


def michael_grave_29dec2026(d):
    """Michael Kennington and Lorna Sweeney's gravestone, Barrie. Runs once."""
    P, BA = d["people"], "Barrie, Simcoe, Ontario, Canada"
    if any(e["type"] == "DEAT" for e in P["IKENMICHAEL1902"]["events"]): return
    G = "Gravestone, Barrie Union Cemetery"
    for p, t, label, date, y, place in (("IKENMICHAEL1902", "DEAT", "Death", "1964", 1964, None), ("IKENMICHAEL1902", "BURI", "Burial", "1964", 1964, BA), ("ISWEENEYLORNA", "BIRT", "Birth", "1913", 1913, None), ("ISWEENEYLORNA", "DEAT", "Death", "1995", 1995, None)):
        e = {"type": t, "label": label, "date": date, "sort": [y, 0, 0], "note": G}
        if place: e["place"] = place
        P[p]["events"].append(e)


def rice_griffith_29dec2026(d):
    """John and James Rice at Tullamaine in Griffith's Valuation, 1849. Runs once."""
    P, F, TU = d["people"], d["families"], "Tullamaine, Callan, Kilkenny, Ireland"
    if "IRICEJAMES_TM" in P: return
    P["IRICEJAMES_TM"] = {"id": "IRICEJAMES_TM", "given": "James", "surname": "Rice", "sex": "M", "famc": ["FRICETULLAMAINE"], "fams": [], "events": [], "media": [], "aka": [], "cites": []}
    F["FRICETULLAMAINE"]["chil"].append("IRICEJAMES_TM")
    n = "Griffith's Valuation, Tullamaine (Ashbrook), no. 6: John and James Rice, 100 acres 1 rood 18 perches, from Viscount Ashbrook"
    P["IRICEJAMES_TM"]["events"].append({"type": "RESI", "label": "Residence", "date": "May 1849", "sort": [1849, 5, 0], "place": TU, "note": n})
    P["IRICEJOHN1802"]["events"].append({"type": "RESI", "label": "Residence", "date": "May 1849", "sort": [1849, 5, 0], "place": TU, "note": n + ". He also held no. 11, 14 acres 2 roods 37 perches"})


def henry_line_24dec2026(d):
    """Henry McCarthy's son Patrick Henry and his family, Main Street, Kilfinane (24 Dec 2026). Runs once."""
    P, F = d["people"], d["families"]
    if "IMCCPATRICKHENRY1849" in P: return
    K, B = "Kilfinane, Limerick, Ireland", "Bosnetstown, Kilfinane, Limerick, Ireland"
    C01, C11, C26 = "Census 1901 (index), Kilfinnane town, house 186", "Census 1911 (index), Main Street, house 84", "Census 1926 (index), Main Street, Kilfinane"
    G76, G77 = "Historic Graves LI-KLFN-0076, Kilfinane Old", "Historic Graves LI-KLFN-0077, Kilfinane Old"
    def ev(t, label, date, sort, place, n=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if n: x["note"] = n
        return x
    def r01(n): return ev("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], K, C01 + ": " + n)
    def r11(n): return ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], K, C11 + ": " + n)
    def r26(n, pl=K): return ev("RESI", "Residence", "18 Apr 1926", [1926, 4, 18], pl, n)
    def person(pid, given, sur, sex, events, famc=(), fams=(), aka=()):
        P[pid] = {"id": pid, "given": given, "surname": sur, "sex": sex, "famc": list(famc), "fams": list(fams), "events": events, "media": [], "aka": list(aka), "cites": []}
    A, D = "FMCCPOWER", "FMCCOROURKE"
    person("IMCCPATRICKHENRY1849", "Patrick Henry", "McCarthy", "M", [ev("BIRT", "Birth", "1849", [1849, 0, 0], K, G76), ev("OCCU", "Merchant", "", None, K, C01), r01("51, with his mother Ellen, 70, a widow, his wife, his brother Thomas H. and four sons"), ev("DEAT", "Death", "1904", [1904, 0, 0], K, G76)], ["F10"], [A])
    person("IMCCTHOMASH1855", "Thomas H", "McCarthy", "M", [ev("BIRT", "Birth", "abt 1855", [1855, 0, 0], K, "From his age in 1901"), r01("46, merchant, single, brother of Patrick H.")], ["F10"])
    person("IPOWERMARYANN1861", "Mary Ann", "Power", "F", [ev("BIRT", "Birth", "abt 1861", [1861, 0, 0], "Thomastown, Kilfinane, Limerick, Ireland", "40 in 1901, 50 in 1911 and 66 in 1926. Her gravestone says 1866. Birthplace from the 1901 census"), r01("40, merchant"), r11("50, widow, shopkeeper"), r26(C26 + ": 66, widow, in her son Daniel's house"), ev("DEAT", "Death", "1947", [1947, 0, 0], K, G76)], [], [A], ["Marianne McCarthy"])
    F["F10"]["chil"] += ["IMCCPATRICKHENRY1849", "IMCCTHOMASH1855"]
    KIDS = ["IMCCHENRY1885", "IMCCTHOMASE1890", "IMCCJUSTIN1893", "IMCCDANIELP1897", "IMCCPATRICK1901"]
    F[A] = {"id": A, "husb": "IMCCPATRICKHENRY1849", "wife": "IPOWERMARYANN1861", "chil": KIDS, "events": []}
    person(KIDS[0], "Henry", "McCarthy", "M", [ev("BIRT", "Birth", "1885", [1885, 0, 0], K, G76), r01("15, scholar"), r11("28, shopkeeper, single"), r26("Census 1926 (index), Ballyroe Upper: Henry P., 41, single, boarder. Probably him", "Ballyroe Upper, Kilfinane, Limerick, Ireland"), ev("DEAT", "Death", "1926", [1926, 0, 0], K, G76)], [A])
    person(KIDS[1], "Thomas E", "McCarthy", "M", [ev("BIRT", "Birth", "abt 1891", [1891, 0, 0], K, "10 in 1901, 19 in 1911, 36 in 1926"), r01("10, scholar"), r11("19, shopkeeper, single"), r26("Census 1926 (index): 36, farmer, single", B), ev("DEAT", "Death", "23 Mar 1966", [1966, 3, 23], B, "Of Castle Farm; named on the stone put up for Henry McCarthy (" + G77 + ")")], [A])
    person(KIDS[2], "Justin", "McCarthy", "M", [ev("BIRT", "Birth", "1893", [1893, 0, 0], K, "His own statement of 1952 (Bureau of Military History, WS 659)"), ev("OCCU", "Civil servant", "1952", [1952, 3, 21], "Monkstown, Dublin, Ireland", "Of 1 Belgrave Square (WS 659)"), r01("7, scholar"), ev("MILI", "Volunteer officer", "1915 to 1921", [1915, 0, 0], K, "First lieutenant of the Kilfinane company from 1915; commanded the 5th (Galtee) Battalion from October 1920, after his cousin Jack had gone on the run (Bureau of Military History, WS 883 and WS 659)")], [A], aka=["Justin MacCarthy"])
    person(KIDS[3], "Daniel Patrick", "McCarthy", "M", [ev("BIRT", "Birth", "4 Feb 1897", [1897, 2, 4], K, "Date from a public tree on Ancestry; the censuses agree with the year"), r01("4"), r11("14, scholar"), ev("MILI", "Battalion intelligence officer", "1920", [1920, 0, 0], K, "'My cousin, Mr. D.P. MacCarthy' in Jack MacCarthy's statement (Bureau of Military History, WS 883)"), r26(C26 + ": 29, with his wife Helena, his mother, his brother Patrick and two small daughters"), ev("DEAT", "Death", "Aug 1986", [1986, 8, 0], K, "From a public tree on Ancestry")], [A], [D], ["Dan MacCarthy"])
    person(KIDS[4], "Patrick", "McCarthy", "M", [ev("BIRT", "Birth", "abt 1901", [1901, 0, 0], K, "10 in 1911, 24 in 1926"), r11("10, scholar"), r26(C26 + ": 24, single, in his brother Daniel's house")], [A])
    person("IOROURKEHELENA1897", "Helena", "O'Rourke", "F", [ev("BIRT", "Birth", "abt 1897", [1897, 0, 0], "Limerick, Ireland", "28 in 1926"), r26(C26 + ": 28, married two years"), ev("DEAT", "Death", "1971", [1971, 0, 0], K, "From a public tree on Ancestry")], [], [D], ["Lena O'Rourke"])
    F[D] = {"id": D, "husb": KIDS[3], "wife": "IOROURKEHELENA1897", "chil": [], "events": []}
    note(KIDS[3], "Nine children are named in the death notice of his son Monsignor Justin MacCarthy, who died in California on 2 January 2025: Sister Frances Colombiere, Breeda, Helen, Tom, Pat, Father Donal, Father Liam, Father John and Justin. Four of the six sons were priests (rip.ie). The two daughters of 1926 were Mary, 1, and Bridget, a baby.")
    note(KIDS[2], "His statement of 21 March 1952 (Bureau of Military History, WS 659) says he was born at Kilfinane in 1893 and went to St Munchin's College, Limerick. Secretary of the Kilfinane Sinn Fein club and Gaelic League branch from 1917; quartermaster of the company in 1918; on outpost duty at the attacks on Ballylanders and Kilmallock barracks; joined the East Limerick column in July 1920; commanded the battalion from October 1920, and a battalion column of fifteen from May 1921 to the Truce. He was then a civil servant. Text read by machine from the PDF, 24 Dec 2026.")
    note(KIDS[2], "Not the Justin of Ballyeagogue, a farmer's son of 11 in 1911. That boy's father, Justin H., aged 65 in 1926, may be another son of Henry (died 1871): Patrick H. and Thomas H. have the same initial. No record says so.")
    note("I262552668185", "His son Patrick Henry's family are confirmed as kin by Jack MacCarthy, grandson of Henry's brother John. In his statement of 1953 Jack calls both Justin and D. P. MacCarthy of Kilfinane 'my cousin'. If Henry and John were brothers, they were second cousins.")
    note("I262552336254", "The sign 'John McCarthy and Sons' in Kilfinane is probably his name. A customer wrote to 'Messrs John McCarthy and Son, Kilfinane' on 1 June 1904, seventeen years after he died, when his son Thomas had the shop (Nationalist and Leinster Times, 25 June 1904). The firm still had the name in 2025.")
    note("I262552326992", "Justin and D. P. MacCarthy, the cousins he names, are now on the tree: sons of Patrick Henry McCarthy of Main Street. The arms dump that the police found at Thomastown in May 1921 was in the farmyard of 'relatives of mine' (WS 883). Mary Ann Power, Justin's mother, was born at Thomastown, so they may have been her people.")

def pub_24dec2026(d):
    """The McCarthy shop in Kilfinane, and Henry McCarthy's descendants (24 Dec 2026). Notes only."""
    note("I262552668185", "Father of Patrick Henry McCarthy (1849 to 1904), merchant, who had his mother Ellen living with him in 1901 and married Mary Ann Power (Historic Graves LI-KLFN-0076). In 1911 Mary Anne, a widow and shopkeeper, was at 84 Main Street with her sons Henry, 28, Thomas, 19, Daniel, 14, and Patrick, 10. Thomas E. McCarthy of Castle Farm, who died on 23 March 1966, is named on the stone that Ellen put up for Henry (LI-KLFN-0077), which supports the link.")
    note("I262552510714", "On 7 July 1819 Patrick McCarthy, shopkeeper, agreed to buy a house and yard on the south side of the street in Kilfinane from Timothy Horgan, victualler, for 46 pounds (deed memorial registered 7 July 1824, quoted by the Kilfinane Coshlea Historical Society, 'John McCarthy and Sons, Funeral Directors'). The society says that six generations of McCarthys followed him there. Almost certainly this Patrick.")
    note("I262552053966", "He began the firm's funeral ledgers in 1907. They run to 1981 and record 3,274 funerals (Kilfinane Coshlea Historical Society, 'John McCarthy and Sons, Funeral Directors').")
    note("I262552337659", "A plaque on the family's old premises in Kilfinane calls him proprietor in the 1920s and 30s (Kilfinane Coshlea Historical Society).")

def marriage_24dec2026(d):
    """Tom McCarthy the hurler married at Kilfinane, not in America (24 Dec 2026). Runs once."""
    p = d["people"]["I262552337659"]
    if any(e["type"] == "MARR" for e in p["events"]): return
    p["events"].append({"type": "MARR", "label": "Marriage", "date": "1 Mar 1938", "sort": [1938, 3, 1], "place": "Kilfinane, Limerick, Ireland", "note": "To Christina Rodgers; witnesses Patrick McCarthy and Rose Riordan (certificate from the Kilfinane register, copied 26 July 1988, in the family album)"})
    note("I262552337659", "Two essays about him in the Schools' Collection (National Folklore Collection, volume 510, pages 265 to 267, Kilfinane convent school) were written shortly before he left for America in 1938. One gives his birth as 1903; the records say 1905. One says that his wife had gone to America before him.")
    note("I262552337659", "Richie McCarthy of Kilfinane, who won an All-Ireland with Limerick in 2018, is a cousin according to an article by his brother (Irish Examiner, 25 August 2018).")

def tour_24dec2026(d):
    """Tom McCarthy on Limerick's American tour of May and June 1936 (24 Dec 2026). Runs once."""
    p = d["people"]["I262552337659"]
    if any(e["label"] == "American tour" for e in p["events"]): return
    p["events"].append({"type": "EVEN", "label": "American tour", "date": "May 1936", "sort": [1936, 5, 9], "place": "Yankee Stadium, New York, USA", "note": "With the Limerick hurlers. Sailed from Cobh on the Manhattan on 9 May; beat New York at Yankee Stadium on 17 and 24 May for the Reeves Cup, then a Boston team; back in Limerick on 9 June (Cork Examiner, 9 May 1936, page 10; Kerryman, 30 May 1936; Limerick Leader, 10 June 1936, page 3)"})
    note("I262552337659", "New York also had a McCarthy in the matches of May 1936, Teddy. The Kerryman's line-ups of 30 May list one McCarthy on each side.")

def sport_24dec2026(d):
    """Tom McCarthy the hurler: birth date, sailing, medals checked against the GAA's record book (24 Dec 2026). Runs once."""
    p = d["people"]["I262552337659"]
    if any("Manhattan" in (e.get("note") or "") for e in p["events"]): return
    for e in p["events"]:
        if e["type"] == "BIRT": e.update(date="10 Aug 1905", sort=[1905, 8, 10], place="Kilfinane, Limerick, Ireland", note="Social Security Death Index and his draft card of 1940")
        if e["label"] == "Hurler": e["note"] = "Full-back for Limerick. All-Ireland medals 1934 and 1936, Munster 1933 to 1936, Railway Cups 1934, 1935, 1937 and 1938. His obituary gives five League medals, 1934 to 1938; the GAA's record book has him in the winning teams of 1935 to 1938. In New York he led the reorganisation of the Limerick team in 1951 and managed it to the 1962 championship"
    p["events"].append({"type": "EMIG", "label": "Emigration", "date": "30 Jul 1938", "sort": [1938, 7, 30], "place": "Cobh, Cork, Ireland", "note": "Sailed on the Manhattan for the United States (cutting in the family album)"})
    note("I262552337659", "Handball: with Willie Hannon, runner-up in the county junior hard ball doubles of 1926 (Seamus O Ceallaigh, 'Great Limerick Sportsmen: Tommy McCarthy of Kilfinane', Limerick Leader, 1960s). He was home with his wife in September 1964 (Evening Echo, 2 September, page 4). In 1968 the Kilfinane under-14 club named its 'Youths' Hero' award after him (Evening Echo, 21 August, page 8).")

def barrys_athletes_24dec2026(d):
    """Tom, Jack and Jim Barry; William's death; who Kathleen MacCarthy's husband was (24 Dec 2026). Runs once."""
    P, F = d["people"], d["families"]
    if "IBARRYTHOMAS1879" in P: return
    B, G = "Ballylegan, Kilworth, Cork, Ireland", "Glanworth, Cork, Ireland"
    def ev(t, label, date, sort, place, n=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if n: x["note"] = n
        return x
    def person(pid, given, sex, events, famc=(), fams=(), aka=()):
        P[pid] = {"id": pid, "given": given, "surname": "Barry", "sex": sex, "famc": list(famc), "fams": list(fams), "events": events, "media": [], "aka": list(aka), "cites": []}
    TOM, WM = "Evening Echo, 24 May 1969, page 1", "Irish Examiner, 25 April 1959, page 6"
    K = "FBARRYBYRNE"
    person("IBARRYTHOMAS1879", "Thomas J", "M", [ev("BIRT", "Birth", "20 Aug 1879", [1879, 8, 20], B, "Date from Wikipedia. His obituary calls him a native of Ballylegan, aged 89"),
        ev("OCCU", "Occupation", "1917 to 1969", [1917, 0, 0], "Cork, Ireland", "Auctioneer (" + TOM + ")"), ev("DEAT", "Death", "23 May 1969", [1969, 5, 23], "Cork, Ireland", "Date from Wikipedia; the Cork Weekly Examiner says Saturday, which was the 24th")], [K], aka=["Tom Barry"])
    person("IBARRYJOHN_HURLER", "John", "M", [], [K], aka=["Jack Barry"])
    person("IBARRYJAMES_HURLER", "James", "M", [], [K], aka=["Jim Barry"])
    F[K]["chil"] += ["IBARRYTHOMAS1879", "IBARRYJOHN_HURLER", "IBARRYJAMES_HURLER"]
    note("IBARRYTHOMAS1879", "Went to London in 1895 as an apprentice in the furniture trade; hurled and played football for London; sworn into the IRB at Dr Mark Ryan's house. In Dublin from 1906, vice-president of the Wolfe Tone Memorial Committee. In Cork from 1911: Volunteers, president of the Young Ireland Society 1912 to 1916, and on the march to Macroom at Easter 1916 (" + TOM + "; Sunday Independent, 13 February 1966, page 2; Holly Bough, 1958, page 66). The 1966 article calls Dr David Barry his brother.")
    note("IBARRYTHOMAS1879", "Not the Captain Thomas Barry of Glanworth who made the statement of 1950. That man was in the 1910s a farmer's son at home with his mother, a sister and a brother David.")
    for pid in ("IBARRYJOHN_HURLER", "IBARRYJAMES_HURLER"): note(pid, "William's obituary (" + WM + ") says that his brothers Tom, Jack and Jim were All-Ireland hurlers with London Irish. The team list for the final of 2 August 1903 has T. Barry and one J. Barry.")
    note("IBARRYJAMES_HURLER", "A James Barry of Ballylegan won the men's hornpipe at a feis in 1902 (Freeman's Journal, 2 July 1902, page 6). Probably him.")
    P["IBARRYWILLIAM1889"]["events"].append(ev("DEAT", "Death", "20 Apr 1959", [1959, 4, 20], B, "Irish Independent, 21 April 1959, page 1"))
    note("IBARRYWILLIAM1889", "Obituary (" + WM + "): one of ten brothers, all athletes; Irish mile champion. The title has not been confirmed in the papers of the time. W. Barry of Glanworth was entered for championship races in 1909 (Freeman's Journal, 17 July, page 11).")
    note("IBARRYWILLIAM1889", "Liam Lynch generally broke his journeys at William Barry's, Ballylegan, and later at P. Reynolds's (notes by Thomas Barry, National Library of Ireland, Florence O'Donoghue Papers).")
    P["IBARRYEUGENE1871"]["events"].append(ev("DEAT", "Death", "bef 8 Sep 1951", [1951, 9, 0], B, "Vote of sympathy, Irish Examiner, 8 September 1951, page 1"))
    note("IBARRYHANNAH1893", "'Johanna (Babe), daughter of the late Timothy and Mrs Barry, Ballylegan', is in a notice in the Irish Examiner of 31 October 1928, page 1, which seems to be of her marriage or engagement. Not read in full.")
    # Kathleen's husband
    D = P["IBARRYDAVID"]; D["famc"] = ["FBARRYSTRING"]
    D["events"] = [ev("BIRT", "Birth", "abt 1891", [1891, 0, 0], G, "9 in the census of 1901, 20 in 1911. The Kerryman says he was born at Parkclough"),
        ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], G, "Census 1911 (index), String, house 6: David, 20, with his parents David and Mary")] + D["events"] + [
        ev("DEAT", "Death", "15 Mar 1947", [1947, 3, 15], "Mount Merrion, Dublin, Ireland", "Irish Press, 18 March 1947, page 10"), ev("BURI", "Burial", "17 Mar 1947", [1947, 3, 17], "Fermoy, Cork, Ireland", "Kilcrumper Cemetery (Irish Examiner, 18 March 1947, page 4)")]
    person("IBARRYDAVID1853", "David", "M", [ev("BIRT", "Birth", "abt 1852", [1852, 0, 0], "Co Cork, Ireland", "50 in 1901, 58 in 1911"), ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], G, "Census 1911 (index), String, house 6")], fams=["FBARRYSTRING"])
    person("IBARRYMARY1859", "Mary", "F", [ev("BIRT", "Birth", "abt 1860", [1860, 0, 0], "Co Cork, Ireland", "40 in 1901, 52 in 1911"), ev("RESI", "Residence", "2 Apr 1911", [1911, 4, 2], G, "Census 1911 (index), String, house 6")], fams=["FBARRYSTRING"])
    P["IBARRYMARY1859"]["surname"] = ""
    F["FBARRYSTRING"] = {"id": "FBARRYSTRING", "husb": "IBARRYDAVID1853", "wife": "IBARRYMARY1859", "chil": ["IBARRYDAVID"], "events": []}
    note("IBARRYDAVID", "How he was identified: his chief mourners in 1947 were his brothers Patrick, Timothy and Richard and his sisters, with three of Kathleen's MacCarthy brothers. The census house at String, Glanworth, has David, 20, Patrick, 18, Timothy, 16, and Richard, 14, in 1911. The Barrys of Parkclough and of Ballylegan are named together as his relations; how they were related is not known.")
    note("IBARRYDAVID", "Thomas Barry's signed statement (Bureau of Military History, WS 430) bears out the obituary. David Barry, manager of the co-op, received despatches and arms from Dublin for the brigade in 1919 and 1920 (page 4); Davy Barry was arrested in 1920 and sent to Wormwood Scrubs (page 6); David Barry of Glanworth, dead by 1950, was with the East Limerick column (page 33).")
    note("IBARRYDAVID", "Obituaries (Cork Examiner, 17 March 1947; Kerryman, 22 March 1947, page 7): apprenticed at Dunlea's hardware shop, Fermoy; hunger strike at Wormwood Scrubs; East Limerick flying column, wounded in an ambush; adjutant of the Cork No. 2 Brigade; registrar of the Dail District Court; Gaelic League organiser; county councillor. Captain Thomas Barry's own brother David, interned at Ballykinlar from November 1920, was another man.")

def barrys_24dec2026(d):
    """The Barrys of Ballylegan, from the censuses and Thomas Barry's statement (24 Dec 2026). Runs once."""
    P, F = d["people"], d["families"]
    if "IBARRYWILLIAM1889" in P: return
    B = "Ballylegan, Kilworth, Cork, Ireland"
    C1, C2 = [1901, 3, 31], [1911, 4, 2]
    T01, T11 = "Census 1901 (Ballylegan house 2, Glanworth West)", "Census 1911 (Ballylegan house 9, Glanworth West)"
    def ev(t, label, date, sort, n): return {"type": t, "label": label, "date": date, "sort": sort, "place": B, "note": n}
    kids = [("IBARRYEUGENE1871", "Eugene", "M", 1871, 30, 40, []), ("IBARRYEDMOND1876", "Edmond", "M", 1876, 25, 35, []), ("IBARRYBRIDGET1879", "Bridget", "F", 1879, 22, None, []),
            ("IBARRYKATHLEEN1885", "Kathleen", "F", 1885, 16, 24, []), ("IBARRYRICHARD1886", "Richard", "M", 1886, 15, None, ["Richard B Barry"]), ("IBARRYWILLIAM1889", "William", "M", 1889, 12, 21, []),
            ("IBARRYGEORGE1891", "George", "M", 1891, 10, None, []), ("IBARRYHANNAH1893", "Hannah", "F", 1893, 7, 18, ["Annie Barry"])]
    for pid, given, sex, y, a1, a2, aka in kids:
        E = [ev("BIRT", "Birth", "abt %d" % y, [y, 0, 0], "From the age in the census"), ev("RESI", "Residence", "31 Mar 1901", C1, "%s: aged %d, with parents Timothy and Hannah" % (T01, a1))]
        if a2: E.append(ev("RESI", "Residence", "2 Apr 1911", C2, "%s: aged %d, with parents Timothy and Hannah" % (T11, a2)))
        P[pid] = {"id": pid, "given": given, "surname": "Barry", "sex": sex, "famc": ["FBARRYBYRNE"], "fams": [], "events": E, "media": [], "aka": aka, "cites": []}
        F["FBARRYBYRNE"]["chil"].append(pid)
    for pid, a1, a2 in (("IBARRYTIMOTHY", 63, 76), ("I262553311262", 50, 70)):
        P[pid]["events"] += [ev("RESI", "Residence", "31 Mar 1901", C1, "%s: aged %d" % (T01, a1)), ev("RESI", "Residence", "2 Apr 1911", C2, "%s: aged %d; married 45 years, fifteen children, all living" % (T11, a2))]
    WS = "Thomas Barry's statement, 29 September 1950 (National Library of Ireland, MS 31,321)"
    note("IBARRYHANNAH1893", "Taken to be the 'Annie', 7, of 1901 and the 'Hannah', 18, of 1911.")
    note("IBARRYWILLIAM1889", "Munster brigade officers met at 'William Barry's, Ballylagan, Glanworth' in January 1921, with Liam Lynch presiding, and the house heads the list of Glanworth billets (" + WS + ", pages 22 and 23). William Barry (String, Glanworth), lieutenant of the company, was another man.")
    note("I262552326992", "How the Barrys were his cousins: Hannah Barry of Ballylegan was born Byrne, sister of his mother's mother, Kate Byrne. Her children, among them Dr David and William, were his mother's first cousins.")
    note("I262552326992", "Thomas Barry, who commanded the Castletownroche battalion, says that Jack led the section at the Mitchelstown end in the ambush at Glenacurrane in December 1920. Afterwards he told Barry that the fire in one lorry had gone out, and the party that went back found two dozen bombs in it (" + WS + ", pages 7 and 8). The two columns then sheltered for a day or two at Kilclooney.")

def nationalists_23dec2026(d):
    """Jack MacCarthy's own account and the aeroplane, and the Kilclooney claim (23 Dec 2026). Runs once."""
    note("I262552326992", "In his witness statement of 1953 (Bureau of Military History, WS 883) he says he was born at Sycamore Lodge, Kilfinane, on 8 November 1896, went to Clongowes in 1909 and to St Colman's, Fermoy, in 1911, was elected captain of the Kilfinane company about 1915, and joined the I.R.B. in 1918. In August 1920 he walked out of his shop past a sentry while soldiers were searching it. He was then on the run with cousins, the Barrys of Ballylegan, Glanworth. Text read by machine from the PDF, 23 Dec 2026.")
    note("I262552326992", "He was in charge of the men who fired on an RAF Bristol Fighter that came down at Bosnetstown, Kilfinane, on 8 or 9 February 1921 (University of Limerick P46; Irish Press, 14 November 1950; Landscapes of Revolution). The account he quotes in WS 883 calls him Sean McCarthy. Sources disagree on whether the shots brought it down. Its propeller is in the National Museum, HE:EW.1557.")
    note("I262552326992", "Cousins he names: Justin MacCarthy, who took over his battalion in August 1920; D. P. MacCarthy, battalion intelligence officer; Dr David Barry and Thomas Barry of Ballylegan. His sister Kathleen married a David Barry, who may be of the same family. The Barrys are now explained: see the note of 24 Dec 2026.")
    note("IONEILLPHILIP", "Reported in 1867, which bears out the Southern Star's story of 1911: arrested at Killeagh on Friday 29 March (Cork Examiner, 1 April 1867, page 2) and brought before Mr Ryan, R.M., at Midleton on 10 April, where the informer Daniel Doyle, a blacksmith, twice failed to pick him out and he was discharged (Cork Constitution, 11 April 1867, page 3). Philip O'Neill of Ballydaniel, a Crown witness at the trials that May, was a different man.")
    note("IONEILLJOHN_BOSTON", "Only Crowley, McClure and Edward Kelly were at Kilclooney Wood on 31 March 1867 (Cork Examiner, 1 April 1867, and later histories). The claim that John and a brother were 'survivors' of it rests on their nephew's letter of 1933. The brother cannot have been Philip, who had been arrested on 29 March and was in Midleton bridewell. Thomas, who also went to Boston, is possible, but nothing says so.")

def moses_indiana_23dec2026(d):
    """Moses of Shelbyville, Robert the councilman's family and Lieutenant Robert E. Kennington (23 Dec 2026, night). Runs once."""
    P, F = d["people"], d["families"]
    if "IKENMOSES1840" in P: return
    IND, SHEL = "Indianapolis, Indiana, USA", "Shelbyville, Shelby, Indiana, USA"
    SEEN, IDX = "Indiana death certificate (Ancestry, image read 23 Dec 2026)", "Indiana death certificates (Ancestry index)"
    STAR = "Indianapolis Star, 25 June 1910, page 14, and Indianapolis News, 24 June 1910, page 26 (previews on Newspapers.com; the full notices not read)"
    def ev(t, label, date, sort, place=None, n=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if n: x["note"] = n
        return x
    def person(pid, given, surname, sex, events, famc=(), fams=(), aka=()):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": list(famc), "fams": list(fams), "events": events, "media": [], "aka": list(aka), "cites": []}
    def fam(fid, h, w, chil, events=()):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": list(chil), "events": list(events)}
    J, M, R, L = "FKENJOHN1785", "FKENMOSES1866", "FKENROBERT1854", "FKENRALPH1892"
    person("IKENMOSES1840", "Moses", "Kennington", "M", [ev("BIRT", "Birth", "abt 1840", [1840, 0, 0], "Ireland", "Aged 30 in 1870 and 38 in 1880. The death index says 60 in 1887"),
        ev("RESI", "Residence", "1867", [1867, 0, 0], IND, "City directory: blacksmith, 248 West McCarty Street"), ev("RESI", "Residence", "1868", [1868, 0, 0], IND, "City directory: blacksmith, corner of Georgia and West"),
        ev("RESI", "Residence", "1870", [1870, 0, 0], SHEL, "Census: blacksmith, with his wife Mary"), ev("RESI", "Residence", "1880", [1880, 0, 0], SHEL, "Census (index): blacksmith, East Jackson Street; could not read or write"),
        ev("DEAT", "Death", "6 Sep 1887", [1887, 9, 6], SHEL, "Indiana WPA death index: Moses Kennington, 60. Probably him, though the age does not fit the censuses")], [J], [M])
    ch = F[J]["chil"]; ch.insert(ch.index("IKENRICHARD1843"), "IKENMOSES1840")
    person("IBARRETTMARY", "Mary", "Barrett", "F", [ev("BIRT", "Birth", "Jun 1826", [1826, 6, 0], "Ireland", "Census of 1900; the census of 1870 makes her 36")], fams=[M])
    person("IKENRICHARD1867W", "Richard", "Kennington", "M", [ev("BIRT", "Birth", "abt 1867", [1867, 0, 0], "Indiana, USA"), ev("DEAT", "Death", "17 Oct 1932", [1932, 10, 17], "Seattle, King, Washington, USA", "Washington death records (Ancestry index): parents Moses Kennington and Mary Barrett")], [M])
    person("IKENJOSEPHM1871", "Joseph Moses", "Kennington", "M", [ev("BIRT", "Birth", "20 Nov 1871", [1871, 11, 20], SHEL), ev("DEAT", "Death", "31 Jan 1945", [1945, 1, 31], IND, SEEN + ": railway engineer; parents Mose Kennington and Mary Barrett, both born in Ireland; buried at St Joseph's, Shelbyville")], [M])
    fam(M, "IKENMOSES1840", "IBARRETTMARY", ["IKENRICHARD1867W", "IKENJOSEPHM1871"], [ev("MARR", "Marriage", "16 Jun 1875", [1875, 6, 16], "Marion, Indiana, USA", "Indiana marriages (Ancestry index). Their sons were born before this date")])
    note("IKENMOSES1840", "Whose son was he? No record found so far names his parents. For John the blacksmith: he was a blacksmith too; he was in Indianapolis in 1867 and 1868 beside Robert, who was very probably John's son; he had sons called Richard, Henry and Joseph; and another member's tree gives John a son Moses, without a source. Against certainty: there were three Moses Kenningtons at Ballyglassoon in 1850, and he could be a son of one of them. A third tree makes him the son of a Moses born in 1827 and a Lyndon, which rests on the age of 60 in the death index.")
    note("IKENMOSES1840", "The Moses Kennington, 39, who landed at New York on the Parthia on 14 April 1881 is a different man: an English builder travelling with three children (passenger list read).")
    Z = P["IKENROBERT1832"]; Z["fams"].append(R)
    Z["events"][0]["place"] = "Kilkenny, Ireland"
    Z["events"].insert(1, ev("OCCU", "Occupation", "1869 to 1875", [1869, 5, 0], IND, "Member of the Common Council of Indianapolis (Sulgrove, History of Indianapolis and Marion County; city directories of 1869 and 1871; council proceedings)", ))
    note("IKENROBERT1832", "His obituaries call him one of the best known Democratic politicians of the South Side and a native of Kilkenny, born on 1 January 1832. He landed in 1849, went into blacksmithing, worked for the 'Bee Line' railway, sat on the council for six years, was assistant street commissioner and then a contractor, and retired in 1895. They name two sisters: Mrs Dennis McGrath and Mrs Kate Smith (" + STAR + ").")
    note("IKENROBERT1832", "Blacksmith in 1860 and 1871, bar-keeper in 1867, saloon and bowling alley in 1868, grocer in 1880, street contractor in 1893 (censuses, directories, and the Indianapolis News, 15 November 1893).")
    person("IKENBRIDGET1834", "Bridget", "", "F", [ev("BIRT", "Birth", "abt 1833", [1833, 0, 0], "Ireland"), ev("DEAT", "Death", "22 May 1903", [1903, 5, 22], IND, IDX)], fams=[R])
    person("IKENCATHERINE1858", "Catherine", "Kennington", "F", [ev("BIRT", "Birth", "abt 1858", [1858, 0, 0], "Iowa, USA", "Census of 1860; later censuses say Indiana")], [R], aka=["Catherine Brennan", "Kate Kennington"])
    person("IKENJOHNR1859", "John R", "Kennington", "M", [ev("BIRT", "Birth", "18 Jul 1859", [1859, 7, 18]), ev("DEAT", "Death", "20 Oct 1931", [1931, 10, 20], IND, IDX + ": son of Robert and Bridget")], [R])
    person("IKENELIZABETH1865", "Elizabeth", "Kennington", "F", [ev("BIRT", "Birth", "13 Oct 1865", [1865, 10, 13], IND), ev("DEAT", "Death", "22 May 1902", [1902, 5, 22], IND, IDX)], [R], aka=["Lizzie Kennington"])
    person("IKENANNA1871", "Anna C", "Kennington", "F", [ev("BIRT", "Birth", "abt 1871", [1871, 0, 0], IND)], [R], aka=["Anna Clark"])
    person("IKENFRANK1875", "Frank", "Kennington", "M", [ev("BIRT", "Birth", "13 Sep 1875", [1875, 9, 13], IND), ev("DEAT", "Death", "Feb 1953", [1953, 2, 0], IND, "Find a Grave index")], [R])
    fam(R, "IKENROBERT1832", "IKENBRIDGET1834", ["IKENCATHERINE1858", "IKENJOHNR1859", "IKENELIZABETH1865", "IKENANNA1871", "IKENFRANK1875"], [ev("MARR", "Marriage", "1854", [1854, 0, 0], None, "Census of 1900: married 46 years")])
    person("IKEALINGEFFIE", "Effie Belle", "Kealing", "F", [ev("BIRT", "Birth", "4 Jan 1864", [1864, 1, 4], IND, "Find a Grave index"), ev("DEAT", "Death", "27 Jan 1955", [1955, 1, 27], IND, IDX)], fams=[L])
    person("IKENROBERTE1893", "Robert Edward", "Kennington", "M", [ev("BIRT", "Birth", "24 May 1893", [1893, 5, 24], IND), ev("DEAT", "Death", "4 Aug 1918", [1918, 8, 4], "Ch\u00e9ry-Chartreuve, Aisne, France", "Gold Star Honor Roll (Indiana Historical Commission, 1921): First Lieutenant, 58th Infantry, 4th Division, killed in action. The Veterans Administration index has 8 August")], [L])
    note("IKENROBERTE1893", "Attorney. He studied at Butler College, the University of Michigan and Indianapolis Law School, enlisted on 7 May 1917, went overseas in April 1918 and was a liaison officer of his brigade when he was killed. Robert E. Kennington Post 34 of the American Legion, Indianapolis, is named after him (Gold Star Honor Roll; http://genealogytrails.com/ind/marion/ww1_1914-1918.html).")
    fam(L, "IKENRALPH1861", "IKEALINGEFFIE", ["IKENROBERTE1893"], [ev("MARR", "Marriage", "1892", [1892, 0, 0], None, "Census of 1900: married eight years")])
    P["IKENRALPH1861"]["fams"].append(L)
    note("IKENRALPH1861", "Worked for the Monon railway for 39 years and retired in 1937 (Indianapolis Star, seen in part on Newspapers.com).")
    note("IKENJOHN1829", "Was he Robert's brother? His certificate names his father as John Kennington and his grave record says 'Pilltown'. But Robert's obituaries in 1910 name only two sisters, as far as they can be read, and John was then alive in the same city. He may have been a cousin.")
    P["IKENJANE1843"]["events"][1]["note"] = SEEN + ": Jane McGrath, widow of Dennis; parents John Kennington and Ann Mathews. Buried at Crown Hill"
    note("IKENJANE1843", "Named as Robert's sister, Mrs Dennis McGrath, in his obituary of June 1910.")
    note("IKENCATHERINE1828", "Named as Robert's sister, Mrs Kate Smith, in his obituary of June 1910.")
    LOG.append("Moses Kennington of Shelbyville, Indiana, added as a tentative son of John the blacksmith. Robert of Indianapolis (1832-1910) was a city councilman from 1869 to 1875; his obituary confirms Catherine and Jane as his sisters. His wife and five children are added, with Lieutenant Robert E. Kennington, killed in France in August 1918 (23 Dec 2026).")


def indianapolis_23dec2026(d):
    """More of the Indianapolis family: John senior and his son Ralph, and John and Helena's children (23 Dec 2026, evening). Runs once."""
    P, F = d["people"], d["families"]
    if "IKENJOHN1829" in P: return
    IND = "Indianapolis, Indiana, USA"
    SEEN, IDX, C00 = "Indiana death certificate (Ancestry, image read 23 Dec 2026)", "Indiana death certificates (Ancestry index)", "United States census, 1900 (Ancestry)"
    def ev(t, label, date, sort, place=None, n=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if n: x["note"] = n
        return x
    def b(date, sort, place=IND, n=None): return ev("BIRT", "Birth", date, sort, place, n)
    def dd(date, sort, n=None): return ev("DEAT", "Death", date, sort, IND, n)
    def person(pid, given, surname, sex, events, famc=(), fams=(), aka=()):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": list(famc), "fams": list(fams), "events": events, "media": [], "aka": list(aka), "cites": []}
    J, A, B, C = "FKENJOHN1785", "FKENJOHN1829", "FKENJOHN1893", "FKENJAMESD"
    person("IKENJOHN1829", "John", "Kennington", "M", [b("abt 1829", [1829, 0, 0], "Piltown, Kilkenny, Ireland", "Find a Grave (Crown Hill): 20 May 1829, 'Pilltown, County Cork'. His death certificate has 20 April 1825. The censuses give 1826 to 1832"),
        dd("2 May 1915", [1915, 5, 2], SEEN + ": John Kennington, contractor, widower, aged 90; father John Kennington, born in Ireland; informant his son R. E. Kennington")], [J], [A])
    ch = F[J]["chil"]; ch.insert(ch.index("IKENCATHERINE1828") + 1, "IKENJOHN1829")
    person("IKENELIZAJ", "Eliza J", "", "F", [dd("20 Jan 1900", [1900, 1, 20], IDX + ": Elizabeth Jane Kennington, born about 1840. Probably her")], fams=[A], aka=["Elizabeth Jane Kennington"])
    person("IKENRALPH1861", "Ralph Edward", "Kennington", "M", [b("25 Apr 1861", [1861, 4, 25]), dd("16 Jun 1944", [1944, 6, 16], IDX + ": son of John")], [A])
    F[A] = {"id": A, "husb": "IKENJOHN1829", "wife": "IKENELIZAJ", "chil": ["IKENRALPH1861"], "events": []}
    note("IKENJOHN1829", "Teamster in Indianapolis in 1860 and 1880, later a contractor. In 1880 he was at 288 South Alabama Street with Eliza and their sons Ralph, James, John and Oliver.")
    note("IKENRALPH1861", "Night yardmaster on the railway in 1900. The Indianapolis Fire Department roster has a Ralph E. Kennington, '1890-1926 (see notes)', without the notes; whether he is meant is not known.")
    person("IMCGUIREHELENA", "Helena A", "McGuire", "F", [b("19 Feb 1867", [1867, 2, 19], "Ironton, Ohio, USA", "Find a Grave index"), dd("3 Jul 1945", [1945, 7, 3], IDX)], fams=[B])
    person("IKENCATHERINEE1893", "Catherine E", "Kennington", "F", [b("Jul 1893", [1893, 7, 0], n=C00)], [B])
    person("IKENRALPHE1895", "Ralph Earl", "Kennington", "M", [b("5 Oct 1895", [1895, 10, 5], n="Date on his death certificate; the 1900 census has October 1894"), dd("4 Feb 1938", [1938, 2, 4], SEEN + ": laundry salesman; parents John Kennington and Helena McGuire")], [B])
    person("IKENEFFIE1897", "Effie", "Kennington", "F", [b("22 Jul 1897", [1897, 7, 22]), dd("17 Dec 1917", [1917, 12, 17], IDX)], [B])
    person("IKENROBERTF1899", "Robert Francis", "Kennington", "M", [b("2 May 1899", [1899, 5, 2]), ev("DEAT", "Death", "28 Jun 1921", [1921, 6, 28], "Oaklandon, Marion, Indiana, USA", SEEN + ": student at Butler College; at Sunnyside Sanatorium; parents John Kennington and Anna McGuire")], [B])
    person("IKENMARYALICE1900", "Mary Alice", "Kennington", "F", [b("5 Nov 1900", [1900, 11, 5]), dd("13 Dec 1914", [1914, 12, 13], IDX)], [B])
    person("IKENJOHNJ1903", "John Joseph", "Kennington", "M", [b("19 Jan 1903", [1903, 1, 19]), dd("1 Jul 1903", [1903, 7, 1], IDX)], [B])
    person("IKENJAMESD1904", "James David", "Kennington", "M", [b("14 Feb 1904", [1904, 2, 14]), ev("OCCU", "Occupation", "1931 to 1968", [1931, 5, 11], IND, "Indianapolis Fire Department roster (Genealogy Center, Allen County Public Library): appointed 11 May 1931, retired 16 August 1968"), dd("13 Mar 1971", [1971, 3, 13], SEEN + ": city fireman; parents John Kennington and Helena A. McGuire")], [B], [C])
    person("IKENARTHUR1906", "Arthur Richard", "Kennington", "M", [b("2 Jan 1906", [1906, 1, 2]), dd("13 Aug 1968", [1968, 8, 13], IDX + ": son of John")], [B])
    person("IKENWILLIAMC1924", "William Christian", "Kennington", "M", [b("10 Oct 1924", [1924, 10, 10]), ev("OCCU", "Occupation", "1947 to 1972", [1947, 1, 1], IND, "Indianapolis Fire Department roster: appointed 1 January 1947, retired 20 March 1972"), dd("28 Dec 1992", [1992, 12, 28], IDX + ": son of James David")], [C])
    F[B] = {"id": B, "husb": "IKENSON1868", "wife": "IMCGUIREHELENA", "chil": ["IKENCATHERINEE1893", "IKENRALPHE1895", "IKENEFFIE1897", "IKENROBERTF1899", "IKENMARYALICE1900", "IKENJOHNJ1903", "IKENJAMESD1904", "IKENARTHUR1906"],
            "events": [ev("MARR", "Marriage", "1893", [1893, 0, 0], None, C00 + ": married seven years")]}
    F[C] = {"id": C, "husb": "IKENJAMESD1904", "wife": None, "chil": ["IKENWILLIAMC1924"], "events": []}
    P["IKENSON1868"]["fams"].append(B)
    P["IKENSON1868"]["events"].append(ev("RESI", "Residence", "Jun 1900", [1900, 6, 0], IND, C00 + ": 1504 Deloss Street; blacksmith's helper in a railway works; arrived 1890, naturalised"))
    for k, n in (("IKENSON1868", SEEN + ": machinist, Pennsylvania Railroad shops, widowed; parents Richard Kennington and Elizabeth Gamble; informant Arthur Kennington"), ("IKENROBERT1871", SEEN + ": blacksmith, Big Four railway; parents Richard Kennington and Elizabeth Gamble; informant his wife Mary"), ("IKENSUSAN1880", SEEN + ": Susan Roney, widow; parents Richard Kennington and Elizabeth Gamble")):
        next(e for e in P[k]["events"] if e["type"] == "DEAT")["note"] = n
    LOG.append("The Indianapolis Kenningtons (23 Dec 2026): John senior (d. 1915) added as a son of John the blacksmith, with his son Ralph Edward; Richard and Eliza's son John married Helena McGuire, and eight of their children are added, among them James David, an Indianapolis fireman from 1931 to 1968, and his son William, a fireman from 1947 to 1972.")


def indiana_23dec2026(d):
    """John the blacksmith's children in Indianapolis, Eliza Gamble's later life, and the forge in the Schools' Collection (23 Dec 2026). Runs once."""
    P, F = d["people"], d["families"]
    if "IKENROBERT1832" in P: return
    IND, BG = "Indianapolis, Indiana, USA", "Ballyglassoon, Fiddown, Kilkenny, Ireland"
    CERT = "Indiana death certificate (Ancestry, image read 23 Dec 2026)"
    def ev(t, label, date, sort, place=None, n=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if n: x["note"] = n
        return x
    def person(pid, given, surname, sex, events, famc=(), fams=(), aka=()):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": list(famc), "fams": list(fams), "events": events, "media": [], "aka": list(aka), "cites": []}
    J = "FKENJOHN1785"
    person("IMATHEWSANN", "Ann", "Mathews", "F", [], fams=[J])
    F[J]["wife"] = "IMATHEWSANN"
    F[J]["events"].append(ev("MARR", "Marriage licence", "1812", [1812, 0, 0], None, "Marriage licence bond, diocese of Waterford and Lismore: John Kennington and Ann Mathews"))
    person("IKENCATHERINE1828", "Catherine", "Kennington", "F", [ev("BIRT", "Birth", "25 Aug 1828", [1828, 8, 25], "Ireland", CERT), ev("DEAT", "Death", "7 Dec 1926", [1926, 12, 7], IND, CERT + ": Catherine K. Smyth (Smith), widow of Andrew, aged 98; parents John Kennington and Ann Mathews; informant Ralph Smith")], [J], aka=["Catherine Smyth", "Catherine Smith"])
    person("IKENROBERT1832", "Robert", "Kennington", "M", [ev("BIRT", "Birth", "1 Jan 1832", [1832, 1, 1], "Ireland", CERT), ev("DEAT", "Death", "23 Jun 1910", [1910, 6, 23], IND, CERT + ": widower of Bridget, aged 78; parents John Kennington and Ann Mathews; informant Frank Kennington")], [J])
    person("IKENJANE1843", "Jane", "Kennington", "F", [ev("BIRT", "Birth", "abt 1843", [1843, 0, 0], "Ireland", "Year on her death certificate"), ev("DEAT", "Death", "15 Nov 1914", [1914, 11, 15], IND, CERT + ": Jane McGrath, widow of Dennis; parents John Kennington and Ann Mathews")], [J], aka=["Jane McGrath"])
    F[J]["chil"] = ["IKENCATHERINE1828", "IKENROBERT1832"] + [x for x in F[J]["chil"] if x != "IKENRICHARD1843"] + ["IKENRICHARD1843", "IKENJANE1843"]
    note("I262557289516", "Three of his children died in Indianapolis: Catherine Smyth in 1926, Robert in 1910 and Jane McGrath in 1914. Their certificates name their parents as John Kennington and Ann Mathews. That this is the blacksmith of The Avenue is probable, not proved: Richard's wife and children went to the same city, and no other John Kennington with a wife Ann Mathews is known. Another member's tree (Speakman-Calkins, on Ancestry) lists eleven children: Catherine, John, Ann, Fanny, Henry, Jane, Mary, Moses, Ralph, Richard and Robert. It gives no source for the full list.")
    note("I262557289516", "The Moses on that list may be Moses Kennington, a blacksmith born in Ireland about 1840, at Shelbyville, Indiana, in the censuses of 1870 and 1880. He married Mary Barrett in Marion County (Indianapolis) in 1875, and had sons Richard, Henry and Joseph. A Moses died at Shelbyville on 6 September 1887; the index gives his age as 60. If he was John's son, Moses of The Avenue was not.")
    R, EL = "IKENRICHARD1843", "IGAMBLEELIZA1845"
    P[EL]["events"] = [ev("BIRT", "Birth", "18 Mar 1840", [1840, 3, 18], "Ireland", CERT)] + P[EL]["events"] + [
        ev("RESI", "Residence", "Jun 1900", [1900, 6, 0], IND, "United States census, 1900: Lisa G Kennington, 60, born March 1840 in Ireland, married 33 years, arrived 1899; mother, in the house of Robert Henry Kennington, 1114 Deloss Street"),
        ev("DEAT", "Death", "16 Mar 1922", [1922, 3, 16], IND, CERT + ": Elizabeth Kennington, widow of Richard, aged 81; father Francis Gamble, mother Mary Jane Atchison; informant Robert Kennington")]
    P[EL]["aka"] = ["Elizabeth Gamble", "Elizabeth Kennington"]
    z = P["IKENSON1868"]; z["given"] = "John"; z["aka"] = ["Richard Kennington (civil birth index)"]
    z["events"].append(ev("DEAT", "Death", "25 Dec 1950", [1950, 12, 25], IND, "Indiana death certificates (Ancestry index): John Kennington, born 1 July 1869, son of Richard and Elizabeth"))
    note("IKENSON1868", "The register entry of July 1868 leaves his first name blank, and the index calls him Richard. He was John: John Kennington, born in Ireland in June 1868 by the 1900 census, was in Indianapolis from 1890, and his death entry there names his parents as Richard and Elizabeth. His death entry gives his birth as 1 July 1869.")
    P["IKENROBERT1871"]["given"] = "Robert Henry"
    P["IKENROBERT1871"]["events"] += [ev("RESI", "Residence", "Jun 1900", [1900, 6, 0], IND, "United States census, 1900: arrived 1890; his mother kept house for him"), ev("DEAT", "Death", "18 Apr 1957", [1957, 4, 18], IND, "Indiana death certificates (Ancestry index): Robert Henry Kennington, son of Richard and Elizabeth")]
    P["IKENSUSAN1880"]["events"].append(ev("DEAT", "Death", "6 Oct 1972", [1972, 10, 6], IND, "Indiana death certificates (Ancestry index): Susan Roney, daughter of Richard and Elizabeth"))
    P["IKENSUSAN1880"]["aka"] = ["Susan Roney"]
    note("IKENRALPH1870_BG", "'Rafe Kennington' of The Avenue is the smith in 'The Local Forge', written by Se\u00e1n Mac Fhactna of Tobernabrone school for the Schools' Collection of the late 1930s (vol. 0842, pages 79-80: https://www.duchas.ie/en/cbes/4758487/4747984/4780304). It was the only forge in the district, near a crossroads and a stream, with a slate roof and a door shaped like a horseshoe. His people had been smiths for many years. A 'Smithy' is marked in just such a spot on the War Office map of 1940-42.")
    LOG.append("John the blacksmith's wife is Ann Mathews, and three of their children, Catherine, Robert and Jane, are added from Indianapolis death certificates (23 Dec 2026). Eliza Gamble left Richard for Indianapolis in 1899 and died there on 16 March 1922. Their eldest son, unnamed in the register, was John.")


def feud_23dec2026(d):
    """The fifty years' quarrel, the 1898 separation case, the arms raid of 1920 and the Freshford raid (23 Dec 2026). Runs once."""
    R, M, EL = "IKENRICHARD1843", "I262553184620", "IGAMBLEELIZA1845"
    q = "In April 1900 Richard Kennington sued Moses for 5 pounds at Carrick for knocking down the fence between their holdings. Richard's solicitor said they had been 'quarrelling for the last fifty years'. The judge said he would go and see the place, and adjourned the case; the result has not been found (Munster Express, 21 April 1900, page 1). The paper calls them brothers. They were more likely first cousins: the family chronology makes Richard a son of John the blacksmith and Moses a son of Moses the shoemaker, and John seems to have had another son Moses, who went to Indiana. No record names this Moses's father, so it is not proved."
    note(R, q); note(M, q)
    note(R, "In February 1907 Thomas O'Donnell complained that Richard had abused him, run him into the ditch with his ass and cart and raced him for half a mile on 5 January. Richard called it 'only a friendly dispute' and said they had lived forty years together. He was cautioned (Munster Express, 16 February 1907, page 6).")
    s = "The case of April 1898 went on in May. The magistrates tried to arrange a separation: Eliza asked for ten shillings a week, Richard refused, and it was agreed to auction the property and divide the money. Richard then refused to sell both the forge and his other plot, and the case was adjourned for another month (Munster Express, 28 May 1898, page 1). No later report was found. She swore that she had six children and had been married 31 years, which fits Eliza Gamble and no one else on the tree."
    note(R, s); note(EL, s)
    note(EL, "In August 1888 Eliza Kennington was sent to gaol for seven days after a fight at Ballyglassoon with a neighbouring Daniel family, one of whom got fourteen days and another seven (Munster Express, 1 September 1888, page 8). These Daniels have not been placed on the tree.")
    g = "In 1920, some time before the middle of August, James Leahy and four other men of the 7th Battalion, Kilkenny Brigade, IRA, raided 'the Daniels and Carrs of Blackbog' for arms. The sons were said to have formed an anti-IRA group (Bureau of Military History, witness statement 1335, pages 9-11: https://bmh.militaryarchives.ie/reels/bmh/BMH.WS1335.pdf)."
    note("I262552053402", g + " At the Carrs' they took a shotgun, some cartridges and a revolver. The Carrs lived at Raheenarran, next door.")
    note("IDANIELROBERT1919", g + " At the Daniels' they took two shotguns, two miniature rifles, a revolver and ammunition from a bedroom. The statement does not say which Daniel house it was: Robert's, at Blackbog itself, or one of the two at Raheenarran, where there were sons in their twenties.")
    note("I262552053461", "Jim was in the Ulster Bank's sub-office at Freshford when three men robbed it, probably on Wednesday 23 May 1990. A gun was pointed at him and the customers. He was hit on the back of the neck with it when he said there was no more money, and later kicked. The raiders took 2,000 pounds and got away in a stolen Mazda. The bank porter was outside in Jim's car, and told a raider that he did not have the keys (Kilkenny People, 1 June 1990, page 1).")


def lizzie_birth_21dec2026(d):
    """21 Dec 2026: Lizzie (Eliza) Kennington's civil birth register read: 11 April 1871 at Corlahan. Runs once."""
    P = d["people"]
    z = P.get("I262557103919")
    if not z or any(e.get("date") == "11 Apr 1871" for e in z["events"]):
        return
    z["events"] = [e for e in z["events"] if e["type"] != "BIRT"]
    z["events"].insert(0, {"type": "BIRT", "label": "Birth", "date": "11 Apr 1871", "sort": [1871, 4, 11],
        "place": "Corloughan, Fiddown, Kilkenny, Ireland",
        "note": "Civil birth register (image read 21 Dec 2026), Carrick-on-Suir district, 1871, page 16, entry 81: Eliza, born 11 April 1871 at Corlahan; father Ralph Kennington, Corlahan, farmer; mother Margaret Kennington formerly Lyndon; informant Ellen Lyndon, present at birth, Gurtrush; registered 2 May 1871 (irishgenealogy.ie cibi-10742709)."})
    if "aka" in z and "Eliza Kennington" not in z["aka"]:
        z["aka"].append("Eliza Kennington")
    note("I262557103919", "Birth settled 21 Dec 2026 from the civil register: born 11 April 1871 at Corlahan (Corloughan), daughter of Ralph Kennington, farmer, and Margaret formerly Lyndon. Neither 1880 (an online tree) nor 1874 (her census ages) was right: she gave her age three years low in 1901, 1911 and 1926.")
    note("ILYNDONELLEN", "Alive in April 1871: as Ellen Lyndon of Gurtrush she was present at the birth of her granddaughter Eliza (Lizzie) Kennington at Corlahan on 11 April 1871, and registered it.")
    LOG.append("Lizzie Kennington's birth read from the register (21 Dec 2026): 11 April 1871 at Corlahan, daughter of Ralph Kennington and Margaret Lyndon; informant her grandmother Ellen Lyndon of Gurtrush.")


def registers_dowling_21dec2026(d):
    """21 Dec 2026, third reading session. Four register images read directly: Richard Daniel junior's birth at
    Dowling in 1875, his parents' marriage in 1872, Patrick Daniel's death in 1894, and Michael Daniel of
    Raheenarran's marriage in 1860. Adds a generation to the Dowling Daniels and proves Michael's father.
    Runs once."""
    P, F = d["people"], d["families"]
    if "IDANIELPATRICK_DW" in P or "IDANIELRICHARDSR" not in P:
        return
    DOW = "Dowling, Fiddown, Kilkenny, Ireland"
    RAH = "Raheenarran, Boolyglass, Kilkenny, Ireland"
    FID = "Church of Fiddown, Fiddown, Kilkenny, Ireland"

    def e(t, label, date, sort, place=None, note_=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if note_: x["note"] = note_
        return x

    def person(pid, given, surname, sex, events, aka=None):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": [], "fams": [],
                  "events": events, "media": [], "aka": aka or [], "cites": []}

    def fam(fid, h, w, date, sort, place, note_):
        F[fid] = {"id": fid, "husb": h, "wife": w, "chil": [],
                  "events": [e("MARR", "Marriage", date, sort, place, note_)] if date else []}
        if h: P[h]["fams"].append(fid)
        if w: P[w]["fams"].append(fid)

    def child(fid, pid):
        F[fid]["chil"].append(pid)
        if fid not in P[pid]["famc"]: P[pid]["famc"].append(fid)

    # --- 1. Richard Daniel junior: birth found ---
    rj = P["IDANIELRICHARD1904"]
    rj["events"] = [x for x in rj["events"] if x["type"] != "BIRT"]
    rj["events"].insert(0, e("BIRT", "Birth", "22 Jul 1875", [1875, 7, 22], DOW,
        "Civil birth register (image read 21 Dec 2026), Piltown registrar's district, Carrick-on-Suir union, Co. Kilkenny, "
        "page 587, entry 192: born 22 July 1875 at Dowling; father Richard Daniel of Dowling, farmer; mother Margaret Daniel "
        "formerly Leader; informant Ellen Morchan (reading uncertain), her mark, present at birth, Rogerstown; registered 10 August 1875."))
    note("IDANIELRICHARD1904", "His birth is settled, 21 Dec 2026: 22 July 1875 at Dowling, son of Richard Daniel, farmer, and "
        "Margaret formerly Leader. The censuses had put it anywhere between 1873 and 1878, and he was entered as 38 in 1911 when he "
        "was in fact 35. Two other Richard Daniels registered at Carrick-on-Suir in these years have been read and ruled out: the "
        "1873 entry is the son of Patrick Daniel, a labourer of Graigavine, and the 1878 entry the son of Samuel Daniel, a labourer "
        "of Avenue. Neither is a Church of Ireland farming family at Dowling.")

    # --- 2. The 1872 marriage: Richard Daniel and Margaret Leader ---
    mg = P["IDANIELMARGARET_DW"]
    mg["surname"] = "Leader"
    mg["aka"] = (mg.get("aka") or []) + ["Margaret Daniel"]
    F["FDANIEL_DOWLING"]["events"] = [e("MARR", "Marriage", "8 Jan 1872", [1872, 1, 8], FID,
        "Civil marriage register (image read 21 Dec 2026), Carrick-on-Suir registrar's district, page 649, entry 76: married "
        "8 January 1872 in the Church of Fiddown, parish of Fiddown, Co. Kilkenny, by licence, according to the rites of the Church "
        "of Ireland, by William Gregory, Rector. Richard Daniel, 28, bachelor, farmer, of Dowling, son of Patrick Daniel, farmer; "
        "Margaret Leader, full age, spinster, of Dowling, daughter of John Nicholas Leader, DOCTOR. Witnesses Michael Power and "
        "Charlotte Power.")]
    rs = P["IDANIELRICHARDSR"]
    rs["events"] = [x for x in rs["events"] if x["type"] != "BIRT"]
    rs["events"].insert(0, e("BIRT", "Birth", "abt 1843", [1843, 0, 0], "Co. Kilkenny, Ireland",
        "Aged 28 at his marriage on 8 January 1872, so born about 1843 or 1844"))
    note("IDANIELMARGARET_DW", "Her maiden name is now known, 21 Dec 2026: she was Margaret LEADER, of Dowling, who married Richard "
        "Daniel in the Church of Fiddown on 8 January 1872. Her father was John Nicholas Leader, a DOCTOR -- a notably higher social "
        "footing than the farming families around her, and a distinctive enough name to be worth tracing. She is entered as 'full age' "
        "rather than a number, so the marriage gives no birth year; the 1901 census puts her birth about 1851 in Co. Tipperary.")

    # --- 3. Patrick Daniel of Dowling, proven father of Richard senior ---
    person("IDANIELPATRICK_DW", "Patrick", "Daniel", "M", [
        e("BIRT", "Birth", "abt 1810", [1810, 0, 0], "Co. Kilkenny, Ireland", "Aged 84 at his death in December 1894"),
        e("DEAT", "Death", "19 Dec 1894", [1894, 12, 19], DOW,
          "Civil death register (image read 21 Dec 2026), Piltown registrar's district, Carrick-on-Suir union, page 406, entry 294: "
          "died 19 December 1894 at Dowling, parish of Fiddown, aged 84, a widower, farmer; cause decay and debility, six months, no "
          "medical attendant; informant Margaret Daniel, granddaughter, present at death, Dowling; registered 8 January 1895.")])
    fam("FDANIEL_PATRICK", "IDANIELPATRICK_DW", None, None, None, None, None)
    child("FDANIEL_PATRICK", "IDANIELRICHARDSR")
    note("IDANIELPATRICK_DW", "Added 21 Dec 2026, and the link is PROVEN. The 1872 marriage entry names Richard Daniel of Dowling, "
        "farmer, as the son of Patrick Daniel, farmer; the 1894 death entry has Patrick dying at Dowling aged 84, a widower and farmer, "
        "with his granddaughter Margaret Daniel at his side. Margaret is Richard's youngest daughter, born about 1882, so she was only "
        "twelve when she registered the death -- the point that had made this link look doubtful before the images were read, and which "
        "turns out to be exactly what happened. Patrick was born about 1810 and his wife died before him; she is not yet identified.")
    note("IDANIELRICHARDSR", "PROVEN 21 Dec 2026. The marriage register of 8 January 1872 names his father as Patrick Daniel, farmer, "
        "and gives his own age as 28, putting his birth about 1843. The earlier note's doubt about Patrick can be set aside.")

    # --- 4. Michael Daniel of Raheenarran ---
    person("IDANIELMICHAEL_RAH", "Michael", "Daniel", "M", [
        e("BIRT", "Birth", "abt 1838", [1838, 0, 0], "Co. Kilkenny, Ireland",
          "Aged 63 in the 1901 census; 'full age' at his marriage in 1860. Born before civil registration began in 1864"),
        e("MARR", "Marriage", "17 Nov 1860", [1860, 11, 17], FID, None),
        e("RESI", "Residence", "31 Mar 1901", [1901, 3, 31], RAH,
          "Census 1901: Michael Daniel, 63, retired farmer, entered as BROTHER of the head William Prior Daniel")])
    person("IRICHARDSONSARAH", "Sarah", "Richardson", "F", [
        e("BIRT", "Birth", "abt 1835", [1835, 0, 0], None, "'Full age' at her marriage in 1860"),
        e("MARR", "Marriage", "17 Nov 1860", [1860, 11, 17], FID, None)], aka=["Sarah Clayton"])
    person("ICLAYTONJAMES", "James", "Clayton", "M", [
        e("OCCU", "Occupation", None, [1860, 0, 0], None, "Farmer, named in his daughter's 1860 marriage entry")])
    fam("FDANIELMICHAEL1860", "IDANIELMICHAEL_RAH", "IRICHARDSONSARAH", "17 Nov 1860", [1860, 11, 17], FID,
        "Civil marriage register (image read 21 Dec 2026), Carrick-on-Suir registrar's district, page 289, entry 50: married "
        "17 November 1860 in the Church of Fiddown, parish of Fiddown, Co. Kilkenny, by licence, by William Gregory, Rector. "
        "Michael Daniel, full age, bachelor, farmer, of RAHEENARRAN, parish of Kilmoganny, son of HENRY DANIEL, farmer; "
        "Sarah Richardson, full age, WIDOW, of Piltown, daughter of James Clayton, farmer. Witnesses Ralph DEACON and William Clayton.")
    fam("FCLAYTON", "ICLAYTONJAMES", None, None, None, None, None)
    child("FCLAYTON", "IRICHARDSONSARAH")
    child("FDANHENJR", "IDANIELMICHAEL_RAH")
    note("IDANIELMICHAEL_RAH", "Added 21 Dec 2026. The third Raheenarran brother, and the one who closes the argument about whose sons "
        "they were. His marriage entry of 17 November 1860 names his father as HENRY DANIEL, farmer, exactly as the 1891 and 1897/1908 "
        "entries do for George and William Prior, and the 1901 census enters him in William Prior's house as the head's brother. The "
        "old idea that the Raheenarran Daniels were sons of James Daniel (1824-1893) can now be dropped altogether. He married Sarah "
        "Richardson, a widow, daughter of James Clayton, farmer, and by 1901 he was a retired farmer of 63 living with his brother. "
        "One of the witnesses was Ralph DEACON, which is the surname of Henry junior's wife Eliza, so the Deacon connection was already "
        "in place by 1860.")
    note("IRICHARDSONSARAH", "Added 21 Dec 2026 from her marriage entry. Richardson was her married name: she was already a widow in "
        "November 1860, and her father was James Clayton, a farmer. Her first husband has not been identified, and no children of either "
        "marriage are known. A William Clayton, probably her brother, witnessed the wedding.")
    person("ILEADERJOHNNICHOLAS", "John Nicholas", "Leader", "M", [
        e("OCCU", "Occupation", None, [1872, 0, 0], None, "Doctor, named in his daughter's 1872 marriage entry")])
    fam("FLEADER", "ILEADERJOHNNICHOLAS", None, None, None, None, None)
    child("FLEADER", "IDANIELMARGARET_DW")
    note("ILEADERJOHNNICHOLAS", "Added 21 Dec 2026, PROVEN from his daughter's marriage entry of 8 January 1872, which names him as "
        "John Nicholas Leader, DOCTOR. A doctor's daughter marrying a Dowling farmer is a step across the social grain of this part of "
        "the tree, and the name is distinctive enough to be traceable: Leader is a well-recorded Co. Cork and Co. Limerick family, and "
        "medical registers, Griffith's Valuation and the Fiddown vestry books are the obvious places to look for him next.")
    LOG.append("Four more register images read (21 Dec 2026): Richard Daniel junior born 22 July 1875 at Dowling; his parents Richard Daniel and Margaret LEADER married 8 January 1872 at Fiddown; Richard senior proven a son of PATRICK Daniel of Dowling (d. 19 Dec 1894, aged 84), who is added; and Michael Daniel of Raheenarran proven a son of HENRY Daniel from his 1860 marriage to Sarah Richardson.")


def rice_westcourt_2jan2027(d):
    """The Westcourt Rices, 2 Jan 2027: Richard of Tullamaine joined back to Blessed Edmund Rice's
    family through an unnamed son of Edmond Rice of Westcourt. Everything above Richard is tentative.
    Runs once."""
    P, F = d["people"], d["families"]
    if "IRICEEDMOND_WX" in P: return
    WX = "Westcourt, Callan, Kilkenny, Ireland"
    MX = "Maxtown, Callan, Kilkenny, Ireland"
    CA = "Callan, Kilkenny, Ireland"
    WA = "Waterford City, Waterford, Ireland"

    def ev(t, label, date, sort, place=None, n=None):
        x = {"type": t, "label": label, "date": date, "sort": sort}
        if place: x["place"] = place
        if n: x["note"] = n
        return x

    def person(pid, given, surname, sex, events, famc=(), fams=(), aka=(), ph=False):
        P[pid] = {"id": pid, "given": given, "surname": surname, "sex": sex, "famc": list(famc),
                  "fams": list(fams), "events": events, "media": [], "aka": list(aka), "cites": []}
        if ph: P[pid]["placeholder"] = True

    person("IRICEEDMOND_WX", "Edmond", "Rice", "M", [
        ev("RESI", "Residence", "1754", [1754, 0, 0], WX, "Keogh (2007): an applotter for Callan parish in 1754"),
        ev("EVEN", "Gave the farm to his son", "1757", [1757, 0, 0], WX, "Walsh (1966): 'In 1757 it was assigned to Robert Rice by his father Edmond Rice, the grandfather of Edmond Ignatius Rice.' About 150 acres held of Lord Desart"),
        ev("EVEN", "Living", "1771", [1771, 0, 0], CA, "Named as a living brother in the will of Patrick Rice of Attateenoe, proved 21 February 1771"),
    ], [], ["FRICEWESTCOURT"], ["Edmund Rice"])

    person("IUNK_RICE_WX", "Unknown", "(Rice)", "F", [], [], ["FRICEWESTCOURT"], ph=True)

    person("IRICEUNK_TM", "Unknown", "(Rice)", "M", [], ["FRICEWESTCOURT"], ["FRICEUNKTM"], ph=True)

    person("IRICEROBERT_WX", "Robert", "Rice", "M", [
        ev("RESI", "Residence", "1757", [1757, 0, 0], WX, "Walsh (1966): his father assigned him the Westcourt farm, about 150 acres at two sovereigns an acre, £300 a year to Lord Desart"),
        ev("OCCU", "Farmer", "1762", [1762, 0, 0], CA, "Keogh (2007): market juror for the town in 1762"),
        ev("EVEN", "Took the oath of allegiance", "1779", [1779, 0, 0], CA, "Keogh (2007), from the Catholic qualification rolls"),
        ev("PROB", "Will", "21 Sep 1787", [1787, 9, 21], WX, "Made 21 September 1787, proved 11 December 1787. It names his wife Margaret, his seven sons, his stepdaughters Jane and Joan Murphy, his brother Michael of Waterford, his uncle Patrick and his cousin Maurice"),
        ev("DEAT", "Death", "1787", [1787, 0, 0], WX, "Between making his will on 21 September 1787 and its proving on 11 December"),
    ], ["FRICEWESTCOURT"], ["FRICEROBERT_WX"])

    person("ITIERNEYMARGARET_WX", "Margaret", "Tierney", "F", [
        ev("MARR", "First marriage", "", None, CA, "Walsh (1966): her first husband was named Murphy, and they lived at Minauns. Their daughters were Joan and Jane"),
        ev("EVEN", "Living", "21 Sep 1787", [1787, 9, 21], WX, "Named as his wife in Robert Rice's will"),
    ], ["FTEARNEYMAXTOWN"], ["FRICEROBERT_WX"], ["Margaret Tearney", "Margaret Rice"])

    person("IRICEEDMUND1762", "Edmund", "Rice", "M", [
        ev("BIRT", "Birth", "1762", [1762, 0, 0], WX, "The fourth of Robert and Margaret's seven sons"),
        ev("OCCU", "Merchant", "1779 to 1802", [1779, 0, 0], WA, "Apprenticed to his uncle Michael Rice, a Waterford victualler, and later ran the business himself"),
        ev("EVEN", "Founded the Christian Brothers", "1802", [1802, 0, 0], WA, "Opened his first school at New Street, Waterford, and went on to found the Congregation of Christian Brothers and the Presentation Brothers"),
        ev("DEAT", "Death", "29 Aug 1844", [1844, 8, 29], WA, "Died at Mount Sion, Waterford; beatified in 1996"),
    ], ["FRICEROBERT_WX"], [], ["Edmund Ignatius Rice", "Blessed Edmund Rice"])

    person("ITEARNEYJOHN_MX", "John", "Tearney", "M", [
        ev("RESI", "Residence", "1742", [1742, 0, 0], MX, "Took a lease of part of Maxtown from Brien O'Brien, at £41 a year (memorial 98386)"),
        ev("OCCU", "Farmer", "1758", [1758, 0, 0], MX, "Described as a farmer of Maxtown in the lease of 1758 (memorial 143420)"),
        ev("DEAT", "Death", "14 Mar", None, WX, "'John Tearney of Westcourt, who parted this life, 14th March, aged 60 years', on the stone his widow and son put up in 1777. The year of death is not given"),
        ev("BURI", "Burial", "", None, "Callan, Kilkenny, Ireland", "St Mary's churchyard, Callan, tomb 67. Thomas Shelly calls it the monument of Edmund Rice's grandparents"),
    ], [], ["FTEARNEYMAXTOWN"], ["John Tierney", "John Tearny"])

    person("ITEARNEYMARGARET_MX", "Margaret", "Tearney", "F", [
        ev("EVEN", "Put up her husband's monument", "1777", [1777, 0, 0], "Callan, Kilkenny, Ireland", "'Erected by his wife, Margaret Tearney, and William Tearney, his son, A.D. 1777'"),
    ], [], ["FTEARNEYMAXTOWN"], ["Margaret Tierney"])

    F["FRICEWESTCOURT"] = {"id": "FRICEWESTCOURT", "husb": "IRICEEDMOND_WX", "wife": "IUNK_RICE_WX",
                           "chil": ["IRICEROBERT_WX", "IRICEUNK_TM"], "events": []}
    F["FRICEUNKTM"] = {"id": "FRICEUNKTM", "husb": "IRICEUNK_TM", "wife": None, "chil": ["IRICERICHARD1770"], "events": []}
    F["FRICEROBERT_WX"] = {"id": "FRICEROBERT_WX", "husb": "IRICEROBERT_WX", "wife": "ITIERNEYMARGARET_WX",
                           "chil": ["IRICEEDMUND1762"], "events": [
                               {"type": "MARR", "label": "Marriage", "date": "1757", "sort": [1757, 0, 0], "place": CA,
                                "note": "Walsh (1966): she was a widow, Mrs Murphy, when she married him in 1757"}]}
    F["FTEARNEYMAXTOWN"] = {"id": "FTEARNEYMAXTOWN", "husb": "ITEARNEYJOHN_MX", "wife": "ITEARNEYMARGARET_MX",
                            "chil": ["ITIERNEYMARGARET_WX"], "events": []}
    P["IRICERICHARD1770"]["famc"] = ["FRICEUNKTM"]

    note("IRICEUNK_TM", "Placeholder for an unknown ancestor: the father of Richard Rice of Tullamaine, and a son of Edmond Rice of Westcourt. His name is not yet known. The family tradition that Richard was a first cousin of Blessed Edmund Rice puts him here. The two best candidates are Richard and Laughlin Rice, named as nephews in the 1771 will of Patrick Rice of Attateenoe beside Robert of Westcourt and his brother Michael. No record names Richard of Tullamaine's father, so this link is marked as needing verification.")
    note("IUNK_RICE_WX", "Placeholder for an unknown ancestor: the wife of Edmond Rice of Westcourt and grandmother of Blessed Edmund Rice. Her name has not been found. She is named in no published account of the family.")
    note("IRICEEDMOND_WX", "Shown here as Richard of Tullamaine's grandfather because of the family tradition that Richard was Edmund Rice's first cousin. No record yet joins the two branches, so the two links below him are marked as needing verification.")
    note("ITIERNEYMARGARET_WX", "Her own mother is uncertain. The Callan stone of 1777 names a daughter Margaret among John Tearney's children buried there, yet Robert Rice's will of September 1787 names his wife Margaret as living. Either John had two daughters of the name, the names were cut at different times, or Shelly's link between the stone and Edmund's family is wrong.")
    LOG.append("The Westcourt Rices (2 Jan 2027): Richard Rice of Tullamaine joined back to Blessed Edmund Rice's family through an unnamed son of Edmond Rice of Westcourt, on the family tradition that Richard was Edmund's first cousin. Edmond of Westcourt and his wife, Robert Rice and Margaret Tierney, Edmund himself, and Margaret's parents John and Margaret Tearney of Maxtown are added. Every link above Richard is marked as needing verification.")
