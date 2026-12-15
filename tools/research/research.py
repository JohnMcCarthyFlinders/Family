import json
NA = "https://nationalarchives.ie/collections/search-the-census/view-pdf/?doc="
def rec(label, doc): return {"label": label, "url": NA + doc}
R = {}
def add(pid, bio, records=None, checks=None):
    R[pid] = {"bio": bio.strip(), "records": records or [], "checks": checks or []}

# ---- McCarthy / Fitzgerald (Limerick) ----
add("I262552053966", """
Thomas Patrick McCarthy was born in Kilfinane, Co. Limerick, on 20 October 1867 and baptised the next day. He was the son of John McCarthy, who died in Kilfinane in 1887, and his wife Kate.

In February 1896 he married Norah Fitzgerald of Ardpatrick. On census night 1901 he was a merchant in Kilfinane Town, heading a busy household: his wife Norah, his widowed mother Kate, four small children, a nurse, a general servant and two young clerks. Thomas, Norah and Kate all said they spoke Irish and English, and all three were listed as merchants. The clerks and servants suggest a sizeable shop.

By 1911 the family had moved to Mortlestown in Ardpatrick, Norah's home parish, where Thomas called himself a "farmer and shop keeper". The return says he and Norah had been married 15 years and had had 11 children, of whom 7 were living. Thomas died in Kilfinane on 9 October 1913, aged 45, leaving Norah with a young family; their youngest child, Mary, was not yet two.
""", [rec("1901 census return, Kilfinane Town (Form A)", "nai000986463"),
      rec("1911 census return, Mortlestown (Form A, p.1)", "nai002734412"),
      rec("1911 census return, Mortlestown (Form A, p.2)", "nai002734413")],
 [])

add("I262552335782", """
Norah (Nora) Fitzgerald was born on 31 October 1872 near Kilmallock, Co. Limerick, the daughter of Maurice Fitzgerald, a farmer at Mortlestown in Ardpatrick, and Kate Byrane (or Byrne) of Kilworth, Co. Cork. She married Thomas Patrick McCarthy of Kilfinane in February 1896.

In 1901 she was 28 and working alongside her husband as a merchant in Kilfinane, an Irish and English speaker. By 1911 she had borne 11 children, 7 of them still living. Three of her children, Mary, Maurice and Thomas, are recorded in the tree as dying in 1903, and two later sons were again named Maurice and Tom. In 1911 the family was living at Mortlestown, Norah's father's townland.

Widowed in 1913 with at least seven children, the youngest a baby, Norah later moved to Dublin, where she died on 29 March 1945.
""", [rec("1901 census return, Kilfinane Town (Form A)", "nai000986463"),
      rec("1911 census return, Mortlestown (Form A, p.1)", "nai002734412")],
 [])

add("I262552053082", """
Robert Gerald McCarthy was born at Kilfinane, Co. Limerick, on 13 February 1909, the son of Thomas Patrick McCarthy, a shopkeeper and farmer, and Norah Fitzgerald. He appears as "Robert, 2" in the family's 1911 census return at Mortlestown, Ardpatrick, alongside his parents, his sister Kathleen, his brothers Tom and Patrick, the baby Nora and a grandmother.

His father died when Robert was four. He married Catherine Kickham, a Youghal-born woman whose family had moved to Enniscorthy, and their son Rory was born in Cork in 1944. Robert died at Clonmel, Co. Tipperary, on 1 May 1967, aged 58.
""", [rec("1911 census return, Mortlestown (Form A, p.1)", "nai002734412")])

add("I262552336254", """
John McCarthy was born in Kilfinane around 1826 and died there on 4 September 1887. He was the father of Thomas Patrick McCarthy, born in 1867. By 1901 his widow Kate was living with Thomas and working in the family business in Kilfinane Town. The family's trade as merchants in the town may well go back to John's time, but no record in the tree yet shows his occupation.
""", [], ["The tree records his birth year (1826) without a source; a Kilfinane parish entry would confirm it."])

for kid in ("I262552335905",):
    add(kid, """
Kate McCarthy was the widow of John McCarthy of Kilfinane, who died in 1887, and the mother of Thomas Patrick McCarthy. In the 1901 census she was 55, living with Thomas's family in Kilfinane Town and described, like Thomas and Norah, as a merchant. She could read and write and spoke Irish and English. Her own maiden name is not yet known.
""", [rec("1901 census return, Kilfinane Town (Form A)", "nai000986463")],
     ["The 1911 return at Mortlestown includes a \"Kate McCarthy, 64, mother-in-law\". The tree treats her as Norah's mother, Kate Fitzgerald née Byrane, entered under the household surname, which fits the relationship given. She could instead be this Kate, Thomas's mother, with the relationship mis-entered. Her age (55 in 1901, 64 in 1911) fits either woman."])

add("I262552326856", """
Maurice Fitzgerald was a farmer at Mortlestown in Ardpatrick, Co. Limerick, born about 1840–41. He married Kate Byrane of Kilworth, Co. Cork, at Mallow on 23 February 1870, and their daughter Norah was born in 1872. Maurice died at Ardpatrick on 7 May 1895, the year before Norah married Thomas McCarthy. By 1911 Norah and her own family were living in Mortlestown.
""", [], [])

add("I262552326857", """
Kate Byrane (also written Byrne) was born at Kilworth, Co. Cork, about 1847, a daughter of Eugene Byrne of Kilworth. She married Maurice Fitzgerald of Ardpatrick at Mallow in 1870 and was widowed in 1895. The 1911 census return for her daughter Norah's household at Mortlestown includes a 64-year-old widowed "mother-in-law" named Kate, which the tree takes to be her. She died at Ardpatrick on 5 August 1924.
""", [rec("1911 census return, Mortlestown (Form A, p.1)", "nai002734412")],
 ["In that return the woman is entered under the surname McCarthy, so it is worth checking the original form to be sure she is Kate Fitzgerald and not Thomas's mother."])

# ---- Kickham / Ahern ----
add("I262552054140", """
Patrick Joseph Kickham was born at Castlejohn, Co. Tipperary, on 29 April 1878, one of at least nine children of John Kickham, a slate maker, and Mary Walsh. In 1901 his parents, brother Michael and sister Mary were still at Castlejohn, where the men were slate makers. That was most likely at the slate quarries around Ahenny and Carrick-on-Suir.

By April 1911 Patrick was a bookkeeper living over his father-in-law Michael Ahern's shop on Market Quay, Youghal. He had married Ahern's daughter Bridget within the previous year. Their first child, Catherine, was born in Youghal that August, followed by Rosemary (1913), Ellen (1914) and John Laurence (1915).

The family later moved to Enniscorthy, Co. Wexford, where Patrick's mother died in 1917 and his wife in 1940. Patrick died at Enniscorthy on 30 April 1950. The tree notes a probate grant in London in January 1950, which suggests he left property or money in England.
""", [rec("1911 census return, Market Quay, Youghal (Form A)", "nai002036091"),
      rec("1901 census return, Castlejohn (parents' household)", "nai003890924")],
 ["The tree gives the London probate date (23 Jan 1950) as earlier than his death (30 Apr 1950). One of the two dates needs checking against the probate calendar."])

add("I262552054143", """
Brigid (Bridget) Josephine Ahern was born in Co. Cork about 1883, the daughter of Michael Ahern, a Youghal shopkeeper. In 1911 she was 28, living in her widowed father's house on Market Quay with her new husband, Patrick Kickham. The return says they had been married less than a year. The household also had a shop assistant, a barmaid and a domestic servant, so her father's business probably included a bar. Brigid and Patrick both gave their language as Irish and English.

Her daughter Catherine was born in Youghal in August 1911, and three more children followed by 1915. The family settled in Enniscorthy, where Brigid died on 20 May 1940.
""", [rec("1911 census return, Market Quay, Youghal (Form A)", "nai002036091")],
 ["Her parents' line rests on a family-tree source only. The 1911 return confirms her father as Michael Ahern, 74, widower, born in Co. Cork."])

add("I262553312930", """
Michael Ahern was a shopkeeper on Market Quay, Youghal. In the 1911 census he was a 74-year-old widower, born in Co. Cork, reading and writing and speaking Irish and English. His daughter Bridget and her new husband Patrick Kickham were living with him, along with a shop assistant, a barmaid and a domestic servant. His wife's name is not yet in the tree.
""", [rec("1911 census return, Market Quay, Youghal (Form A)", "nai002036091")])

add("I262552579584", """
John Kickham was born at Coolgeric, Co. Tipperary, in 1838 or 1839. He married Mary Walsh at Ballyneale on 24 September 1866, and they had at least nine children, including twins Thomas and James in 1867 and Patrick Joseph in 1878.

In 1901 the family lived at Castlejohn in the Newtown district of south Tipperary. John, 63, and his son Michael were slate makers, and his daughter Mary kept house. John and his wife both spoke Irish and English, while their grown children were recorded as English-speaking only, a pattern typical of the period. John died at Carrick-on-Suir on 8 December 1907.
""", [rec("1901 census return, Castlejohn (Form A)", "nai003890924")])

add("I262552579585", """
Mary Walsh married John Kickham at Ballyneale, Co. Tipperary, in September 1866 and raised at least nine children. In 1901 she was 58, living at Castlejohn with her husband, a slate maker; she could read and write and spoke Irish and English. After John's death in 1907 she seems to have moved with her son Patrick's family, since she died at Lymington, Enniscorthy, Co. Wexford, on 18 October 1917.
""", [rec("1901 census return, Castlejohn (Form A)", "nai003890924")],
 ["The 1901 census gives her birthplace as Co. Kilkenny, while the tree has Mullennaglogh, Co. Tipperary. The two are close to the county boundary, but one of them is wrong."])

add("I262552053080", """
Catherine Mary Kickham was born at Market Quay, Youghal, Co. Cork, on 11 July 1911, three months after the census found her parents, Patrick Kickham and Bridget Ahern, living above her grandfather Michael Ahern's shop on Market Quay. She grew up in Enniscorthy, Co. Wexford, with her younger sisters Rosemary and Ellen and brother John.

Her father, then a book-keeper, registered the birth a month later. On 2 September 1941, living at Abbey House, Enniscorthy, she married Robert G. McCarthy, a bank clerk of Turner's Cross, Cork, in the Catholic church of St Mary at Cahir, Co. Tipperary; her sister Rosemary was a witness. Their son Rory was born in Cork in 1944. She later lived at Foxrock, Dublin, and died at Leeson Park, Dublin, on 12 June 2001, aged 89.
""", [], ["Her birth and death details rest on a family-tree source. A civil birth registration from Youghal in 1911 would confirm them."])

# ---- Kennington / Gamble / Lyndon ----
add("I262552727415", """
James Kennington was born at Piltown, Co. Kilkenny, on 20 March 1873, a son of Moses Kennington and Jane Gamble of Ballyglassoon, Fiddown. The family was Church of Ireland. His mother died when he was ten, and in 1901 James, 27, was farming with his widowed father at Ballyglassoon, with two farm servants.

About 1906 he married Margaret (Maggie) Kennington of the neighbouring townland of Corloughan, his first cousin: James's father Moses and Maggie's father Ralph were brothers, sons of Moses Kennington and his wife Rose. Marriages between cousins were not unusual in small rural Church of Ireland communities, where the circle of suitable neighbours was narrow. In 1911 James and Maggie were at Ballyglassoon with their son Moses, 4, and an elderly relative, Richard Power. Maggie had by then had two children, one of whom had died. Their son Richard Percival ("Percy") was born the following year. Maggie died in 1930, and James lived on at Ballyglassoon until his death on 25 July 1961, aged 88.

The tree gives him the nickname "The Ripper". No record yet explains where it came from.
""", [rec("1911 census return, Ballyglassoon (Form A, p.1)", "nai002627195"),
      rec("1901 census return, Ballyglassoon (father's household)", "nai000918173")],
 [])

add("I262552727468", """
Margaret (Maggie) Kennington was born at Corloughan, Fiddown, Co. Kilkenny, in March 1877, one of eleven children of Ralph Kennington, a farmer, and Margaret Lyndon. In 1901 she was living at home in Corloughan with her parents and siblings Lizzie, James, Ellie and Ralph, and a one-year-old nephew. The census gives Maggie and Ellie the same age, which fits the tree's note that they were twins.

She married her first cousin James Kennington of Ballyglassoon about 1906; their fathers, Ralph and Moses, were brothers. The 1911 return records that she had borne two children, one of whom was living: Moses, then four. A second surviving son, Percy, was born in 1912. Maggie died at Ballyglassoon on 2 May 1930.
""", [rec("1901 census return, Corloughan (Form A)", "nai000918214"),
      rec("1911 census return, Ballyglassoon (Form A, p.1)", "nai002627195")])

add("I262553184620", """
Moses Kennington, a Church of Ireland farmer at Ballyglassoon, Fiddown, Co. Kilkenny, was born about 1829–32. He married Jane Gamble of Cullenagh, Kilmeaden, Co. Waterford, on 1 October 1862, and they had at least seven children, including James (born 1873). Jane died in 1884. In 1901 Moses, then 72 and a widower, was still farming at Ballyglassoon with his son James and two farm servants. He died on 12 September 1906.
""", [rec("1901 census return, Ballyglassoon (Form A)", "nai000918173")])

add("I262553185316", """
Jane Gamble was born at Cullinagh (Cullenagh), Kilmeaden, Co. Waterford, on 19 May 1845, the seventh of the twelve children of Richard Gamble and Catherine Acheson. She married Moses Kennington of Fiddown, Co. Kilkenny, on 1 October 1862 and bore at least seven children before her death at Cullenagh on 19 February 1884, aged 38.
""", [], [
 "Her birth date was corrected on 15 December 2026. The tree had 13 January 1845; her father's own list of his children, written in the family bible in 1889, gives 19 May 1845, and her civil death entry of 1884 gives her age as 38, which fits May and not January.",
 "Her death register has not been read. Waterford district, 1884, Jane Kennington, aged 38: irishgenealogy.ie record cide-6298106, register page files/civil/deaths_returns/deaths_1884/06333/4816265.pdf. It should name the informant and the cause.",
])

add("I262557081310", """
Ralph Kennington was born at Corloughan, Fiddown, Co. Kilkenny, between 1837 and 1839. He married Margaret Lyndon at Fiddown on 29 March 1860 and farmed at Corloughan, where they raised eleven children. On census night 1901 he was 62, with Margaret and five grown children still at home. The family was Church of Ireland. Ralph died on 23 September 1905, six months after Margaret.
""", [rec("1901 census return, Corloughan (Form A)", "nai000918214")])

add("I262557103916", """
Margaret Lyndon married Ralph Kennington at Fiddown, Co. Kilkenny, on 29 March 1860 and had eleven children over twenty years, including twins Maggie and Ellie in 1877. In 1901 she was 60, the farmer's wife at Corloughan, and could read and write. She died on 17 March 1905.
""", [rec("1901 census return, Corloughan (Form A)", "nai000918214")])

add("I262557103200", """
Richard Gamble was born at Cullinagh House, Kilmeaden, Co. Waterford, on 17 June 1812, and married Catherine Acheson at Comeragh in January 1834. They farmed at Cullenagh for more than sixty years, raising children including Anne (1835), Sarah (1836), Jane (1845), John (1853) and Richard (about 1861).

In the 1901 census he was 88, a widower, described as "farmer and householder", living with his unmarried son Richard. Other Gamble households, headed by William and George, lived on either side. Unusually for a Church of Ireland farmer, he gave his language as Irish and English. He died at Cullenagh on 31 March 1907, aged 94.

**His own account of the family.** In May and November 1889, and again after his wife died in 1896, Richard Gamble wrote in the family bible at Cullinagh Cottage. The bible itself has not been found, but the entries were transcribed in 1936 and the transcription was shared on Ancestry in 2019. It is the best record the family has, and almost everything now known about the Gambles above him comes from it.

He names his parents (George Gamble and Anne Power), his baptism at Kilmeaden church on 17 June 1812 by the Rev. Henry Archdale, his marriage on 28 January 1834 to "Catherine, second daughter of Robert Acheson of Comragh", and all twelve of their children with their birth dates. He also sets out the land: his eldest son George had the forty plantation acres he had given him, he had bought five and a half acres for himself and Catherine, and later "Dillon field" of an acre and a quarter for seventy pounds, "both places for ever rent free". His son Robert, he wrote, "was a large merchant tailor in Dublin and doing a flourishing business when he died of heart disease", and was buried at Mount Jerome.

Last, he gives the male line: he was the only son of George, who was the eldest son of Richard, the eldest son of Richard, the only son of Thomas, the eldest son of Richard, the eldest son of Thomas of Cullinagh, "having got a lease of Cullinagh from John Otterington, dated 1695, and that forever". Thomas left the townland between his sons Richard and William, and from William came the Thomas and Stephen of Richard's own day.
""", [rec("1901 census return, Cullenagh (Form A)", "nai001229920")],
 [
 "The 1695 lease checks out independently. The Landed Estates database (NUI Galway, estate 3429) records that 'the 1695 original lease was between John Otterington and Thomas Gamble', and that a Stephen Gamble offered his interest for sale in the Encumbered Estates Court in 1855 and in the Landed Estates Court in 1864, which matches the second branch the bible describes. The statement is also internally consistent: the 'great great grandfather Thomas' who divided the land is exactly the Thomas four steps up the pedigree.",
 "The five generations above George were added as tentative. They rest on one family statement, written in 1889 and copied in 1936, with no register, deed or will yet joining any of them to the next. The Registry of Deeds name index (irishdeedsindex.net) for Gambles in the barony of Middlethird, and the 1695 lease itself, are the way to test it.",
 "His 1907 will-calendar entry is indexed but not read. Ancestry's index of the National Archives calendars gives only: Richard Gamble, died 31 Mar 1907, Waterford, primary beneficiary Richard Gamble. The calendar page, with the value of the effects and the executor's description, needs willcalendars.nationalarchives.ie, which is not reachable at present.",
 "Griffith's Valuation for Cullenagh, Kilmeaden (printed 1850) lists the occupier as Mrs Margaret Gamble, holding from the Doneraile estate at a valuation of \u00a311 15s (landedestates.ie property 4298). Richard was 38 and married in 1850, so either he was not yet the tenant of record or Margaret held a different part of the townland. Worth settling from the Valuation Office cancelled books.",
 "The 1936 transcription also copies four Wilson baptisms from the Kilmeaden church register (1683-1695) and the 1705 Waterford tomb inscription of Captain Henry Nicoll of Penrose, Cornwall. Neither has any known connection to the Gambles; they were probably copied because they stood on the same bible page.",
 ])

add("I262557103201", """
Catherine Acheson was born at Comeragh, Co. Waterford, on 19 September 1817, the second daughter of Robert Acheson and Sarah Gaines. She married Richard Gamble on 28 January 1834, aged 16, and spent her married life at Cullenagh, Kilmeaden, where she bore twelve children over twenty-six years, the last a pair of twins when she was forty-two. She died at Cullinagh on 3 June 1896, aged 78.

Her husband wrote in the family bible: "My dearly beloved wife Catherine, daughter of Robert Acheson of Comragh died on June 3, 1896, at 11 A.M., aged seventy-eight years. We were married sixty-two and a half years and lived a very happy life. Reared a large and respectable family. She was as good and charitable a woman as ever lived. She left me broken-hearted. She is buried in our tomb in Kilmeaden graveyard where when I die I hope to be with her."
""", [], [
 "Both her birth date and her age at death come from her husband's bible entries, and her civil death entry of 1896 agrees on the age (Waterford district, aged 78: irishgenealogy.ie cide-4110857, register page files/civil/deaths_returns/deaths_1896/05897/4673041.pdf, not yet read).",
 "Her parents are now probable rather than tentative: the bible names her father twice, and AncestryDNA matches descend from five of Robert Acheson's other children as well as from her. Sarah Gaines is probable by inference only, as Robert's wife throughout the marriage; no record names Catherine's mother.",
 "The tomb of Richard and Catherine Gamble at Kilmeaden church is photographed in the Ancestry gallery (a colour photograph of September 1979), but the inscription is covered in lichen and unreadable, and a living person stands in the picture, so it cannot go on the site. A fresh photograph of that tomb would be worth having.",
])

# ---- Carr / Daniel ----
add("I262552053402", """
William Warren Carr was born at Lisbigney, near Ballinakill in Queen's County (Laois), about 1857. He married Sarah Daniel at Callan, Co. Kilkenny, in December 1891, and they settled at Raheenarran in the Boolyglass district of west Kilkenny, near Kilmoganny.

The 1901 census finds William, then 41, with Sarah and six children under eight, the youngest a newborn. His occupation was transcribed as "farmer servant". By 1911 he was a farmer, recorded as 53, and Sarah stated they had had ten children in 19 years of marriage, seven of them living. The family was Church of Ireland, though the 1901 form says "Church of England". William died at Carrick-on-Suir in September 1922.
""", [rec("1911 census return, Raheenarran (Form A, p.1)", "nai002626910"),
      rec("1901 census return, Raheenarran (Form A)", "nai000918090")],
 ["His age is 41 in 1901 but 53 in 1911, so his real birth year could be anywhere from about 1857 to 1860.",
  "James (b. 1893) and Herbert (b. 1900) are with the family in 1901 but not in 1911. Herbert may be among the three children who had died; James, at 17, may simply have left home."])

add("I262552053123", """
Sarah Daniel was born at Whitechurch, Co. Kilkenny, on 10 March 1865, a daughter of James Daniel. She married William Warren Carr at Callan in December 1891. Over the next fifteen years she had ten children, of whom seven were living in 1911; the youngest, Olivia, was born in 1907. In 1901 a twelve-year-old Elizabeth Daniel, probably a niece, was staying with the family. Sarah died at Thomastown in June 1931.
""", [rec("1911 census return, Raheenarran (Form A, p.1)", "nai002626910"),
      rec("1901 census return, Raheenarran (Form A)", "nai000918090")])

add("I262552053008", """
Olivia Carr was born in 1907, the youngest child of William Warren Carr and Sarah Daniel. She appears as a four-year-old "scholar" in the family's 1911 return at Raheenarran, Co. Kilkenny, with her brothers Albert, Cecil, Arthur and William and her sister Helena. In September 1935 she married Richard Percival (Percy) Kennington of Ballyglassoon, Fiddown. They lived at Piltown and had three children, including Margaret, born in 1940. Olivia died on 8 July 1970 and is buried at Piltown.
""", [rec("1911 census return, Raheenarran (Form A, p.1)", "nai002626910")])

add("I262552053010", """
Richard Percival ("Percy") Kennington was born in Co. Kilkenny in 1912, the second son of James and Maggie Kennington of Ballyglassoon, Fiddown. He was born the year after the 1911 census recorded the family with one surviving child, Moses. He married Olivia Carr of Raheenarran in 1935, and they had six children: James (Jimmy), Margaret, William, Albert (Al), Bobby and Sara. Percy died on 8 October 1993 and is buried at Piltown, Co. Kilkenny.
""", [], [])

json.dump(R, open("/home/claude/family/data/research.json", "w"), ensure_ascii=False, indent=1)
print(len(R), "entries")

# ===================== Early Kenningtons =====================
VENN = {"label": "Alumni Cantabrigienses (Venn), vol. 3: Kennington entries", "url": "https://archive.org/stream/p1alumnicantabri03univuoft/p1alumnicantabri03univuoft_djvu.txt"}
KILG = {"label": "Church of Ireland: Kilgarvan parish registers and clergy list", "url": "https://www.churchofireland.org/cmsfiles/pdf/AboutUs/library/AngRecord/Kilgarvan_ARP.pdf"}
FF = {"label": "F. Fitzsimons & R. Somerville-Woodward, Report on the Kennington Family, for Tony Kennington (Sept. 2005), family copy"}
TK = {"label": "Tony Kennington, 'The First Irish Kenningtons' (2025), family copy"}
LESLIE = {"label": "J.B. Leslie, Ardfert & Aghadoe Clergy and Parishes (Dublin, 1940), as cited in the 2005 report"}
TONY = {"label": "Kennington Family forum thread (Tony Kennington, 1999)", "url": "https://www.genealogy.com/forum/surnames/topics/kennington/30/"}
PILT = {"label": "Kennington Family forum thread (Piltown Kenningtons, 2001)", "url": "https://www.genealogy.com/forum/surnames/topics/kennington/113/"}
XO = {"label": "IrelandXO: Rev. Josias Kennington", "url": "https://irelandxo.com/node/481546"}
NAME = {"label": "Geneanet: origin of the surname Kennington", "url": "https://en.geneanet.org/surnames/KENNINGTON"}
LINE = ("This early line rests partly on other members' trees. Details confirmed by a printed register, a clergy list or a "
        "professional researcher's report are named in the text; treat everything else as a working reconstruction.")
LINK = ("Ralph (born about 1690) is the earliest ancestor proved by record. In 2025 Tony Kennington wrote that Ralph was the son of "
        "Josias, of John Kennington of Castlemaine, or of Thomas Kennington of Faranagatt, and the tree follows the Josias option. "
        "The Lincolnshire and Kerry generations above Ralph are therefore probable, not proven.")

def addk(pid, bio, records=None, checks=None, refs=None):
    add(pid, bio, records, checks or [])
    R[pid]["refs"] = refs or []

addk("I262558359190", """
John Kennington is the earliest Kennington in the tree. He is placed in Lincolnshire with a birth around 1480 and a death around 1515, but both dates are estimates and no record is attached to him. He appears as the father of the John Kennington of Scartho who died in 1561.

The surname is English and comes from a place, and its heartland is Lincolnshire and East Yorkshire. It may come from one of the southern places called Kennington, in Surrey, Kent or Oxfordshire, or from Kennington Farm at Willoughton in Lincolnshire, close to where this family is later found. In the late 19th century the name was still most common around Grimsby, Clee and Hull, the same Humber country the tree's early Kenningtons lived in.
""", [], [LINE, "Nothing documents this generation. The dates look like round-number estimates worked back from his son."], [NAME])

addk("I262558358623", """
John Kennington of Scartho, near Grimsby, is said to have been born around 1500 and to have died at Scartho in 1561. The tree cites an extracted probate record for his death, which suggests he left a will or administration, and a burial at Riby, a few miles west.

Scartho's church of St Giles still keeps its 11th-century Saxo-Norman tower. John would have known it through the upheavals of the Reformation. He was in his thirties when the monasteries were dissolved, and his son Robert was born in the 1540s, the decade when English replaced Latin in the church services.
""", [], [LINE,
     "The tree gives John two wives: 'Rhonda Elvira Kennington', married in 1518 and again in 1542, and Margaerie (Margerey), married about 1542. 'Rhonda Elvira' is not a name found in Tudor Lincolnshire and has probably come from a garbled index entry. Margaerie, Robert's mother, is the better-supported wife.",
     "Wills proved at Lincoln are indexed, and a copy of John's 1561 probate would confirm his family."], [])

addk("I262558358624", """
Margaerie, also written Margerey or Margret, was the wife of John Kennington of Scartho and the mother of Robert (born 1543) and Margaret (born 1545). Her maiden name is unknown. The tree's dates for her are estimates and contradict each other: it gives two birth years and two marriage dates.
""", [], [LINE], [])

addk("I262558357835", """
Robert Kennington was born at Scartho, near Grimsby, around 1543, the son of John and Margaerie. On 14 June 1568 he married Beterice (Beatrice) Dickinson in St Giles' church, Scartho. The tree lists children baptised at Scartho through the 1570s, including Francis (who died in infancy), Katherine, Margery, Isabell and Peter. It also lists a George and an unnamed baby who were born and died at Saltfleetby, on the Lincolnshire coast, in the early 1580s.

His son William went to Trinity College, Cambridge, around 1591 and became vicar of Bonby. That suggests the family had enough means to educate a son for the church. Robert is said to have died in 1634, aged about 91.
""", [], [LINE,
     "William, given in the tree as Robert's eldest son, is dated 1565, three years before Robert's 1568 marriage. Either William's birth date is wrong or he was born of an earlier marriage.",
     "A death at 91 in 1634 is possible but unusual, and it may belong to a younger Robert Kennington."], [])

addk("I262558358035", """
Beterice (Beatrice) Dickinson, also written Dickson, married Robert Kennington at Scartho on 14 June 1568. The tree says she was born at Bonby around 1547 and died there on 6 November 1603. Her son William was vicar of Bonby from 1595, so she may have spent her last years in his parish.
""", [], [LINE], [])

addk("I262558357702", """
William Kennington is the best-documented of the early Kenningtons. According to the Cambridge university register, Venn's Alumni Cantabrigienses, he matriculated around 1591 as a sizar at Trinity College, Cambridge. A sizar was a poorer student who paid reduced fees and did college work in return. William took his BA in 1594–5 and was ordained deacon and priest at Peterborough on the same day, 14 May 1595. He was vicar of Bonby in north Lincolnshire from 1595 until 1649, and his will was proved at Lincoln in 1649.

Bonby's church of St Andrew began as a small cell of the Norman abbey of St Fromond. William married Jane Longe at Thornton Curtis on 24 March 1593, and their children Robert (1594), Frances, Joseph and Alice followed. After Jane died in 1614 he married Ann Smith at South Kelsey that October, and the tree records a third marriage, to Sarah Pattison, in 1633.

His 54 years at Bonby ran through the reigns of Elizabeth I, James I and Charles I and ended in the year Charles I was executed. Family research identifies him as the grandfather of the Rev. Thomas Kennington who took the name to Ireland, and Thomas followed him to Trinity College.
""", [VENN], [LINE,
     "The tree's birth date of 4 March 1565 would make William about 26 when he went to Cambridge. That is old for the time but not impossible, and he may have been born a few years later."], [TK])

addk("I262558357943", """
Jane Longe, also recorded as Jane Maltby, married William Kennington, later vicar of Bonby, at Thornton Curtis on 24 March 1593. She raised their children at Bonby: Robert (1594), Frances (1596), Joseph (1601, died 1614) and Alice (1603). She died at Bonby on 19 April 1614.
""", [VENN], [LINE], [])

addk("I262558356808", """
Robert Kennington, the eldest son of the Rev. William Kennington, was baptised at Thornton Curtis on 10 January 1594. He married Helen (Elizabeth) Hay. Tony Kennington's research has the family moving in 1628–29 to Wrawby, four miles from his father's parish at Bonby, and his sons Matthew and John later raised families there. His eldest son Thomas, baptised at Thornton Curtis on 17 February 1623, took the family to Ireland.

Robert lived through the Civil War in north Lincolnshire, which changed hands several times between 1642 and 1644. He is said to have died in 1662, the year of the Act of Uniformity.
""", [], [LINE,
     "Tony Kennington counts three sons and two daughters for Robert, while the tree has fourteen children, several of them with '(Hay)' in their names. The tree's family has been merged from more than one source and probably mixes two couples. Thomas's baptism in 1623 at Thornton Curtis is the best-supported entry."], [TK])

addk("I262558356809", """
Helen (Elizabeth) Hay was born at Broughton, near Brigg, around 1595 and married Robert Kennington. The tree gives two marriage dates, 1618 at Barnetby-le-Wold and 1622 at Bonby, and says she died at Wrawby in December 1662. Her best-documented child is Thomas (baptised 1623). Many of the fourteen children the tree lists for her are probably duplicates or belong to another family.
""", [], [LINE], [TK])

addk("I262558356274", """
Thomas Kennington was baptised at Thornton Curtis, Lincolnshire, on 17 February 1623, the eldest son of Robert Kennington and grandson of the Rev. William Kennington of Bonby. He was the first of the family in Ireland.

Like his grandfather, he went to Trinity College, Cambridge, matriculating as a sizar in 1637 at the age of fourteen. He was ordained deacon at Carlisle on 23 September 1638 and priest there on 10 March 1639. From 18 October 1639 he was curate of All Saints, Great Ayton, in North Yorkshire, where he signed the bishops' transcripts and where his daughter Hanna was baptised on 19 April 1640.

By the mid-1640s he was minister of Easington in Holderness. He sided with Parliament in the Civil War. In 1645 he was driven from his living by the royalist Earl of Newcastle, and in April that year his parishioners petitioned the Committee for Compounding to restore him at £60 a year. They seem to have succeeded, because in 1648 he was named in the will of John Overton of Easington, and his son Josias was born there about that year. The 2005 report calls him "certainly a Puritan". Like many ministers who had served under the Commonwealth, he probably lost his living after the Restoration in 1660. Tony Kennington suggests that the Thomas and Anne Kennington who baptised a son John at Wrawby on 29 December 1663 were this Thomas and his wife, back in his home village before leaving for Ireland.

He was in County Kerry by 1668, when Lieutenant Arthur Carter of Kilbonane and Listry left "Mr Kennington", the minister of Kilbonane, a young heifer in his will. In a 1667 report, Sir William Petty said there was only one minister in all the baronies around Kenmare, without churchwardens or service books and "ready to perish for want of maintenance"; Tony Kennington believes this was Thomas. Petty was then founding his English Protestant settlement and ironworks at Kenmare, and Thomas served as vicar of Knockane and Kilgarvan and rector of Kenmare. He died in 1673, aged about fifty.
""", [VENN, KILG], [LINE], [FF, TK, LESLIE])

addk("I262558356276", """
Hanna Kennington, daughter of the Rev. Thomas Kennington, was baptised on 19 April 1640 at Great Ayton in North Yorkshire, where her father was then curate. Nothing more is known of her.
""", [], [LINE], [TK, FF])

addk("I262558356275", """
Ann (Anne), surname unknown, is recorded as the wife of the Rev. Thomas Kennington, married in East Yorkshire before 1648. She was the mother of Josias, born at Easington about 1648, and probably of Hanna, born in 1640. A Thomas and Anne Kennington baptised a son John at Wrawby, Lincolnshire, on 29 December 1663, and Tony Kennington believes they were this couple. The tree also gives Thomas a wife Katherine Bayes, which conflicts with Anne still being alive in 1663.
""", [], [LINE], [TK])

addk("I262558356155", """
Josias Kennington was born about 1648–49 at Easington in Holderness, East Yorkshire, where his father Thomas was minister. Thomas taught him himself, and he followed his father to Kerry. On 5 February 1669 he entered Trinity College Dublin. He took his BA at Easter 1673, the year his father died, and his MA in the spring of 1687.

His Kerry career is well recorded in Canon Leslie's clergy lists and in Kerry papers:
- On 7 May 1678 the Crown presented him as vicar of Knockane, one of his father's parishes.
- On 15 July 1682 he was presented as rector of Kilcrohane, Templenoe and Kenmare.
- On 29 May 1694 he was appointed to Kilcolman (alias Killaha), Kilgarrylander, Killorglin and neighbouring parishes around Milltown and Castlemaine.
- From 1700 he was vicar of Kilgarvan again.

He was also a magistrate. In June 1714 the High Sheriff, Thomas Crosbie, summoned him with the other Kerry magistrates to Tralee to decide how to enforce the law in their baronies, and he took sworn statements from witnesses who had seen a six-gun privateer off the coast.

He died in 1716 according to Leslie. The tree gives 13 January 1717 at "Kilcoman", which is his parish of Kilcolman. Under the old calendar, January 1716 was written as 1716 but falls in 1717 by modern reckoning, so the two dates probably agree. His son William was born about 1685. A John Kennington of Castlemaine, a seneschal of Trinity College's Kerry estates from 1701 to 1704, and a Thomas Kennington of Faranagatt (1717) may have been his brothers or sons.
""", [KILG], [LINK,
     "A forum post places Josias at St Nicholas Within, Dublin, in the late 1600s, and the tree gives William's birthplace as Dublin. The 2005 report, which drew on Leslie and the Trinity records, found him in Kerry throughout and thought William was probably born in Kerry.",
     "Sources disagree on Kenmare: Leslie (via the 2005 report) has Josias presented to Kenmare in 1682, while the Kilgarvan register summary lists Thomas Palmer there from 1673 to 1700."], [FF, TK, LESLIE, XO])

addk("I262558356156", """
William Kennington, son of the Rev. Josias Kennington, was born about 1685, probably in Kerry. He was taught by a Mr Balee and entered Trinity College Dublin on 10 October 1699, when his father was described as a cleric. He was ordained, and the index of wills for the diocese of Ardfert and Aghadoe records the will of the Rev. William Kennington, curate of Kilmore, in 1721.
""", [], [LINK, "The tree gives his birthplace as Dublin; the 2005 report thought Kerry more likely."], [FF])

addk("I262558352597", """
Ralph Kennington, born about 1690, is the earliest ancestor on this line who is proved by record. He married Frances Norrington in Waterford Cathedral on 17 February 1713, at a time when the Kenningtons were disappearing from Kerry and appearing in Waterford. Their first children were born in Waterford: Jone in October 1714, who died at a month old, Elizabeth on Christmas Day 1715, and a second Jone in 1718.

By 1725, when his son Robert was born, Ralph had settled at Rathkieran (Rathkyran), a parish in the barony of Iverk in south Kilkenny, on the road from Waterford to Carrick-on-Suir. He died there on 10 November 1767, aged about 77, and was buried at Mooncoin. His descendants stayed in Iverk for the next two centuries, at Pollrone, Piltown, Fiddown and Corloughan, all within a few miles.

Who his father was is not known. Tony Kennington thinks he was a son of Josias, of John Kennington of Castlemaine, or of Thomas Kennington of Faranagatt, all of them in Kerry.
""", [], [LINK], [TK, PILT])

addk("I262558352598", """
Frances Norrington married Ralph Kennington in Waterford Cathedral on 17 February 1713. Her first three children were born in Waterford between 1714 and 1718, and her son Robert was born at Rathkieran in south Kilkenny in 1725. Her own family and dates are not yet known.
""", [], [LINE], [TK])

addk("I262558352450", """
Robert Kennington was born around 1725 at Rathkieran in south Kilkenny, the son of Ralph Kennington and Frances Norrington. The 2005 research turned up a record that almost certainly belongs to him. On 2 February 1759, administration of the goods of Robert Kennington, late of Polrone, County Kilkenny, was granted to his widow, Anstace (Anastasia), who was to bring in an inventory by the following August. Polrone (Pollrone) is the parish next to Rathkieran. Administration was usually granted within a year or two of a death, so this fits the tree's death year of 1757.

Robert's lifetime saw Bessborough House built near Piltown, begun in 1744 for the 1st Earl of Bessborough. The Ponsonbys had held the land since the Cromwellian settlement and were the main landlords around Piltown from the early 18th century.
""", [], [LINE, "His wife's name, Anstace, comes from the 1759 administration and is not yet in the tree. His son Moses is dated about 1750."], [FF])

addk("I262557289512", """
Moses Kennington, born about 1750, is the first of four Moses Kenningtons in this line. He married Mary Brownrigg, and their sons Robert, John, Moses, Ralph and Henry were born between about 1783 and 1790. Henry is said to have emigrated and to have died in Massachusetts in 1864. Moses died around 1795, leaving young children.
""", [], [LINE, "Mary Brownrigg's birth year of 1765 would make her about 18 at her first child's birth. That is possible but worth checking."], [])

addk("I262557289513", """
Mary Brownrigg married Moses Kennington and had at least five sons in the 1780s. One of them was Moses (born about 1787), from whom the Corloughan and Ballyglassoon Kenningtons descend. She was widowed around 1795 and is said to have lived until about 1830.
""", [], [LINE], [])

addk("I262553185312", """
Moses Kennington, son of Moses Kennington and Mary Brownrigg, was born in County Kilkenny around 1787. With his wife Rose, who died in 1858, he had Moses (about 1832), Mary (1833) and Ralph (about 1837–39). His two sons settled on neighbouring farms in Fiddown, Moses at Ballyglassoon and Ralph at Corloughan, and in 1906 their children James and Maggie married each other.
""", [], [LINE,
     "The tree gives his death as 6 October 1895, citing the Irish calendar of wills. That would make him 108, so the entry almost certainly belongs to another Moses Kennington, and his real death date is unknown."], [])

addk("I262553185313", """
Rose, surname unknown, was the wife of Moses Kennington and the mother of Moses (about 1832), Mary (1833) and Ralph (about 1837–39). She died on 29 November 1858. Her granddaughters Rosanna and Rosana, born in the 1860s, carried her name.
""", [], [LINE], [])

exec(open('/home/claude/scripts/research_piltown.py').read())
exec(open('/home/claude/scripts/research_kickham.py').read())
exec(open('/home/claude/scripts/research_cromwell.py').read())
exec(open('/home/claude/scripts/research_carr.py').read())
exec(open('/home/claude/scripts/research_ancestors.py').read())
exec(open('/home/claude/scripts/research_mysteries.py').read())
exec(open('/home/claude/scripts/research_gen5.py').read())
exec(open('/home/claude/scripts/research_mortlestown.py').read())
exec(open('/home/claude/scripts/research_album.py').read())
exec(open('/home/claude/scripts/research_revisit.py').read())
exec(open('/home/claude/scripts/research_pics.py').read())

# Possibly-living people (see gedcom2json.redact_living): no biography, records or notes are published.
for _pid in json.load(open("/home/claude/family/data/tree.json")).get("living", []):
    R.pop(_pid, None)
json.dump(R, open("/home/claude/family/data/research.json", "w"), ensure_ascii=False, indent=1)
print(len(R), "entries")
