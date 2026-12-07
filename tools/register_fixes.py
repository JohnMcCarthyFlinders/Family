"""Fixes taken from family-held records (applied by corrections.apply).

REG = Fiddown, Piltown and Clonmore parish register extracts (Kennington entries),
      transcribed by a family historian; dates in burial lists are burial dates.
VD  = Valerie Daniels, 'Descendants of James Daniel' (Piltown, December 2023).
"""
MON = {m: i for i, m in enumerate("Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split(), 1)}
KEEP = object()


def _sort(date):
    if not date:
        return [0, 0, 0]
    t = date.replace("abt ", "").split()
    if len(t) == 3:
        return [int(t[2]), MON[t[1][:3]], int(t[0])]
    if len(t) == 2:
        return [int(t[1]), MON[t[0][:3]], 0]
    return [int(t[0]), 0, 0]


LABEL = {"BIRT": "Birth", "BAPM": "Baptism", "DEAT": "Death", "BURI": "Burial", "MARR": "Marriage"}


def run(d, note, LOG):
    P, F = d["people"], d["families"]

    def setev(pid, etype, date, place=KEEP, why=None, replace=True):
        if pid not in P:
            return
        evs = P[pid]["events"]
        old = [e for e in evs if e["type"] == etype]
        if not replace and old:
            return
        cites = [c for e in old for c in e.get("cites", [])]
        oldplace = next((e.get("place") for e in old if e.get("place")), None)
        P[pid]["events"] = [e for e in evs if e["type"] != etype]
        ev = {"type": etype, "label": LABEL[etype], "date": date, "sort": _sort(date)}
        pl = oldplace if place is KEEP else place
        if pl:
            ev["place"] = pl
        if cites:
            ev["cites"] = cites
        P[pid]["events"].append(ev)
        if why:
            note(pid, why)
            LOG.append(f"{P[pid]['given']} {P[pid]['surname']}: {why}")

    def famev(h, w, date, place, why):
        for f in F.values():
            if f["husb"] == h and f["wife"] == w:
                f["events"] = [e for e in f["events"] if e["type"] != "MARR"]
                f["events"].append({"type": "MARR", "label": "Marriage", "date": date, "sort": _sort(date), "place": place})
                note(h, why)
                note(w, why)
                LOG.append(why)

    def rename(pid, given, why):
        if pid in P and P[pid]["given"] != given:
            P[pid].setdefault("aka", []).append(P[pid]["given"] + " " + P[pid]["surname"])
            P[pid]["given"] = given
            note(pid, why)

    G = "Graigavine, Clonmore, Kilkenny, Ireland"
    AV = "The Avenue, Piltown, Kilkenny, Ireland"
    PC = "Piltown Church, Piltown, Kilkenny, Ireland"
    COR = "Corloughan, Kilkenny, Ireland"
    R = "the parish register extracts made by a family historian"

    # ---- Moses Kennington the shoemaker (father of Moses and Ralph) ----
    m = "I262553185312"
    if m in P:
        before = len(P[m]["events"])
        P[m]["events"] = [e for e in P[m]["events"] if not (e["type"] == "DEAT" and e.get("date") == "6 Oct 1895")]
        if len(P[m]["events"]) < before:
            why = ("Removed a death date of 6 Oct 1895. It comes from a 1909 will-calendar entry for a different Moses Kennington, "
                   "a farmer of Ballyglassoon who died on 6 Oct 1894 aged 82 and whose estate was administered by Ralph Kennington, probably his son, a bachelor farmer (about 1839-1917). "
                   "This Moses is the shoemaker whose son Ralph married at Fiddown in 1860; his own death date is not yet known.")
            note(m, why)
            LOG.append("Moses Kennington (shoemaker): " + why)
    # ---- Moses of Ballyglassoon ----
    setev("I262553184620", "DEAT", "Mar 1906", None,
          "Death corrected from 12 Sep 1906 to March 1906: he was buried on 12 Mar 1906, aged 79, and his son James's marriage in July 1906 calls him deceased.")
    setev("I262553184620", "BURI", "12 Mar 1906", None)
    # ---- Children of Ralph Kennington and Margaret Lyndon ----
    setev("I262557103929", "BIRT", "abt 1865", None,
          "Removed 'Kenmare' as her birthplace (a mix-up with the Kerry Kenningtons); she was of Corloughan.")
    setev("I262557103929", "BURI", "30 Jul 1878", G)
    setev("I262557480364", "DEAT", "May 1879", COR,
          "Death corrected from 22 May 1889 (her brother Richard's date) to May 1879: Sarah Kennington of Corloughan, aged 10, was buried at Graigavine on 6 May 1879.")
    setev("I262557480364", "BURI", "6 May 1879", G)
    setev("I262557480364", "BIRT", "abt 1869", None)
    setev("I262557103932", "BURI", "22 May 1889", G)
    setev("I262557103925", "BURI", "13 Aug 1886", G)
    setev("I262557103918", "DEAT", "6 Nov 1916", COR, "Death place changed from the cemetery (Graigavine) to his home, Corloughan; the cemetery is now his burial place.")
    setev("I262557103918", "BURI", "6 Nov 1916", G)
    for pid in ("I262552727468", "I262557103920"):
        setev(pid, "BAPM", "3 Mar 1877", None, "Twins Ellen and Margaret were born and baptised on the same day, 3 Mar 1877 (Piltown register).")
    setev("I262557103922", "BAPM", "2 Jan 1879", None)
    setev("I262557103933", "BURI", "16 Feb 1959", "Piltown, Kilkenny, Ireland")
    famev("I262557103918", "I262567801132", "27 Oct 1904", PC, "Marriage of James Kennington and Hannah Power: 27 Oct 1904, Piltown Church.")
    famev("I262552727415", "I262552727468", "11 Jul 1906", PC, "Marriage of James and Maggie Kennington: 11 Jul 1906, Piltown.")
    famev("I262557103923", "I262557480568", "12 Apr 1888", PC, "Marriage of Rosanna Kennington and Henry Taylor: 12 Apr 1888, Piltown Church.")
    # ---- Children of Moses Kennington and Jane Gamble ----
    setev("I262553185318", "DEAT", "Sep 1883", AV,
          "Death corrected from 30 Oct 1883 at Cullinagh to September 1883 at The Avenue: 'Katy' Kennington, 16, was buried at Graigavine on 2 Sep 1883.")
    setev("I262553185318", "BURI", "2 Sep 1883", G)
    setev("I262553185322", "DEAT", "Nov 1888", "Ballyglasson, Fiddown, Kilkenny, Ireland")
    setev("I262553185322", "BURI", "21 Nov 1888", G)
    setev("I262553185326", "DEAT", "Sep 1885", AV)
    setev("I262553185326", "BURI", "29 Sep 1885", G)
    setev("I262553185317", "BIRT", "abt 1869", None, replace=False)
    setev("I262553185317", "BURI", "25 Nov 1881", G,
          "Probably the Richard Kennington of The Avenue, aged 12, buried at Graigavine on 25 Nov 1881; the family historian marks the link as possible.")
    setev("I262553185320", "BAPM", "15 Dec 1878", None)
    # ---- Next generation ----
    setev("I262557654412", "BIRT", "15 Aug 1906", "Ballyglasson, Fiddown, Kilkenny, Ireland", "Birth date (15 Aug 1906), baptism and death added from the Piltown registers.")
    setev("I262557654412", "BAPM", "5 Oct 1906", None)
    setev("I262557654412", "DEAT", "May 1975", AV)
    setev("I262557654412", "BURI", "20 May 1975", None)
    setev("I262552053010", "BIRT", "1 May 1912", KEEP, "Birth date (1 May 1912) and baptism (16 Jun 1912) added from the Piltown register.")
    setev("I262552053010", "BAPM", "16 Jun 1912", None)
    setev("I262566991156", "BAPM", "14 Jun 1908", None)

    # ---- Daniel and Carr (Valerie Daniels' notes, 2023) ----
    V = "from Valerie Daniels' notes on the Daniel family (2023)"
    setev("I262552729491", "DEAT", "26 Oct 1893", "Raheenarran, Kilkenny, Ireland",
          "Death corrected from December 1893 at Carrick-on-Suir to 26 Oct 1893 at Raheenarran, " + V + ".")
    setev("I262552729491", "BURI", "28 Oct 1893", "Fiddown, Kilkenny, Ireland")
    setev("I262553836810", "BIRT", "abt 1827", "Kilmoganny, Co Kilkenny, Ireland")
    setev("I262553836810", "DEAT", "12 Sep 1904", "Mount Oliver, Roscrea, Tipperary, Ireland", "Death and burial added " + V + ".")
    setev("I262553836810", "BURI", "14 Sep 1904", "Fiddown, Kilkenny, Ireland")
    setev("I262553955274", "DEAT", "25 Jun 1921", "Carrick-on-Suir, Ireland", "Death and burial added " + V + ".")
    setev("I262553955274", "BURI", "27 Jun 1921", "Fiddown, Kilkenny, Ireland")
    setev("I262553955280", "BURI", None, "Taney, Dundrum, Dublin, Ireland")
    famev("I262552053402", "I262552053123", "9 Nov 1891", "Kilmoganny, Co Kilkenny, Ireland",
          "Marriage of William Warren Carr and Sarah Daniel: 9 Nov 1891 in Kilmoganny Church (Callan was the registration district).")
    for pid in ("I262552053123",):
        P[pid]["events"] = [e for e in P[pid]["events"] if e["type"] != "MARR"]
    setev("I262552053123", "DEAT", "1 Feb 1931", "Raheenarran, Kilkenny, Ireland",
          "Death corrected from June 1931 at Thomastown to 1 Feb 1931 at Raheenarran, " + V + ".")
    setev("I262552053123", "BURI", None, "Hugginstown, Kilkenny, Ireland")
    setev("I262552053402", "DEAT", "31 Mar 1922", "Raheenarran, Kilkenny, Ireland",
          "Death corrected from September 1922 at Carrick-on-Suir to 31 Mar 1922 at Raheenarran, " + V + ".")
    setev("I262552053402", "BURI", None, "Hugginstown, Kilkenny, Ireland")
    setev("I262552326770", "BIRT", "25 Apr 1893", KEEP, "Dates added " + V + ".")
    setev("I262552326770", "DEAT", "25 Apr 1965", "Barnadown, Hugginstown, Kilkenny, Ireland")
    rename("I262552326770", "James William", "Full name (James William) " + V + ".")
    setev("I262552053398", "BIRT", "9 Jul 1897", KEEP)
    rename("I262552053398", "Cecil Townsend", "Full name and birth date " + V + ".")
    setev("I262552053399", "BIRT", "22 Jun 1898", KEEP, "Birth date " + V + ".")
    setev("I262552053400", "BIRT", "29 Sep 1899", KEEP)
    rename("I262552053400", "Helena Sarah", "Full name and birth date " + V + ".")
    setev("I262552326771", "BIRT", "6 Dec 1900", KEEP, "Dates " + V + ".")
    setev("I262552326771", "DEAT", "21 Feb 1903", KEEP)
    setev("I262552053008", "BIRT", "26 Jun 1906", KEEP, "Birth date (26 Jun 1906) " + V + ".")
    setev("I262552053008", "BURI", "10 Jul 1970", KEEP)
    return setev
