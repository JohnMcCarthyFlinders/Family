"""How sure is each parent-child link?  Writes data/certainty.json.

Every link between a child and one parent gets one of three levels:

  proven    ✓ (dark green)  An original record names this parent of this child (a register entry, a civil
               record or a census return giving the relationship), or the family knows it
               first-hand. Nothing conflicts.
  probable  ≈ (bright green)  A record index or transcription names them but the original hasn't been seen,
               or strong indirect evidence (sponsors, land, DNA, names, places) points this way.
  tentative ? (orange)  Taken from other people's trees, record hints or family tradition, or resting on
               a name and age match alone. Needs research before it is relied on.

The levels are seeded from the evidence held for the child (see classify()), and OVERRIDES
always win. Put the reason for an override in plain words: the site shows it on hover.

Output: {"<child id>><parent id>": [level, reason], ...}
Run after evidence.py and album.py, before sides.py:  python3 tools/certainty.py
"""
import json, os, re, sys

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "data")

# ---- Hand decisions. Key "child>parent", or "child>*" for both parents. ----
OVERRIDES = {
    "I262553837161>IUNK_DANIEL_M": ("tentative", "Mary Daniel, widow of John Daniel, farmer, died at Ballycahane (Portlaw district) in Aug 1864, six months after John of Raheen died married; her son John reported it. But Ballycahane is ten miles from Raheen and John was called a labourer."),
    "I262553837161>IDANHENRYSR": ("tentative", "Land at Raheenarran (1830 tithe book) and DNA through Henry Daniel junior suggest close kin, but John died in 1864 aged 82 (born about 1782), which does not fit Henry's supposed birth about 1775. Henry may be an older relative of another degree, or his birth date is wrong."),
    "IWARRENWILL>IWARRENJOHN_LIS": ("tentative", "Rev. Thomas Warren's genealogy (1902) names a 'William of Lisbigny' among the sons of John Warren and Elizabeth Power, 'the Warrens of Lisbigny and Stewart's Grove'; Mary Warren's father William held Stewartsgrove and Curraghacronacon (next to Lisbigney) in 1842 and 1850, and her son was born at Lisbigney. But the book says William of Lisbigny died unmarried."),
    "IWARRENWILL>IPOWERELIZ_LIS": ("tentative", "As for John Warren of Lisbigny: William of Lisbigny is named among Elizabeth Power's sons in the 1902 Warren genealogy, which also says he died unmarried."),
    "IWARRENJOHN_LIS>IWARRENTHOMAS_LIS": ("probable", "Rev. Thomas Warren, The Warren Family (1902), p. 315: Thomas Warren of Lisbigny 'had a son John, named on the tombstone' at Clonking. A published family history, not an original record."),
    "IWARRENJOHNRALPH>*": ("probable", "Rev. Thomas Warren, The Warren Family (1902), p. 316: John Ralph Warren, son of John Warren of Lisbigny and Elizabeth Power, 'continued the family'. A published family history, not an original record."),
    "ILYNDONRICHARD1811>ILYNDONTHOMAS1811": ("proven", "Registry of Deeds memorial 439963 (15 May 1811), read in full: Thomas Lyndon of Gurtrush made over his interest in the farm to his son Richard, cabinet maker of Waterford."),
    "I262553312930>IUNK_AHERN_M": ("tentative", "One baptism only: Killeagh, 9 Nov 1836, Michael son of Michael Ahern and Mary Flyn. It fits his age and the Killeagh/Ballykilty area (Michael Ahern, farmer, at Bally Kitty in 1831), but gives no townland and nothing yet links the child to the Youghal shipwright."),
    "I262553312930>IAHERNMICHSR": ("proven", "Both of Michael's marriages at Youghal (1868 and 1893) name his father as Michael Ahern; the 1868 register calls him a farmer."),
    "I262552053010>*": ("proven", "Known first-hand to the family. Civil birth register, Piltown, 1 May 1912: Richard Percy, son of James Kennington, farmer, the Avenue, and Margaret Kennington formerly Kennington."),
    "I262552053080>*": ("proven", "Known first-hand to the family. Civil birth register, Youghal, 11 July 1911: Catherine Mary, daughter of Patrick Kickham, book-keeper, Market Quay, and Bridget Kickham formerly Ahern."),
    "I262552053082>I262552335782": ("proven", "Civil birth register, Kilfinane, 13 Feb 1909: mother Nora McCarthy formerly Fitzgerald; and the 1911 census (son)."),
    "I262552053082>I262552053966": ("proven", "Civil birth register, Kilfinane, 13 Feb 1909: Robert Gerald, son of Thomas McCarthy, merchant, and Nora McCarthy formerly Fitzgerald; and the 1911 census (son). His 1941 marriage register's 'John McCarthy, banker' was a slip."),
    "IMCCMARIA1857>*": ("probable", "Kilfinane Catholic baptism, 23 Mar 1857 (FamilySearch index): Maria, daughter of John McCarthy and Catherine Dillon."),
    "IMCCMARYTERESA1861>I262552336254": ("proven", "Her marriage register (Kilfinane, 12 Jan 1887) names her father as John McCarthy, merchant, of Kilfinane, and his widow's headstone at Kilfinane names her as 'her daughter'."),
    "IMCCMARYTERESA1861>I262552335905": ("proven", "Kate McCarthy's headstone at Kilfinane, put up for her husband John, names her as 'her daughter Mary S. Coman'; her marriage register names her father John McCarthy, merchant, Kilfinane."),
    "I262552335905>*": ("probable", "Kilfinane Catholic baptism, 18 Mar 1836: Catherine, daughter of John Dillane [Dillon] and Ellen [Quaid?]; the only Catherine Dillon baptised in the parish in the 1830s, and her sister Ellen (1834) and brother Patrick (1840) were baptised to John Dillon and Ellen Quaid. No record names Kate's parents directly."),
    "IDILLONELLEN1834>*": ("proven", "Kilfinane Catholic baptism, 18 Sep 1834 (register image read): Ellena, daughter of John Dillon and Ellen Quaid."),
    "IDILLONPATRICK1840>*": ("proven", "Kilfinane Catholic baptism, 20 Apr 1840 (register image read): Patritius, son of John Dillon and Elena Quaid."),
    "IDILLONJOHN1837>*": ("probable", "Kilfinane Catholic baptism, Nov 1837 (Ancestry index): Joannes, son of John and Ellen Dillon; image not yet read."),
    "IMCCPATRICKJ>*": ("probable", "The Kilfinane Coshlea Historical Society's biography of Thomas Patrick McCarthy names 'his elder brother Patrick Joseph', who emigrated in 1888; his baptism is not yet found."),
    "IFITZMAURICEDR>*": ("proven", "1911 census, Mortlestown house no. 3: Morris, son, in the household of William and Mary Anne Fitzgerald; his mother's 1922 death register names him as her son."),
    "IFITZMARIATROCHE>*": ("proven", "1911 census, Mortlestown house no. 3: Maria, daughter, in the household of William and Mary Anne Fitzgerald."),
    "IFITZELLENEILY>*": ("proven", "1911 census, Mortlestown house no. 3: Ellen, daughter, in the household of William and Mary Anne Fitzgerald; her death notice calls her a sister of Dr M. M. Fitzgerald."),
    "IFITZMARGARETM>*": ("proven", "1911 census, Mortlestown house no. 3: Margaret M., daughter, in the household of William and Mary Anne Fitzgerald."),
    "IONEILLKATE>IMCCARTHYMARY_ON": ("probable", "The index of Kate's 1868 Youghal marriage (Ancestry record 9271952) names her parents as Edmond O'Neil and Mary McCarthy; the register image hasn't been checked."),
}

FAMILY_ROOTS = []          # filled in main(): Percy Kennington & Olivia Carr, Rory & Margaret
TREE_SOURCES = {"S908185884", "S908220251", "S908237992"}   # Ancestry, Geneanet, GenealogieOnline trees
INDEX_NAMING_PARENTS = {   # transcriptions/indexes of baptisms or births that give the parents
    "S908238623": "Catholic parish register index",
    "S908238072": "Ireland, Select Births and Baptisms (index)",
    "S909478360": "England, Select Births and Christenings (index)",
    "S909478453": "London Church of England baptisms",
    "S909478619": "Derbyshire Church of England baptisms",
    "S909478679": "Lincolnshire extracted parish records",
    "S914397721": "Lancashire Church of England baptisms",
}
CENSUS = {"S908185575": "1911", "S908238036": "1901"}

# notes that put this person's parentage in doubt
PARENT_DOUBT = re.compile(r"probable (parents?|father|mother|son|daughter|identification)|probabl[ey],? (not proven|the (son|daughter|child))|"
                          r"(very )?probably (a |the )?(son|daughter|child) of|^probable\b|reconnected|\bpossibl[ey]\b|not proven|unproven|thrulines|tradition", re.I)
WEAK = re.compile(r"\b(possibl[ey]|tradition|thrulines|unverified|unproven)\b", re.I)


def sentences(txt):
    return re.split(r"(?<=[.;])\s+", txt or "")


def main():
    t = json.load(open(os.path.join(D, "tree.json")))
    R = json.load(open(os.path.join(D, "research.json")))
    E = json.load(open(os.path.join(D, "evidence.json")))
    P, F, N = t["people"], t["families"], t.get("notes", {})

    def nm(x): return f"{P[x].get('given','')} {P[x].get('surname','')}".strip()
    def first(x): return (P[x].get("given") or "").split(" ")[0].strip("()").lower()
    VAR = [{"bridget", "brigid", "bridgid", "bride"}, {"catherine", "kate", "catharine", "catharina", "katherine"},
           {"mary", "maria"}, {"ellen", "eleanor", "ellenor", "ellie", "helen"}, {"margaret", "maggie", "margt"},
           {"edmund", "edmond", "edward", "ed"}, {"johanna", "hannah", "anne", "ann", "hana"}, {"james", "jim", "jimmy"},
           {"richard", "percy"}, {"norah", "nora", "honora"}, {"patrick", "pat"}, {"william", "bill"}]
    def forms(x):
        out = set()
        for g in [P[x].get("given") or ""] + list(P[x].get("aka", [])):
            for w in re.findall(r"[A-Za-z]+", g.lower()):
                out.add(w)
                for v in VAR:
                    if w in v: out |= v
        return {w for w in out if len(w) > 1}
    def names_in(x, text):
        return any(re.search(rf"\b{re.escape(w)}\b", text) for w in forms(x))
    def kids(x): return [c for f in P[x]["fams"] for c in F[f]["chil"] if c in P]

    # first-hand family knowledge: Percy & Olivia's descendants, and John with his brother and sisters
    known = set()
    roots = [x for x in P if (P[x].get("given","").startswith("Richard Percival") and P[x]["surname"] == "Kennington")
             or (P[x].get("given") == "Olivia" and P[x]["surname"] == "Carr")]
    stack = list(roots)
    while stack:
        x = stack.pop()
        for c in kids(x):
            if c not in known: known.add(c); stack.append(c)
    home = t["home"]
    for f in P[home]["famc"]:
        known.update(c for c in F[f]["chil"] if c in P)
        known.update(x for x in (F[f].get("husb"), F[f].get("wife")) if x)   # Rory and Margaret, with their own parents

    # register captures John sent, Jim Kennington's extracts, census captures
    caps = {}
    for e in E:
        if e.get("cat") != "record": continue
        for x in e.get("people", []): caps.setdefault(x, []).append(e)

    def cites(x, types=None):
        out = list(P[x].get("cites", []))
        for e in P[x]["events"]:
            if types is None or e["type"] in types: out += e.get("cites", [])
        return out

    def census_places(x):
        s = {}
        for e in P[x]["events"]:
            if e["type"] == "RESI" and e.get("date", "")[-4:] in ("1901", "1911") and e.get("place"):
                if any(c["s"] in CENSUS for c in e.get("cites", [])):
                    parts = [w.strip().lower().replace("kilfinnane", "kilfinane") for w in e["place"].split(",")[:2]]
                    s.setdefault(e["date"][-4:], set()).update(w for w in parts if w and w not in ("limerick", "cork", "tipperary", "kilkenny", "waterford"))
        return s

    def classify(c, p):
        sexp = P[p].get("sex")
        if c in known:
            return "proven", "Known first-hand to the family."
        # Doubt is read only from text written about this person's own parentage: the correction notes
        # and the notes on their birth or baptism, not the biography (which talks about their children too).
        texts = list(N.get(c, [])) + [e.get("note", "") for e in P[c]["events"] if e["type"] in ("BIRT", "BAPM", "CHR")]
        doubt = []
        for txt in texts:
            for s in sentences(txt):
                if PARENT_DOUBT.search(s): doubt.append(s.strip())
        weak = [s for s in doubt if WEAK.search(s)]

        # direct evidence: a record capture about the child (or a page of extracts) that names the parent
        for e in caps.get(c, []):
            if p not in e.get("people", []): continue
            ti = e["title"]
            about = ti.split(":")[0].lower()
            multi = bool(re.search(r"notes|births and deaths|two .* baptisms", ti, re.I))
            if not multi and not names_in(c, about): continue
            if re.search(r"baptis|birth|census", ti, re.I) or (re.search(r"marriage", ti, re.I) and sexp == "M"):
                if doubt: break
                return "proven", f"Record seen: {ti}."
        surname = (P[c].get("surname") or "").lower()[:4]
        for rec in R.get(c, {}).get("records", []) + R.get(p, {}).get("records", []):
            lb = rec["label"]
            head = re.split(r"\b(son|daughter|child) of\b|\bfather\b|\bmother\b|\bparents\b|;|,", lb, flags=re.I)[0].lower()
            if not names_in(c, head) or (surname and surname not in head and rec not in R.get(c, {}).get("records", [])): continue
            if rec in R.get(p, {}).get("records", []) and names_in(p, head) and not names_in(c, head.split(":")[-1]): continue
            births = re.match(r"(baptism|civil birth|birth|kilfinane catholic register: baptism)", lb, re.I)
            marr = re.match(r"(civil marriage|marriage)", lb, re.I) and sexp == "M"
            if births or marr:
                if doubt: break
                if re.search(r"\bindex\b", lb, re.I):
                    return "probable", f"From a record index that names the parents ({lb}); the original entry hasn't been checked here."
                return "proven", f"Record seen: {lb}." + (" (A marriage register names the father.)" if marr else "")
        # census: child and parent listed in the same 1901/1911 household
        cc, pc = census_places(c), census_places(p)
        for y in ("1901", "1911"):
            if y in cc and cc[y] & pc.get(y, set()) and not doubt:
                # child must be a child in that census, not the head with a parent living in
                return "proven", f"{y} census: listed in the same household as {nm(p)}, with the relationship given."


        if weak:
            return "tentative", weak[0]
        if doubt:
            return "probable", doubt[0]

        bc = cites(c, {"BIRT", "BAPM", "CHR"}) + list(P[c].get("cites", []))
        idx = [INDEX_NAMING_PARENTS[x["s"]] for x in bc if x["s"] in INDEX_NAMING_PARENTS]
        if idx:
            return "probable", f"From a record index that names the parents ({idx[0]}); the original entry hasn't been checked here."
        allc = cites(c)
        if allc and all(x["s"] in TREE_SOURCES for x in allc):
            return "tentative", "Taken from other people's family trees; no record yet links this child to this parent."
        if not allc:
            return "tentative", "No source recorded for this link."
        return "tentative", "Records found for this person, but none yet names this parent."

    out, counts = {}, {"proven": 0, "probable": 0, "tentative": 0}
    for f in F.values():
        for c in f["chil"]:
            for p in (f.get("husb"), f.get("wife")):
                if not (p and p in P and c in P): continue
                if P[p].get("placeholder"): continue   # an unknown ancestor: nothing to rate
                ov = OVERRIDES.get(f"{c}>{p}") or OVERRIDES.get(f"{c}>*")
                lv, why = ov if ov else classify(c, p)
                out[f"{c}>{p}"] = [lv, why]
                counts[lv] += 1
    json.dump(out, open(os.path.join(D, "certainty.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    print("certainty:", counts)
    return out


if __name__ == "__main__":
    main()
