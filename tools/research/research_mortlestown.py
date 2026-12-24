"""Kilfinane Coshlea Historical Society, 1911 Census Project, Mortlestown (ouririshheritage.org), 12 Dec 2026.

Houses 2 (Thomas Patrick McCarthy) and 3 (William Fitzgerald), with the notices and photographs on those
pages (images are record captures and photos in data/evidence.json, ids ev-oih-*). John McCarthy asked for
these to be added; the society's material is shared for family history.
Run by research.py after research_gen5.py (exec, with R in scope), or standalone to update data/research.json.
"""

OIH = "https://www.ouririshheritage.org/content/archive/place/kilfinane-coshlea-historical-society/1911-census-project/mortlestown/"
H2 = {"label": "Kilfinane Coshlea Historical Society, 1911 Census Project: McCarthy occupants, Mortlestown house no. 2 (photos, notices, biography)", "url": OIH + "mccarthy-occupants-house-no-2"}
H3 = {"label": "Kilfinane Coshlea Historical Society, 1911 Census Project: Fitzgerald occupants, Mortlestown house no. 3 (notices)", "url": OIH + "fitzgerald-occupants-house-no-3-2"}
NIAH = {"label": "National Inventory of Architectural Heritage: Sycamore Lodge, Mortlestown", "url": "https://www.buildingsofireland.ie/buildings-search/building/21905616/sycamore-lodge-mortlestown-co-limerick"}
WS883 = {"label": "Bureau of Military History, Witness Statement 883: John M. MacCarthy", "url": "https://bmh.militaryarchives.ie/reels/bmh/BMH.WS0883.pdf"}
ULP = {"label": "East Limerick Brigade papers (John M. MacCarthy), University of Limerick: catalogue", "url": "https://www.ouririshheritage.org/wp-content/uploads/2024/05/4East-Limerick-Brigade-Papers.pdf"}
SPORT = {"label": "Great Limerick Sportsmen: Tom McCarthy (Limerick Local Studies)", "url": "https://limericklocalstudies.ie/wp-content/uploads/sportsmen/mccarthytommypts1&2.pdf"}
D = "12 Dec 2026"

MORT = {
    "I262552053966": {  # Thomas Patrick McCarthy
        "bio_add": "\n\n**Shop, stud and hurling.** The Kilfinane Coshlea Historical Society's account of the family says Thomas took over his father's shop and funeral business when his elder brother Patrick Joseph emigrated to America in 1888. His son Maurice later called him 'a man before his time'. Besides the grocery and bar he ran a bakery, an oil and paint store and a flour and meal trade, and employed coffin-makers. He installed his own gas plant, which lit the house and yard, and ran Kilfinane's first telephone line between his office and stores. He was a keen horseman, a race-goer and a visitor to the Dublin Horse Show, and kept stallions and brood mares at Sycamore Lodge in Mortlestown, Norah's home townland, which became the Sycamore Lodge Stud. In August 1911 a hundred tons of his hay were burned in four arson attacks, for which Limerick County Court later awarded him £437.\n\nHe is best remembered as manager and treasurer of the Kilfinane hurling club, which won Limerick's first All-Ireland title: the 1897 final, played at Tipperary town on 20 November 1898, was a 3-4 to 2-4 win over Kilkenny. When the county medals were presented on 26 December 1898 he spoke at length, and the captain, Denis Grimes, presented him with a gold medal.\n\nHe died at Sycamore Lodge on 9 October 1913 after a short illness, eleven days before his 46th birthday, and was buried in Kilfinane Old Cemetery from St Andrew's Church. His effects, valued at £2,960, passed to his widow in February 1914.",
        "records": [H2, NIAH],
        "checks": ["Two other McCarthy households lived at Mortlestown in 1911 (house 7: Daniel McCarthy, 55, and family; house 8: the brothers Jeremiah, 41, and John McCarthy, 42, 'of The Boreen'). No link to this family is known: see the society's pages for houses 7 and 8."],
        "searched": [
            {"date": D, "where": "ouririshheritage.org (Kilfinane Coshlea HS, 1911 Census Project, Mortlestown)", "what": "McCarthy houses 2, 7 and 8; Fitzgerald house 3", "found": "House 2 is this family (photos, notices and a biography, all captured here); houses 7 and 8 are other McCarthys with no stated link", "url": OIH.rstrip("/").rsplit("/", 1)[0] + "/mortlestown"},
        ],
    },
    "I262552335782": {  # Norah
        "bio_add": "\n\nThe historical society's account adds that she was a niece of James Gubbins Fitzgerald, a member of the Irish Parliamentary Party, said to have been the first MP to view Parnell's body at Brighton in October 1891. After Thomas's death she lived on Main Street, Kilfinane. She died at Dublin on 29 March 1945, a widow of 72, and after prayers at St Joseph's Church, Berkeley Street, was buried privately at Glasnevin. Her obituary described the family as 'notably concerned in the military and political events of 1918-21 in East Limerick'. She is also named on the McCarthy headstone at Kilfinane.",
        "records": [H2],
    },
    "I262552335783": {  # Kathleen
        "replace": ("She later moved to England and died at Finchley, London, on 6 March 1963.", "She married David Barry, secretary and later chief executive of the Irish Tourist Association (later Bord Fáilte), and they lived at Mount Merrion, Co. Dublin. She died a widow at her home, 38 Stanhope Avenue, Finchley, on 6 March 1963, aged 64, and was buried at Glasnevin after Mass at the Carmelite Church, Whitefriar Street."),
        "records": [H2],
    },
    "I262552326856": {"bio_add": "\n\n**His brother's family at Mortlestown.** His younger brother William (1846-1918) also farmed at Mortlestown, at house no. 3 in the 1911 census, with his wife Mary Anne Reardon and their children. Their son, Dr Maurice Fitzgerald (1881-1940), Norah's first cousin, was doctor to the East Limerick Brigade in the War of Independence; his and his family's death notices are on their own pages (Kilfinane Coshlea Historical Society, Mortlestown house no. 3).", "records": [H3]},
    "IBARRYDAVID": {"bio": "David Barry was born about 1891 at Parkclough, Glanworth, Co. Cork, and learned the hardware trade in Fermoy. He was on hunger strike in Wormwood Scrubs and served with the East Limerick flying column, where he was wounded in an ambush. Dr Maurice Fitzgerald of Mortlestown was one of those who treated him. He was afterwards adjutant of the Cork No. 2 Brigade.\n\nHe married Kathleen (Kitty) McCarthy, eldest daughter of Thomas Patrick McCarthy of Kilfinane and sister of Jack MacCarthy, the column's adjutant. About 1924 he helped to found the Irish Tourist Association in Cork, and he was its general manager when he died at Mount Merrion, Co. Dublin, on 15 March 1947. He was buried at Kilcrumper, Fermoy, with six old comrades as a guard of honour.", "records": [H2], "checks": ["His birth, marriage and death dates are not yet found."]},
    "I262552326992": {  # Jack
        "bio": "John Michael (Jack) MacCarthy was born on 8 November 1896, the eldest son of Thomas Patrick McCarthy and Norah Fitzgerald, and was four at the 1901 census in Kilfinane.\n\nIn the War of Independence he was successively commandant of the Galtee Battalion, adjutant of the East Limerick Brigade, and divisional vice officer commanding and adjutant of the 4th Southern Division. He joined the Defence Forces at their foundation and served at General Headquarters on the training and intelligence staff, rising to colonel. He later worked with the Bureau of Military History, to which he gave a witness statement (no. 883, 1953), and he wrote two chapters of 'Limerick's Fighting Story' (1947). His papers on the East Limerick Brigade are at the University of Limerick.\n\nIn 1926 he married Ina Frost. They lived at 'Dunard', 223 Cabra Road, Dublin, and had a son and three daughters. He died in St Mary's Hospital, Dublin, on 12 July 1976, aged 79, and was buried at Glasnevin.",
        "records": [H2, WS883, ULP],
        "checks": ["The Frosts and the McCarthys were close: the informant at his brother Robert's birth in 1909 was a 'Catherine M[?]', perhaps Frost. Ina Frost's parents are not yet found."],
    },
    "IFROSTINA": {"bio": "Ina Frost married John M. (Jack) MacCarthy in 1926; they lived at 'Dunard', Cabra Road, Dublin, and she survived him in 1976.", "records": [H2], "checks": ["Her birth, family and death are not yet found. The civil marriage (1926, Limerick) would name her father."]},
    "I262552337659": {"bio_add": "\n\nHe was one of Limerick's great hurlers of the 1930s: All-Ireland medals in 1934 and 1936, Munster championships in 1933-36, four or five National League titles (his obituary says 1934 to 1938) and four Railway Cups. He is remembered for holding the great Martin Kennedy scoreless in a Munster championship game. In New York he led the reorganisation of the Limerick team in 1951 and managed it for years, winning the New York championship in 1962. His death in 1968 was mourned in Kilfinane with a memorial Mass, and a memorial to him was unveiled in Kilfinane in 2011.", "records": [H2, SPORT]},
    "I262553183440": {"bio": "Patrick J. McCarthy was born at Kilfinane on 23 August 1907, a son of Thomas Patrick McCarthy and Norah Fitzgerald, and was three at the 1911 census at Mortlestown.\n\nHe qualified as a solicitor in 1930 and practised in Kilfinane, making his first appearance at Bruff District Court that September. In 1938 he was appointed a legal assistant in the Central Office of the Land Registry, Dublin, and handed his practice to Roger Fox and Co. of Kilmallock; he later served as a state solicitor. He married Helen, and they had a son and three daughters. He lived at Sycamore House, Ardpatrick, and died at Glebe House Nursing Home, Fedamore, on 15 January 1997, in his 90th year. He was taken from John McCarthy & Sons Funeral Home, Kilfinane, for Mass at St Patrick's, Ardpatrick, and buried in Kilfinane Cemetery.", "records": [H2]},
    "I262552053082": {"bio_add": "\n\nHe had served the Munster and Leinster Bank in Fethard, Enniscorthy, Cork and Tullamore before he was made manager at Cashel, about 1964, and he had once played rugby with the Dolphin club. On the evening of Monday 1 May 1967 he collapsed and died at the bank entrance while saying goodnight to visiting officials from Dublin. He was survived by Kit (Catherine), his son and his daughter, who also worked at the Cashel branch. After Requiem Mass at St John the Baptist, Cashel, he was buried at Kilfinane.", "records": [H2]},
    "I262552337662": {"bio": "Nora McCarthy was born on 10 June 1910, the second youngest daughter of Thomas Patrick McCarthy and Norah Fitzgerald, and was a baby at the 1911 census at Mortlestown. After matriculating in 1930 she entered the Presentation Order at Wicklow, taking the name Sister Brendan. She spent many years at the Presentation Convent, Clane, Co. Kildare, and was the last surviving member of the family when she died at the Presentation Convent, Kilcock, on 3 October 2003, aged 93. She was buried in Mainham Cemetery, Clane.", "records": [H2]},
    "I262553183441": {"bio": "Maurice McCarthy was born at Kilfinane on 12 March 1904, a son of Thomas Patrick McCarthy and Norah Fitzgerald. He was a commandant in the Defence Forces by 1945 and later a colonel. He described his father as 'a man before his time'. He died at Mount Merrion, Dublin, on 4 June 1987.", "records": [H2]},
    "IMCCPATRICKJ": {"bio": "Patrick Joseph McCarthy was the elder brother of Thomas Patrick McCarthy and a son of John McCarthy, general merchant of Kilfinane, and Kate Dillon. According to the Kilfinane Coshlea Historical Society, he emigrated to the United States in 1888, the year after his father died, leaving Thomas to run the family shop and funeral business.", "records": [H2], "checks": ["His baptism (Kilfinane, about 1858-1866) and his life in America are not yet found."]},
    "I262552336254": {"bio_add": " The historical society calls him a general merchant of what is now Lower Main Street, Kilfinane, and the business he left, a shop and an undertaking firm, was still trading as John McCarthy & Sons Funeral Home in 1997.", "records": [H2]},
    "I262552335905": {"bio_add": " The historical society's biography of her son Thomas gives her name as Mary Katherine Dillon.", "records": [H2]},
    # ---- Fitzgeralds, house 3 ----
    "I262553312187": {"bio": "William Fitzgerald was born at Ballinvana, Ardpatrick, on 20 December 1846, a son of Maurice Fitzgerald and Mary Teresa Gubbins, and a younger brother of Maurice Fitzgerald of Mortlestown (Norah McCarthy's father). He was with his father when he died at Mortlestown in 1878 and registered the death.\n\nHe married Mary Anne Reardon and farmed at Mortlestown. In the 1911 census he was head of house no. 3 there, aged 60 [sic], with Mary Anne, their son Maurice and daughters Maria, Ellen and Margaret, and a nephew, William Fitzgerald, 26. He died at Mortlestown on 7 July 1918.", "records": [H3]},
    "IREARDONMARYANNE": {"bio": "Mary Anne Reardon was the wife of William Fitzgerald of Mortlestown and the mother of Dr Maurice Fitzgerald. She died at Mortlestown on 22 February 1922, a widow, of arteriosclerosis, influenza and pneumonia; her son Maurice was with her. The register gives her age as 82, though she was 60 in the 1911 census.", "records": [H3], "checks": ["Her marriage to William Fitzgerald (about 1875-1880) would give her father's name and her own townland."]},
    "IFITZMAURICEDR": {"bio": "Dr Maurice M. Fitzgerald was born on 23 November 1881, the son of William Fitzgerald of Mortlestown and Mary Anne Reardon, and a first cousin of Norah McCarthy. He trained in medicine at Glasgow and practised from Ardpatrick.\n\nIn the War of Independence he was doctor to the East Limerick Brigade. After the Knocklong rescue of May 1919 he attended Dan Breen, Sean Hogan, Seamus Robinson and Sean Treacy at David Clancy's in Cush, and through 1920 and 1921 he travelled for miles at night, in curfew, to the wounded and sick. He paid seventy visits to Liam Hayes, wounded at the Dromkeen ambush, and once, when British troops raided while he was with a wounded man, had the patient dressed and stood beside a thatcher's ladder until the raid had passed. He died at his home at Ardpatrick on 20 September 1940, aged 58, and was buried at the Abbey, Ballyorgan, with a large attendance of old IRA men; Colonel Hayes came from Dublin for the funeral.", "records": [H3]},
    "IFITZMARIATROCHE": {"bio": "Mary Teresa (Maria) Fitzgerald, a daughter of William Fitzgerald of Mortlestown and Mary Anne Reardon, was 29 in the 1911 census. She married a Mr Roche and had a son and daughters. She died at her daughter's home, Fairyfield, Kilmallock, on 7 March 1966, aged 86.", "records": [H3], "checks": ["Her husband's name and the marriage are not yet found."]},
    "IFITZELLENEILY": {"bio": "Ellen (Eily) Fitzgerald, a daughter of William Fitzgerald and Mary Anne Reardon, lived all her life at Mortlestown. She died there on 25 August 1959, aged 79, and was buried at the Abbey, Ballyorgan.", "records": [H3]},
    "IFITZMARGARETM": {"bio": "Margaret M. Fitzgerald, a daughter of William Fitzgerald and Mary Anne Reardon, was 26 in the 1911 census at Mortlestown.", "records": [H3], "checks": ["Her later life is not traced; she is not named in her brother's or sisters' notices of 1940-1966."]},
}


def apply(R):
    for pid, v in MORT.items():
        r = R.setdefault(pid, {"bio": "", "records": [], "checks": [], "refs": []})
        if v.get("bio") and not r.get("bio"): r["bio"] = v["bio"]
        if v.get("replace") and v["replace"][0] in r.get("bio", ""): r["bio"] = r["bio"].replace(*v["replace"])
        if v.get("bio_add") and v["bio_add"].strip()[:60] not in r.get("bio", ""): r["bio"] = r.get("bio", "") + v["bio_add"]
        r.setdefault("records", []); r.setdefault("checks", [])
        for x in v.get("records", []):
            if x["url"] not in [y.get("url") for y in r["records"]]: r["records"].append(x)
        for c in v.get("checks", []):
            if c not in r["checks"]: r["checks"].append(c)
        s = r.setdefault("searched", [])
        for x in v.get("searched", []):
            if x not in s: s.append(x)


if "R" in globals():
    apply(R)
elif __name__ == "__main__":
    import json, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "research.json")
    R = json.load(open(p))
    apply(R)
    json.dump(R, open(p, "w"), ensure_ascii=False, indent=1)
    print("research_mortlestown: applied")
