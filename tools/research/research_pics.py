import json
# Period and place pictures from Wikimedia Commons for people's pages (exec'd last from research.py)
LICN = {"SA2.0": "CC BY-SA 2.0", "SA3.0": "CC BY-SA 3.0", "SA4.0": "CC BY-SA 4.0", "BY2.0": "CC BY 2.0", "BY3.0": "CC BY 3.0",
        "PD": "Public domain", "NR": "No known copyright restrictions", "CC0": "CC0"}
RAW = {}
for line in open("/home/claude/scripts/pics_raw.txt", encoding="utf-8"):
    if line.strip():
        k, f, l, a = line.rstrip("\n").split("|")
        RAW[k] = (f, LICN[l], a)
CAP = {
 "A0.0": "Kilmoganny village, Co. Kilkenny",
 "A0.5": "Kilmoganny today",
 "A4.1": "Indoor servants at Bessborough House, Piltown, about 1900",
 "C8.1": "Bessborough House, the Earl of Bessborough's seat near Piltown, in 1818",
 "A5.0": "The old tower at Piltown",
 "A5.1": "Piltown Church of Ireland church",
 "A5.4": "Farmland near Piltown",
 "A6.1": "The relief on the Carrickshock memorial (1925)",
 "B5.1": "The old graveyard at Hugginstown, near Carrickshock",
 "B6.0": "Knocktopher, Co. Kilkenny",
 "A9.0": "Abbey Leix, the house of Viscount de Vesci, the Abbeyleix landlord",
 "A10.0": "Main Street, Abbeyleix",
 "A10.1": "The church at Abbeyleix",
 "A11.5": "The ruined castle at Ballinakill, Co. Laois",
 "B8.2": "The gate lodge of Heywood House, Ballinakill",
 "A12.0": "Main Street, Ballyroan",
 "A14.0": "The courthouse in Kilkenny city",
 "A15.1": "The chapel at the British war cemetery at St Sever, Rouen",
 "A16.0": "A Royal Irish Regiment cap badge of the First World War",
 "A17.0": "Pembroke Castle in 1775, by Paul Sandby",
 "A18.1": "Kilfinane village centre",
 "B11.0": "The great motte at Kilfinane",
 "A19.1": "Ardpatrick and the Ballyhoura country, Co. Limerick",
 "A20.3": "Cloghleagh Castle, near Kilworth, Co. Cork",
 "A21.0": "The Clock Gate, Youghal",
 "C12.5": "South Main Street and the Clock Gate, Youghal, about 1900",
 "A23.3": "Enniscorthy Castle",
 "A24.0": "A disused slate quarry near Inchanaglogh, in the slate country between Carrick-on-Suir and Ahenny",
 "B2.0": "Ormond Castle, Carrick-on-Suir",
 "C7.1": "The old bridge at Carrick-on-Suir",
 "A25.1": "Mullinahone, Co. Tipperary",
 "A25.6": "The muster of the Young Irelanders at Mullinahone in July 1848, as pictured by W. B. Wollen about 1909",
 "A27.0": "A street in Ballingarry, Co. Tipperary, in 1848",
 "A26.0": "Callan, Co. Kilkenny",
 "B19.0": "The ruined church at Kilvemnon, Co. Tipperary",
 "A28.0": "St Giles' Church, Scartho",
 "A47.4": "Lincoln Cathedral, seen from Lincoln Castle",
 "A29.1": "St Andrew's Church, Bonby",
 "A30.0": "St Lawrence's Church, Thornton Curtis",
 "A31.0": "The gatehouse of Thornton Abbey, near Thornton Curtis",
 "A32.0": "Trinity College, Cambridge, in 1690, by David Loggan",
 "A33.4": "Carlisle Cathedral",
 "C0.0": "The thatched tithe barn at Easington, Holderness",
 "A34.4": "Great Ayton, North Yorkshire",
 "A37.4": "Detail of a Down Survey parish map of Co. Kerry, made in the 1650s",
 "A36.0": "The ruined church at Kilgarvan, Co. Kerry",
 "C3.0": "Killowen old parish church, Kenmare",
 "A38.3": "A thatched cottage of 1757 at Mooncoin, Co. Kilkenny",
 "B14.4": "Kilkenny Castle in 1830",
 "A39.0": "Taney Church, Dundrum",
 "B12.0": "Capel Street, Dublin",
 "A40.0": "Castle Otway, Templederry, Co. Tipperary",
 "A41.3": "St Mary's Church, Kilmeadan, Co. Waterford",
 "A45.4": "Coumshingaun lake in the Comeragh Mountains",
 "A42.2": "Christ Church Cathedral, Waterford",
 "A43.6": "Roscrea Castle in 1834",
 "A44.4": "The West Gate, Clonmel",
 "D1.0": "Pigs driven to market along Friar Street, Youghal, about 1900",
 "D2.0": "Tybroughney (Tibberaghny) Castle, a 15th-century tower house near Piltown. A John Lyndon held the townland around it before 1737",
}
def P_(k):
    f, lic, a = RAW[k]
    return {"file": f, "title": CAP[k], "author": a, "licence": lic}

KIL = ["A0.0"]; PILT = ["A5.1", "A5.0", "A5.4"]; BESS = ["C8.1", "A4.1"]
ASSIGN = {
 # Daniel and Boyle
 "I262553837161": ["B14.4", "C8.1", "A4.1"],                      # John Daniel of Raheen
 "IDANHENRYSR": ["B14.4", "C8.1"],
 "IDANHENRYJR": ["C7.1", "A0.0"],
 "I262552729491": ["A0.0", "C8.1", "A0.5"],                        # James Daniel
 "I262553836810": ["A0.0", "A43.6"],                               # Anne Boyle
 "I262553837179": ["A6.1", "B6.0", "B5.1", "A0.0"],                # Edward Boyle (Friston engraving stays first)
 "I262555174523": ["A0.0", "A0.5"],                                # Thomas Daniel of Blackbog
 "I262553955274": ["A40.0", "C7.1", "A0.0"],                       # John (Jack) Daniel
 "I262553955276": ["A43.6", "A0.0"],                               # Anna Maria
 "I262553955280": ["B12.0", "A39.0"],                              # Abraham
 "I262553955285": ["A42.2"],                                       # James Daniel jr
 "I262552053123": ["A0.0", "A0.5"],                                # Sarah Daniel
 # Carr and Warren
 "I262552053402": ["A11.5", "A14.0", "A0.0"],                      # William Warren Carr
 "ICARRHENRY1828": ["A10.1", "A10.0", "A12.0"],
 "ICARRHENRYSR": ["A12.0", "A9.0"],
 "ICARRMARYW": ["A10.1", "A9.0"],
 "IWARRENWILL": ["A9.0", "A10.0"],
 "ICARRGEORGE1868": ["B8.2", "A10.0"],
 "ICARRJOHNT1865": ["A10.0"],
 "I262552053397": ["A16.0", "A15.1"],                              # Albert Carr
 "I262552053398": ["A17.0"],                                       # Cecil Carr
 "I262552053008": PILT[:2] + ["A0.0"],                             # Olivia
 # Kennington, Piltown
 "I262552053010": PILT,
 "I262552727415": PILT + ["A4.1"],
 "I262552727468": PILT,
 "I262553184620": ["A41.3", "C8.1", "A4.1"],                       # Moses of Bessborough, m. Kilmeadan
 "I262553185316": ["A41.3", "A45.4"],                              # Jane Gamble
 "I262557103200": ["A41.3", "A45.4"],                              # Richard Gamble
 "I262557103201": ["A45.4", "A41.3"],                              # Catherine Gamble
 "I262557081310": ["A5.4", "C8.1"],                                # Ralph of Corloughan
 "I262557103916": ["A5.4"],
 "I262553185312": ["B14.4", "C8.1"],                               # Moses (1787)
 "I262557103920": PILT[:2], "I262557103919": PILT[:2], "I262557654412": PILT[:2],
 "I262557103925": ["C7.1", "A5.1"], "I262557103933": PILT[:2], "I262557103918": PILT[:2],
 "I262558352597": ["A38.3"], "I262558352450": ["A38.3"],           # Rathkieran Kenningtons
 # Cromwellian and English Kenningtons
 "I262558356274": ["A32.0", "A33.4", "C0.0", "A37.4", "A36.0", "C3.0"],
 "I262558356275": ["C0.0"],
 "I262558356155": ["C0.0", "A37.4"],
 "I262558356276": ["A34.4"],
 "I262558356808": ["A30.0", "A31.0"],
 "I262558357702": ["A29.1", "A32.0", "A30.0"],
 "I262558357943": ["A29.1", "A30.0"],
 "I262558358035": ["A29.1"],
 "I262558357835": ["A28.0", "A47.4"],
 "I262558358623": ["A28.0", "A47.4"],
 "I262558358624": ["A28.0", "A47.4"],
 "I262558359190": ["A47.4"],
 # Kickham, Ahern, Walsh
 "I262552579584": ["A24.0", "B2.0", "A27.0"],                      # John Kickham, slate maker
 "I262552579585": ["B2.0", "C7.1"],                                # Mary Walsh
 "I262552054140": ["C12.5", "A21.0", "A23.3"],                     # Patrick Kickham
 "I262552054143": ["C12.5", "A21.0", "A23.3"],                     # Brigid Ahern
 "I262553312930": ["C12.5", "A21.0"],                              # Michael Ahern
 "IONEILLKATE": ["A21.0", "C12.5"],
 "IAHERNMICHSR": ["A21.0"],
 "IONEILLEDMUND": ["D1.0", "C12.5"],
 "I262557480178": ["D2.0", "C8.1"],
 "ILYNDONTHOMAS1811": ["D2.0", "C8.1"],
 "ILYNDONRICHARD1811": ["C8.1"],                                         # John Lyndon of Gortrush (Bessborough estate)
 "IONEILLPHILIP": ["D1.0"],
 "IONEILLMARYANNE": ["C12.5"],
 "ILOUGHLINEDW": ["A21.0"],                                # Kate O'Neill
 "IAHERNELEANOR": ["C12.5", "A21.0"],                              # Helena (Eleanor) Loughlin
 "I262552053080": ["A21.0", "A23.3"],                              # Catherine Kickham
 "I262556942324": ["A27.0", "A25.6", "A26.0"],                     # Laurence Kickham
 "I262557481475": ["A26.0", "A27.0"],                              # Catherine Rice
 "I262557480968": ["A25.1", "A25.6"],                              # Thomas Kickham
 "I262557481467": ["A25.1"],
 "I262557481469": ["A25.1"], "I262557481470": ["A25.1"], "I262557481472": ["A25.1"],
 "I262557481717": ["B19.0"],
 # McCarthy and Fitzgerald
 "I262552053966": ["A18.1", "B11.0", "A19.1"],
 "I262552336254": ["A18.1", "B11.0"],
 "I262552335905": ["A18.1"],
 "I262552053082": ["A18.1", "A44.4"],
 "I262552335782": ["A19.1", "A18.1"],
 "I262552326856": ["A19.1"],
 "I262552326857": ["A20.3", "A19.1"],
}
# Everyone else: pictures for the place they mostly lived (residence counts most), by keyword.
GROUPS = [
 (("kilmoganny","kilmaganny","raheenarran","rahanarran","monteen","blackbog","boolyglass","hugginstown","whitechurch"), ["A0.0","A0.5"]),
 (("piltown","fiddown","corloughan","graigavine","ballyglass","the avenue","tobernabrone","bessborough","templeorum","dowling"), ["A5.1","A5.0","C8.1"]),
 (("carrick",), ["C7.1","B2.0"]),
 (("kilfinane","kilfinnane","ardpatrick","mortlestown","kilmallock"), ["A18.1","B11.0","A19.1"]),
 (("mullinahone","tullamaine","ballingarry","kilvemnon"), ["A25.1","A27.0"]),
 (("youghal",), ["C12.5","A21.0"]),
 (("enniscorthy",), ["A23.3"]),
 (("abbeyleix","ballinakill","lisbigney","ballyroan","queen's county","laois"), ["A10.0","A10.1"]),
 (("scartho","riby","grimsby","clee"), ["A28.0","A47.4"]),
 (("lincoln",), ["A47.4"]),
 (("bonby",), ["A29.1"]),
 (("thornton",), ["A30.0","A31.0"]),
 (("rathkieran","mooncoin"), ["A38.3"]),
 (("kilmeadan","kilmeaden","cullinagh","comeragh"), ["A41.3","A45.4"]),
 (("clonmel",), ["A44.4"]),
 (("waterford",), ["A42.2"]),
 (("roscrea",), ["A43.6"]),
 (("kilgarvan",), ["A36.0"]),
 (("kenmare",), ["C3.0"]),
 (("easington",), ["C0.0"]),
 (("great ayton",), ["A34.4"]),
 (("callan",), ["A26.0"]),
]
W8 = {"RESI":3,"CENS":3,"OCCU":2,"BIRT":2,"BAPM":2,"CHR":2,"DEAT":2,"BURI":1.5,"MARR":1}
TD = json.load(open("/home/claude/family/data/tree.json"))
TP = TD["people"]; TP = {p["id"]: p for p in TP} if isinstance(TP, list) else TP
TF = TD["families"]; TF = {f["id"]: f for f in TF} if isinstance(TF, list) else TF
def living(p):
    yrs = [e["sort"][0] for e in p["events"] if e["type"] in ("BIRT","BAPM") and e.get("sort")]
    return not any(e["type"] in ("DEAT","BURI") for e in p["events"]) and (yrs[0] if yrs else 0) > 1925
PICS = {}
for pid, keys in ASSIGN.items():
    if pid in TP: PICS[pid] = [P_(k) for k in keys]
auto = 0
for pid, p in TP.items():
    if pid in PICS or living(p): continue
    evs = p["events"] + [e for f in p.get("fams", []) for e in TF.get(f, {}).get("events", [])]
    best, bs = None, 0
    for kws, keys in GROUPS:
        sc = sum(W8.get(e["type"], 0) for e in evs if e.get("place") and any(k in e["place"].lower() for k in kws))
        if sc > bs: best, bs = keys, sc
    if best and bs >= 2:
        PICS[pid] = [P_(k) for k in best]; auto += 1
# Pictures already on a research entry (Edward Boyle's engraving) go first
for pid in list(R):
    if R[pid].get("pic"):
        PICS[pid] = [R[pid]["pic"]] + [q for q in PICS.get(pid, []) if q["file"] != R[pid]["pic"]["file"]]
    R[pid].pop("pic", None); R[pid].pop("pics", None)
json.dump(PICS, open("/home/claude/family/data/pics.json", "w"), ensure_ascii=False, indent=1)
print(len(PICS), "people with pictures,", auto, "by place")
