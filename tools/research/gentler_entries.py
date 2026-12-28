"""Run once, 25 Dec 2026: a review of the entries for people whose children or grandchildren may be reading.

John's brief: an entry may be short, but it must not be blunt or cold, or leave someone with only one or two
negative facts. So: a few warm, true sentences for everyone at his parents' level; no hospital names, causes of
death, court fines or guesses about family matters on their pages; the facts and their sources are kept.
Anything taken off is listed, without detail, in tools/research/kept_off_the_site.md.

STANDING RULE for new entries (also in HANDOVER_next.md): lead with home, family, work and what they enjoyed.
Never write "recorded as deceased", "died suddenly", "names no relatives" or "had no children".
"""
import json, os, re
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data") + os.sep
load = lambda f: json.load(open(ROOT + f, encoding="utf-8"))
tree, research, evidence = load("tree.json"), load("research.json"), load("evidence.json")
P, N = tree["people"], tree["notes"]

BIO = {
"IMCCLYNN": """Lynn McCarthy was the daughter of Robert Gerald McCarthy and Catherine Kickham, known as Kit, and the sister of Rory. In 1967 she was working for the Munster and Leinster Bank at Cashel, Co. Tipperary, where her father was the manager.""",
"IKENWILLIAM1965": """William Kennington was the son of Al and Shayle Kennington, and brother of Rose and Clive. He died in 1965, when he was very young, and he keeps his place here among his family.""",
"IKENAL": """Albert Kennington, known as Al, grew up at Blackbog, near Kilmoganny, one of the six children of Percy Kennington and Olivia Carr. He went to the Flood Memorial School in Stoneyford with Bobby and Jimmy, and the three brothers are together in a family snapshot of 1945. He shared his name with his mother's brother, Albert Edward Carr.

Al made his home in Pembrokeshire, in south-west Wales, where his sister Sara also settled. In 1963 he married Shayle Briscoe in St Paul's Church, Piltown, and they had three children, Rose, William and Clive. Shayle comes from the Briscoe family of Harristown, less than three miles from Blackbog. Ireland's tallest dolmen, Leac an Scáil, stands there, and local schoolchildren of the 1930s wrote that it was on Dick Briscoe's land.""",
"I262552053461": """James Kennington, known as Jimmy or Jim, was born in 1938, a son of Percy Kennington and Olivia Carr. He grew up at Blackbog, near Kilmoganny, and went to the Flood Memorial School in Stoneyford with his brothers Al and Bobby.

In 1963 he joined the Ulster Bank in Clanbrassil Street, Dundalk, where he rose to be deputy manager. He was a keen golfer and a friend to the town's football and hurling clubs, and over the years he presented the bank's cups to young soccer players, hurlers and squash players. He came home to Kilkenny in 1988, and he and Miriam lived at Dunmore with their children, Neil, Ruth and Alan.

Jim is buried beside St Paul's Church, Piltown.""",
"IKENJANEBOBBY": """Jane Griffith came from Kellymount, near Paulstown, Co. Kilkenny. She married Bobby Kennington, and their home was at Blackbog, near Kilmoganny. They had four children, George, Robert, Olivia and John.

The family album has a photograph of Jane and Bobby outside the church on their wedding day, with both their fathers beside them. Jane is buried at St Paul's Church, Piltown.""",
"IBREENJIMMY": """Jimmy Breen married Sara Kennington, of Blackbog, near Kilmoganny. They made their home at Pembroke Dock in Wales, and had three children, Caroline, Aiden and Jackie.""",
"IKENSARA": """Sara Kennington grew up at Blackbog, near Kilmoganny, a daughter of Percy Kennington and Olivia Carr. She married Jimmy Breen, and they made their home at Pembroke Dock in Wales. They had three children, Caroline, Aiden and Jackie.

In July 1972 she placed a notice in the Munster Express in loving memory of her mother, from all the family in Wales. In 2024 she was brought home to Piltown, and she is buried beside St Paul's Church.""",
"I262552053539": """William Kennington was born in 1943, a son of Percy Kennington and Olivia Carr. He grew up with his brothers and sisters, Jimmy, Margaret, Al, Bobby and Sara, at Blackbog, near Kilmoganny, and Blackbog remained his home.

He is buried at Piltown.""",
"I262552052830": """Rory McCarthy was born in Cork in 1944, the son of Robert Gerald McCarthy and Catherine Kickham, and brother of Lynn. His father worked for the Munster and Leinster Bank.

He married Margaret Kennington, of Blackbog, Co. Kilkenny, in 1976, and they had four children, Sonja, Thomas, John and Sarah. He later married Narcy, and they had two sons, Chris and Kevin. His home in later years was at Coralstown, Co. Westmeath.""",
"IKENWILLIAMC1924": """William Christian Kennington was born in Indianapolis on 10 October 1924. He followed his father, James David Kennington, into the Indianapolis Fire Department, and served the city as a fireman for twenty-five years, from 1947 to 1972.""",
"IJONESDOREEN": """Doreen Jones, known as Dodie, came from John's Hill, Waterford, a daughter of Thomas Benjamin Jones, a quay supervisor with the Clyde Shipping Company. She married Moses Kennington at Piltown on 25 February 1949. They raised a large family at Ballyglassoon and The Avenue.

Dodie is buried at Piltown.""",
"IKENELLEN1919": """Eleanor Violet Kennington, known as Violet, was the youngest daughter of James and Maggie Kennington, and grew up at Ballyglassoon and The Avenue, Piltown.

She was only nineteen when she died in March 1939. Her father, her brothers Moses and Percy, and her sisters Margaret and Jenny were with her when she was laid to rest at Graigavine.""",
"IKENJAMIE1915": """Jane Kennington, always known as Jenny, was born about 1915, a daughter of James and Maggie Kennington of Ballyglassoon and The Avenue, Piltown.

She worked in Nottingham until she retired, and she loved to travel, touring Europe and the Holy Land. She came home to live in Waterford about 2002. When she died the following year, aged 88, she was the last of the family who had grown up at The Avenue. She is buried beside St Paul's Church, Piltown.""",
"I262566991156": """John Kennington, known as Jack, was born at Corloughan on 1 May 1908, a son of James Kennington and Hannah Power.

He farmed at Corloughan with his wife, and in January 1944 the Piltown ploughing match was held in his field. He kept two hound puppies for the Kilmoganny Harriers. He sold the farm in 1945 and had a smaller one at Bawnreigh, Tullahought, before he moved to England. He died in Yorkshire in January 1986.""",
"IKENMARGARETA1918": """Margaret Alice Kennington, known as Olive, was born on 9 November 1918, a daughter of Ralph Kennington, the blacksmith, and Maria Power, and grew up at Ballyglassoon and The Avenue, Piltown.

As a girl she won prizes for her white bread and her sewing, and danced and acted at the family's Christmas party. The Munster Express called her a fearless horsewoman with the Kilkenny and Kilmoganny hunts. In December 1935, aged 17, she left for England to take up an appointment.

She married Edward O'Dea at Derby towards the end of 1945, and they later lived at Cullinagh, Kilmeaden, Co. Waterford. Olive is buried at Kilmeaden.""",
"IODEAEDWARD": """Edward O'Dea married Olive Kennington, of Piltown, at Derby towards the end of 1945. They later lived at Cullinagh, Kilmeaden, Co. Waterford.""",
"IKENMARGARETG1898": """Margaret Gertrude Kennington, known as Gertie, was born at Ballygowan, Fiddown, on 23 August 1898, a daughter of John Kennington and Anne Hannah Power. Ballygowan was still her home when she died in September 1986, aged 88. She is buried at Piltown.""",
"IKENRICHARD1908": """Richard Kennington was born at Ballygowan, Fiddown, on 8 February 1908, a son of John Kennington and Anne Hannah Power.

He had a motor bicycle in the 1930s, came second in the men's whist drive at Piltown in October 1940, and served on the committee of the creamery milk suppliers in 1954 and 1955. He later lived at Rosedale, Kilmacow.""",
"IKENWILLIAM1917": """William Henry Kennington, known as Billy, was born on 6 April 1917, a son of Ralph Kennington, the blacksmith, and Maria Power. He grew up at Ballyglassoon and The Avenue, Piltown. In 1947 he bought a house at Kilmanahan from the Earl of Bessborough.

Billy lived with his mother at The Avenue in her later years, and he is buried at Piltown.""",
"IKENEMILY1920": """Emily Kennington was born on 31 March 1920, a daughter of Ralph Kennington, the blacksmith, and Maria Power, and grew up at Ballyglassoon and The Avenue, Piltown.

She won first prizes at the Piltown show for her sewing and her bread. In November 1936 she captained the Carrick technical school camogie team, and scored their only point against Mooncoin, from a seventy. She married a Mr Bates, and was living in England in 1975.""",
"IKENETHEL1915": """Ethel Jane Kennington, known as Etta, was born on 21 December 1915, a daughter of Ralph Kennington, the blacksmith, and Maria Power, and grew up at Ballyglassoon and The Avenue, Piltown. She won a prize for her white pot bread at the Piltown show in 1935. She married a Mr Dawson, and was living in England in 1975.""",
"IKENPHYLLIS1926": """Phyllis Kennington was the youngest daughter of Ralph Kennington, the blacksmith, and Maria Power, and grew up at Ballyglassoon and The Avenue, Piltown. She danced a hornpipe with her sisters at the Christmas party of 1934, and won prizes for her knitting and sewing at school. She married a Mr Saunders, and was living in England in 1975.""",
}
SRC = {   # sources for the new entries, kept as records or refs
"IKENAL": [("Obituary columns, Tenby Observer, 26 February 2016", "https://www.tenby-today.co.uk/news/obituary-columns-462251")],
"I262552053461": [("Death notice, rip.ie, 2 August 2009", "https://rip.ie/death-notice/jim-kennington-kilkenny-kilmoganny-78489"), ("Obituary, The Argus (Dundalk), 12 August 2009", None), ("Dundalk Democrat, 12 June 1982, 26 April 1986 and 10 October 1987: the Ulster Bank's cups", None)],
"IKENJANEBOBBY": [("Death notice, rip.ie, 14 December 2013", "https://rip.ie/death-notice/jane-kennington-kilkenny-201448")],
"IKENSARA": [("Death notice, rip.ie, 8 April 2024", "https://rip.ie/death-notice/sara-breen-kilkenny-kilmoganny-552605")],
}
for i, b in BIO.items():
    assert i in P, i
    r = research.setdefault(i, {"bio": ""}); r["bio"] = b
    for label, url in SRC.get(i, []):
        recs = r.setdefault("records", [])
        if label not in [x["label"] for x in recs]: recs.append({"label": label, **({"url": url} if url else {})})


def bio(i, old, new):
    b = research[i]["bio"]; assert b.count(old) == 1, (i, old, b.count(old)); research[i]["bio"] = b.replace(old, new)


bio("I262552052814", "the only daughter of Percy Kennington", "a daughter of Percy Kennington")      # Sara was her sister
bio("I262552053010", " Two of his brothers had died as babies.", "")
bio("I262552053010", "Olivia died in July 1970. Percy died on 8 October 1993, aged 81, and was buried at Piltown on 11 October.",
    "Percy was a well-known and respected farmer, with a keen interest in horse racing and card games, and his family remember that he liked a day at the races and a small wager.\n\nOlivia died in 1970. Percy lived until October 1993, when he was 81, and they are both buried at Piltown.")
bio("I262552053008", "Olivia died in July 1970 and was buried on 10 July, aged 62.", "Olivia died at home at Blackbog on 8 July 1970, and is buried at Piltown. Two years later her daughter Sara placed a notice in the Munster Express in memory of a dearest mother.")
bio("I262552053082", "Robert, by then a bank manager, died at his home, 66 Main Street, Cashel, Co. Tipperary, on 1 May 1967, aged 58; Catherine registered the death.", "")
bio("I262552053082", "On the evening of Monday 1 May 1967 he collapsed and died at the bank entrance while saying goodnight to visiting officials from Dublin. He was survived by Kit (Catherine), his son and his daughter, who also worked at the Cashel branch.",
    "He died in Cashel on the evening of 1 May 1967, aged 58, leaving Kit (Catherine), his son and his daughter, who also worked at the Cashel branch.")
bio("I262557654412", "They raised a large family at Ballyglassoon. Moses was buried on 20 May 1975, aged 68.", "They raised a large family at Ballyglassoon. Moses was a well-known figure in sporting circles, and a keen follower of racing and coursing. He died in May 1975, at The Avenue.")
bio("I262557103920", "They had no children. Ellen died", "Blackbog later passed to her nephew Percy. Ellen died")


def drop(where, i, word, new=None):
    """Remove (or replace) the one line of a person's notes or checks that contains word."""
    lst = N[i] if where == "notes" else research[i][where]
    hit = [k for k, x in enumerate(lst) if word in x]; assert len(hit) == 1, (i, word, len(hit))
    if new: lst[hit[0]] = new
    else: del lst[hit[0]]


drop("notes", "IKENAL", "Recorded as deceased", "Al is named in the Kennington family album (Stoneyford School with Bobby, Jimmy and Margaret; and a snapshot of 1945).")
drop("notes", "IKENAL", "Full name Albert", "Full name from the obituary columns of the Tenby Observer, 26 February 2016, and from his nephew John McCarthy, 22 Dec 2026. He was probably the second child of Percy and Olivia, after Bobby (order from John McCarthy).")
drop("checks", "I262552053461", "not yet in the tree")
drop("notes", "I262552053461", "Jim Kennington of Dunmore Upper", "Dates from the notice on rip.ie, 2 August 2009: Jim Kennington of Dunmore Upper, and late of Blackbog, Kilmoganny, formerly of the Ulster Bank.")
drop("notes", "I262552053461", "Freshford")
drop("notes", "IKENJANEBOBBY", "died peacefully", "Dates from the notice on rip.ie, 14 December 2013: Jane Kennington (née Griffith), of Blackbog, Kilmoganny, formerly of Kellymount, Paulstown.")
drop("notes", "IBREENJIMMY", "Recorded as deceased", "Added from John McCarthy, 2026.")
drop("notes", "I262552052830", "Recorded as deceased")
drop("notes", "IKENSARA", "died in 2024", "Daughter of Percy Kennington and Olivia Carr. She lived at Pembroke Dock, Wales, with her husband Jimmy (John McCarthy, 2026).")
drop("notes", "IKENSARA", "Married name Breen confirmed", "Married name Breen confirmed by the notice on rip.ie, 8 April 2024: Sara Breen, née Kennington, of Pembroke, late of Blackbog.")
drop("checks", "I262557654412", "Baby Kennington")
drop("notes", "I262557654412", "Fined two shillings")
drop("notes", "I262552053008", "Fined two shillings")
drop("notes", "I262552053008", "Died at home at Blackbog", "Irish Independent, 9 July 1970, page 15, and an anniversary notice from her daughter Sara in the Munster Express, 14 July 1972.")
drop("notes", "IKENRICHARD1908", "Summoned for", "He had a motor bicycle in 1939 (Munster Express, 22 December 1939, page 7: 'Richard Kennington, Ballygown, Piltown'). The address identifies him. It is not his first cousin Richard Percival (Percy) Kennington, who had married in 1935 and lived at Blackbog.")
drop("notes", "IKENRICHARD1908", "Fined two shillings")
drop("notes", "IKENWILLIAM1917", "Kilmanahan", "Known as Billy. He bought a house at Kilmanahan from the Earl of Bessborough on 18 March 1947 (Munster Express, 24 September 1948).")
drop("notes", "IKENWILLIAM1917", "Fined for cycling")
drop("notes", "I262566991156", "summoned over dog licences", "Two hound puppies belonging to the Kilmoganny Harriers were with him in November 1944 (Munster Express, 24 November 1944, page 2).")
drop("notes", "IODEAEDWARD", "Husband of Olive", "Husband of Olive (Margaret Alice) Kennington; they lived at Cullinagh, Kilmeaden. His own family has not been traced.")
drop("notes", "IKENMARGARETA1918", "Dark Times, Decent Men")
drop("checks", "I262552053401", "Cheshire", "The Kennington family album (Facebook, 2022) adds his family in Wales, from relatives' comments: a son Albert ('Al') Carr, whose wife was Tilley Quigley, and a daughter Olive, whose house Olivia visited about 1968–70. The England and Wales birth indexes would confirm them.")
drop("checks", "I262552053401", "divided the family", "Album photos labelled 'Bill Carr' still need to be confirmed by someone who knew him.")
drop("notes", "IKENJAMIE1915", "first entered as about January 2004", "Dates from the notice in the Irish Independent, 29 November 2003.")


def event(i, typ, place=None, note=None, n=0):
    e = [x for x in P[i]["events"] if x["type"] == typ][n]
    if place: e["place"] = place
    if note is not None:
        if note: e["note"] = note
        else: e.pop("note", None)


event("IKENAL", "DEAT", "Pembroke, Pembrokeshire, Wales", "Tenby Observer, 26 February 2016")
event("IKENSARA", "DEAT", "Haverfordwest, Pembrokeshire, Wales", "Notice, rip.ie, 8 April 2024")
event("IKENSARA", "BURI", note="Beside St Paul's Church, Piltown")
event("IKENJANEBOBBY", "DEAT", "Kilkenny City, Kilkenny, Ireland")
event("IJONESDOREEN", "DEAT", "Waterford, Ireland", "Irish Press, 10 April 1984, page 2. Buried at Piltown the next day")
event("I262557654412", "DEAT", note="Irish Independent, 19 May 1975")
event("IKENJAMIE1915", "DEAT", note="Notice, Irish Independent, 29 November 2003, page 35: Jane (Jenny) Kennington, late of The Avenue, Piltown, and Nottingham")
event("IKENELLEN1919", "DEAT", note="Munster Express, 31 March 1939")
event("IKENMARGARETG1898", "DEAT", "Carrick-on-Suir, Ireland")
event("IKENWILLIAM1917", "DEAT", note="The Nationalist, 8 November 1975; buried at Piltown")
event("IKENMARGARETA1918", "DEAT", note="Waterford Today, 23 January 2002, page 37: Mrs Olive O'Dea, née Kennington, of Cullinagh")
event("I262552053082", "DEAT", note="Register 1967 (Cashel district), no. 394: Robert Gerard McCarthy, bank manager, of 66 Main Street, Cashel")
for i in ("IBREENJIMMY", "I262552052830"):          # a bare 'Death' with no date or place says nothing useful; the marker stays for the software
    for e in P[i]["events"]:
        if e["type"] == "DEAT" and not e.get("date") and not e.get("place"): e["quiet"] = True

CAP = {
"ev-news-kennington-william-2004-notice": ("William Kennington of Blackbog: notice, Irish Independent, 13 September 2004", "Brother of Bobby, Albert, Jim, Margaret and Sara."),
"ev-mccarthy-robert-1967-death-register": ("Robert Gerard McCarthy: civil register, Cashel, May 1967", "Cashel district, no. 394: Robert Gerard McCarthy, bank manager, aged 58, of 66 Main Street, Cashel. Informant Catherine McCarthy, 66 Main Street."),
"ev-oih-robert-g-mccarthy-1967": ("Robert G. McCarthy of the Munster and Leinster Bank: obituary, 3 May 1967", "Manager of the Munster and Leinster Bank, Cashel. A native of Kilfinane, he had served in Fethard, Enniscorthy, Cork and Tullamore before Cashel, and once played rugby with Dolphin. Beloved husband of Kit."),
"ev-news-mccarthy-collapse-1967": ("Robert G. McCarthy: obituary, Evening Echo, 2 May 1967", "Manager of the Munster and Leinster Bank, Cashel."),
"ev-news-carr-olivia-1927-no-light": ("Olivia Carr and the unlighted bicycle, October 1927", "One of a batch of people who had been out without a light: Olivia Carr, Raheenarran, two shillings, at Kilmoganny."),
"ev-news-kennington-william-1937-no-lights": ("Billy Kennington and the unlighted bicycle, June 1937", "'There was a big batch of summonses for cycling without lights.' Wm. Kennington, Piltown, was one of them, at two or three shillings each."),
"ev-news-kennington-moses-1937-no-light": ("Moses Kennington and the unlighted bicycle, December 1937", "Like many of his neighbours, Moses was caught without a light: two shillings, and one more for the reflector."),
"ev-news-kennington-1942-no-lights": ("James and Billy Kennington out without lights, October 1942", "Two shillings each. They are listed side by side, both of Ballyglassoon."),
"ev-news-kennington-violet-1939-death": ("Violet Kennington: Munster Express, 31 March 1939", "Her family at The Avenue: James (father), Moses and Percy (brothers), Margaret and Jenny (sisters)."),
}
seen = set()
for m in evidence:
    if m["id"] in CAP: m["title"], m["desc"] = CAP[m["id"]]; seen.add(m["id"])
assert seen == set(CAP), set(CAP) - seen
for i in ("I262552053461", "I262552053539"): P[i]["sex"] = "M"      # Jimmy and William were entered without one
json.dump(tree, open(ROOT + "tree.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(research, open(ROOT + "research.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
json.dump(evidence, open(ROOT + "evidence.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(len(BIO), "entries written")
