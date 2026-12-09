# Olivia Carr's great-grandparents: Daniel, Boyle, Carr and Warren (exec'd from research.py, after research_carr.py)
FSA = "https://www.familysearch.org/ark:/61903/1:1:"
def fsa(label, ark): return {"label": label + " (FamilySearch index)", "url": FSA + ark}
def igr(label, rid): return {"label": label + " (irishgenealogy.ie)", "url": "https://www.irishgenealogy.ie/view/?record_id=" + rid}
GVD = {"label": "Griffith's Valuation, Co. Kilkenny (1850): Daniel entries in Fiddown and Kilmaganny parishes (askaboutireland.ie)",
       "url": "https://www.askaboutireland.ie/griffith-valuation/index.xml?action=doNameSearch&Freetext=true&familyname=Daniel&countyname=KILKENNY"}
GVW = {"label": "Griffith's Valuation, Queen's County (1850): William Warren, Curraghacronacon, Abbeyleix (askaboutireland.ie)",
       "url": "https://www.askaboutireland.ie/griffith-valuation/index.xml?action=doNameSearch&Freetext=true&familyname=Warren&firstname=William&countyname=QUEEN%27S"}
M1853 = igr("Civil marriage of James Daniel and Anne Boyle, 14 Nov 1853, Callan district", "cima-3227954")
M1855 = igr("Civil marriage of John Daniel and Mary Anne Welwood, 20 Feb 1855, Callan district", "cima-3249191")
M1858 = igr("Civil marriage of Thomas Daniel and Maria Power, 2 Aug 1858, Callan district", "cima-3277534")
M1863 = igr("Civil marriage of Samuel Daniel and Mary Flynn, 21 Jan 1863, Carrick-on-Suir district", "cima-3321974")
VDA = {"label": "Valerie Daniels, 'Descendants of James Daniel', handwritten notes, Piltown, December 2023 (family copy)"}

JD = "I262553837161"
addk(JD, """
John Daniel farmed at Raheen, in Fiddown parish between Piltown and the Suir, in the first half of the nineteenth century. Family tradition, written down by Valerie Daniels of Piltown, makes him the father of seven sons. He was Church of Ireland, like his descendants, and his sons married in the Protestant churches of Kilmoganny and Fiddown.

**Raheen in 1850.** Griffith's Valuation for Co. Kilkenny, printed in 1850, lists John Daniel and William Daniel as tenants at Raheen under Peter Walsh. A few miles to the north, in Kilmaganny parish, James Daniel and Henry Daniel held land at Raheenarran from the Earl of Bessborough. James is very probably John's son, then in his mid-twenties, and Raheenarran stayed in the family: James died there in 1893, and his daughter Sarah and her husband William Warren Carr farmed there into the twentieth century. William at Raheen may be another son.

**His sons.** Civil registration of Protestant marriages began in 1845, and these registers give the fathers' names. Four marriages of Daniel men in the district name John Daniel as the father:
- James, who married Anne Boyle on 14 November 1853 (Olivia Carr's grandfather);
- Thomas, who married Maria Power at Kilmoganny on 2 August 1858;
- Samuel, who married Mary Flynn at Fiddown on 21 January 1863;
- John, who married Mary Anne Welwood in the Callan district on 20 February 1855.

The register of James's wedding, in Kilmoganny parish church, gives more: James was a farmer living at Raheenarran, his father John Daniel was a farmer, and one of the two witnesses was Abraham Daniel, very probably a younger brother. Fiddown and Kilmoganny are the family's own parishes, so James, Thomas and Samuel are very probably brothers. The John who married at Kilmanagh, further north, is less certain. Abraham (born about 1832), the wedding witness of 1853, makes a fifth.

**Dates.** John's sons were born from about 1824, so he was probably born in the 1790s. He was alive when the Griffith's survey was made. When he died is not known; two John Daniels died in the Carrick-on-Suir registration district in the 1860s, one in 1864 aged 82 and one in 1866 aged 70, and either could be him.
""", [fsa("Marriage of James Daniel, son of John, and Anne Boyle, 14 Nov 1853", "QGV8-YYTL"), M1853,
      fsa("Marriage of Thomas Daniel, son of John, and Maria Power, Kilmoganny, 2 Aug 1858", "QGVD-M41M"), M1858,
      fsa("Marriage of Samuel Daniel, son of John, and Mary Flynn, Fiddown, 21 Jan 1863", "QGVD-5BDY"), M1863,
      fsa("Marriage of John Daniel, son of John, and Mary Anne Welwood, 20 Feb 1855", "QGVD-W1ZF"), M1855,
      igr("Death of John Daniel, Carrick-on-Suir district, 1864, aged 82", "cide-8652359"),
      igr("Death of John Daniel, Carrick-on-Suir district, 1866, aged 70", "cide-8703783")],
 ["Read the two 1860s death registers (1864, aged 82; 1866, aged 70). The townland and informant would show whether either is John of Raheen; a son as informant would settle it.",
  "His wife's name is not known. The baptisms of his sons would be in the Church of Ireland registers of Fiddown or Kilmoganny. Kilmoganny's Church of Ireland baptisms are transcribed on RootsIreland (Kilkenny, Rothe House), which is where the family's copies of the 1854 and 1865 baptisms came from; a search there for Daniel baptisms of the 1820s and 1830s may name John's wife.",
  "Henry Daniel of Raheenarran was the father of Michael Daniel, who married Sarah Richardson at Fiddown in 1860. Henry may be John's brother; nothing yet shows it."],
 [VDA, GVD])

CARR_POL = {"label": "Police Roll of Honour Trust: Sub-Constable Edward Boyle, Leinster Constabulary, died 14 December 1831", "url": "https://policememorial.org.uk/?p=16115"}
CARR_ROLL = {"label": "Police Roll of Honour: Irish constabularies, 1800–1836 (the Carrickshock dead)", "url": "https://policerollofhonour.org.uk/forces/ireland_to_1922/ric/irish_constabularies_roll_1800-1836.htm"}
CARR_WIKI = {"label": "Wikipedia: Carrickshock incident", "url": "https://en.wikipedia.org/wiki/Carrickshock_incident"}
CARR_GY = {"label": "Kilkenny Graveyards blog: Kilmoganny Church of Ireland graveyard (the constabulary plot)", "url": "https://kilkennygraveyards.blogspot.com/2016/10/kilmoganny-church-of-ireland-graveyard.html"}
CARR_OW = {"label": "Gary Owens, 'The Carrickshock Incident, 1831: Social Memory and an Irish cause célèbre', Cultural and Social History 1 (2004), 36–64"}

addk("I262553837179", """
Edward Boyle was a policeman, and he was very probably the Sub-Constable Edward Boyle of the Leinster Constabulary who was killed at Carrickshock, near Hugginstown, on 14 December 1831, when his daughter Anne was about four years old.

**The register.** When Anne married James Daniel in Kilmoganny parish church on 14 November 1853, the register named her father as Edward Boyle and gave his "rank or profession" as policeman. Registers of the time gave a father's occupation whether he was living or dead. Anne was then living in Kilmoganny itself.

**Carrickshock.** In the winter of 1831, at the height of the Tithe War, a party of 38 constables under Chief Constable James Gibbons was escorting a process server, Edmund Butler, who was serving tithe demands on tenants of the Knocktopher union of parishes, which included Kilmoganny. On 14 December a large crowd cornered them in a narrow lane at Carrickshock. Butler, Gibbons and eleven sub-constables were killed or mortally wounded, and three local men also died. Edward Boyle is on every list of the dead constables. Most of the police party were Protestants, as the Boyles were. Tradition holds that the dead constables were buried at Kilmoganny Church of Ireland churchyard, although the plot long pointed out as theirs has been shown to belong to another family.

**Why he is very probably the same man.**
- The name and occupation match, and Carrickshock lies a few miles from Kilmoganny, where his daughter was living in 1853.
- His daughters Anne (born about 1827) and probably Mary (born about 1830) were born before 1831.
- No Edward Boyle appears among the Kilkenny landholders of 1850, or among the constables who joined the force from 1836 onward, as you would expect for a man who died in 1831.

What is still missing is a record that names Sub-Constable Boyle's wife or children.

**His daughters.** A Mary Boyle, also a daughter of Edward Boyle, married Daniel Jaques, son of John Jaques, at Fiddown on 20 April 1858. She was born about 1830 and lived to 1904, so she was probably Anne's younger sister. If Edward was killed in 1831, their mother was left a widow with two small girls, which may be why they grew up in the Kilmoganny area.

The constabulary of 1831 was the County Constabulary, organised by province; it became the Irish Constabulary in 1836 and the Royal Irish Constabulary in 1867.
""", [fsa("Marriage of James Daniel and Anne Boyle; father-in-law Edward Boyle, 14 Nov 1853", "QGV8-YYTL"), M1853,
      fsa("Marriage of Daniel Jaques and Mary Boyle, daughter of Edward, Fiddown, 20 Apr 1858", "FGZ9-8XC"), CARR_POL],
 ["The link between Anne's father and the Carrickshock sub-constable is very probable but not proven. His enlistment entry in the constabulary general register for 1816–35 (The National Archives, Kew, HO 184/1; indexed on Findmypast) would give his age, native county and date of joining. Newspaper reports of the inquest and funerals, or a grant to his widow, could name his family.",
  "Check the Kilmoganny and Knocktopher Church of Ireland burial registers for December 1831.",
  "His wife's name is not known.",
  "Confirm from the register images that Mary Boyle (Mrs Jaques) and Anne Boyle (Mrs Daniel) were sisters."], [CARR_ROLL, CARR_WIKI, CARR_GY, CARR_OW])

R["I262553836810"]["records"] = R["I262553836810"].get("records", []) + [fsa("Marriage, 14 Nov 1853; father Edward Boyle", "QGV8-YYTL"), M1853]
R["I262553836810"]["bio"] += "\n\nThe register of her marriage gives her residence as Kilmoganny and names her father as Edward Boyle, a policeman. He was very probably the Sub-Constable Edward Boyle killed at Carrickshock, a few miles away, in December 1831, when Anne was about four. A Mary Boyle, also Edward's daughter and born about 1830, married Daniel Jaques at Fiddown in 1858 and was probably Anne's younger sister."

R["I262552729491"]["records"] = R["I262552729491"].get("records", []) + [fsa("Marriage, 14 Nov 1853; father John Daniel", "QGV8-YYTL"), M1853]
R["I262552729491"]["refs"] = R["I262552729491"].get("refs", []) + [GVD]
R["I262552729491"]["bio"] += "\n\nThe civil register of his marriage names his father as John Daniel. In Griffith's Valuation (printed 1850), a James Daniel already held land at Raheenarran from the Earl of Bessborough, next to a Henry Daniel. This was very probably James himself: the marriage register of 1853 describes him as a farmer living at Raheenarran, and Raheenarran is where he died. The wedding was by licence, in Kilmoganny parish church, and the witnesses were Abraham Daniel, probably his brother, and a second man whose name looks like Edward Meade."

TD = "I262555174523"
R[TD]["bio"] += "\n\nOn 2 August 1858, at Kilmoganny, Thomas married Maria Power, daughter of George Power. The civil register names Thomas's father as John Daniel."
R[TD]["records"] = R[TD].get("records", []) + [fsa("Marriage, Kilmoganny, 2 Aug 1858", "QGVD-M41M"), M1858]

addk("IPOWERMARIA", """
Maria Power, daughter of George Power, married Thomas Daniel, son of John Daniel, at Kilmoganny on 2 August 1858. Thomas farmed at Blackbog, Kilmoganny, until his death in 1905, and their son Robert married Ellen Kennington in 1919.
""", [fsa("Marriage, Kilmoganny, 2 Aug 1858", "QGVD-M41M"), M1858],
 ["Her birth and death have not been looked for. The link to Robert Daniel of Blackbog (son of Thomas) is through his 1919 marriage record; Robert is not yet in the tree."], [])

addk("IDANSAMUEL", """
Samuel Daniel, son of John Daniel, married Mary Flynn, daughter of John Flynn, at Fiddown on 21 January 1863. The marriage was registered in the Carrick-on-Suir district. Fiddown was the parish of John Daniel of Raheen, so Samuel was very probably one of his seven sons and a brother of James Daniel of Raheenarran.
""", [fsa("Marriage, Fiddown, 21 Jan 1863", "QGVD-5BDY"), M1863],
 ["More than one John Daniel lived in south Kilkenny. The register image (residence and occupation) would confirm that this Samuel belongs to the Raheen family."], [])

addk("IFLYNNMARY", """
Mary Flynn, daughter of John Flynn, married Samuel Daniel at Fiddown on 21 January 1863.
""", [fsa("Marriage, Fiddown, 21 Jan 1863", "QGVD-5BDY"), M1863], [], [])

addk("ICARRHENRYSR", """
Henry Carr is the earliest Carr yet found in William Warren Carr's line. He is named as the father of the groom when his son Henry married Mary Warren at Abbeyleix, Queen's County, on 6 December 1855. The younger Henry was born about 1828, so this Henry was probably born before 1805.

A Henry Carr was a tenant on Main Street, Ballyroan, in the Abbeyleix union, in Griffith's Valuation (1850). That could be either father or son. The family was Protestant: the 1855 marriage was a civil-register marriage, which at that date means it was not a Catholic ceremony.
""", [fsa("Marriage of Henry Carr, son of Henry, and Mary Warren, Abbeyleix, 6 Dec 1855", "QP3Y-9RG8"), IGM],
 ["His wife's name is not known. The Church of Ireland registers of Abbeyleix and Ballinakill would hold the younger Henry's baptism (about 1828); they are not online."], [GV])

addk("IWARRENWILL", """
William Warren is named as the father of the bride when his daughter Mary married Henry Carr at Abbeyleix on 6 December 1855. His grandson William Warren Carr carried his full name.

Griffith's Valuation for Queen's County (1850) lists a William Warren as a tenant of Viscount de Vesci, the Abbeyleix landlord, in the townland of Curraghacronacon, Abbeyleix parish. He in turn let houses there to three sub-tenants. Another William Warren held land at Clondarrig in Clonenagh parish, near Mountrath. The Abbeyleix man is the more likely father, since the marriage took place there.
""", [fsa("Marriage of Henry Carr and Mary Warren, daughter of William Warren, Abbeyleix, 6 Dec 1855", "QP3Y-9RG8"), IGM],
 ["Which of the two William Warrens in Griffith's was Mary's father is a likelihood, not a proof.",
  "His wife's name and his dates are not known."], [GVW])

R["ICARRMARYW"]["bio"] += "\n\nIn 1850 a William Warren held land from Viscount de Vesci at Curraghacronacon, just outside Abbeyleix; he was probably her father."
R["ICARRMARYW"]["refs"] = R["ICARRMARYW"].get("refs", []) + [GVW]
R["ICARRHENRY1828"]["bio"] += "\n\nHis father, also Henry Carr, is named in the 1855 marriage register."

MCERT = {"label": "1853 marriage register entry, Kilmoganny parish church (family copy, from the Ancestry gallery)"}
for k in (JD, "I262553837179", "I262552729491", "I262553836810"):
    R[k]["refs"] = R[k].get("refs", []) + [MCERT]
SD = "I262552053123"
R[SD]["checks"] = R[SD].get("checks", []) + ["The Kilmoganny Church of Ireland baptism transcript (RootsIreland) gives her birth as 4 March 1865, baptised 14 April 1865, at Monteen near Black Bog. The tree's 10 March comes from Valerie Daniels' notes. The civil birth register would decide between them."]

# ---- Henry Daniel, John's probable father, and Henry junior (tithe books, DNA) ----
TITHE = {"label": "Ireland, Tithe Applotment Books: Daniel entries for Rahan (Raheen), Fiddown, 1828, and Raheenarran and Blackbog, Kilmaganny, 1830 (Ancestry index)",
         "url": "https://www.ancestry.com.au/search/collections/1270/?name=_Daniel&name_x=_1&residence=_kilkenny-ireland"}
BOND = fsa("Marriage licence bond, Henry Daniel and Eliza Deacon, Diocese of Ossory, 1832", "WG4M-59MM")
HD96 = igr("Death of Henry Daniel, Carrick-on-Suir district, 1896, aged 86", "cide-4094358")
DNA = {"label": "AncestryDNA ThruLines for John McCarthy, viewed December 2026 (private to the account holder)"}

R[JD]["bio"] += """

**The 1820s and the Daniel land.** The tithe books, compiled to assess the tax every landholder paid to the Church of Ireland, put John Daniel at Raheen ("Rahan") in Fiddown parish in 1828, beside a James Daniel. In Kilmaganny parish in 1830, a Henry Daniel held land at Raheenarran and a second Henry Daniel, indexed with the suffix for "junior", at Blackbog. These are the very townlands where John's sons later lived: James at Raheenarran, Thomas at Blackbog.

**His probable father.** Other researchers' trees make John a son of a Henry Daniel born about 1775. Two kinds of evidence support this:
- **Land.** The elder Henry held Raheenarran in 1830, and twenty years later James Daniel, John's son, held land there.
- **DNA.** Nine of John McCarthy's DNA matches (17–58 cM) descend from Henry Daniel junior, born about 1810, who married Eliza Deacon in 1832 and died in the Carrick-on-Suir district in 1896, aged 86. One match descends from John's son Thomas. Matches like these show that John and the younger Henry shared ancestry; the simplest explanation is that they were brothers, both sons of the elder Henry.

No baptism or other document has yet been found that names John's father, so Henry is shown as his probable father."""
R[JD]["records"] += [HD96, BOND]
R[JD]["refs"] += [TITHE, DNA]
R[JD]["checks"] = [c for c in R[JD]["checks"] if not c.startswith("Henry Daniel of Raheenarran")] + [
  "Henry Daniel as John's father rests on land records and DNA, not a document. A Church of Ireland baptism (Fiddown or Kilmoganny, about 1795–1803) would confirm it.",
  "A James Daniel held land beside John at Raheen in 1828. He may be an uncle or a brother; other researchers name a James Daniel as the elder Henry's father."]

addk("IDANHENRYSR", """
Henry Daniel is very probably the father of John Daniel of Raheen and so the earliest known ancestor in this Daniel line. He was born about 1775; other researchers' trees put his birth at Piltown, make him a son of a James Daniel, and give his death as 1833, but they cite no documents for those details.

The tithe book for Kilmaganny parish, compiled in 1830, lists Henry Daniel as a landholder at Raheenarran ("Rahinarin") and a younger Henry Daniel at Blackbog. Raheenarran was later held by John's son James, who died there in 1893, and by James's daughter Sarah and her husband William Warren Carr. Blackbog was later the farm of John's son Thomas.

The link to John is a strong hypothesis rather than a proof. Nine of John McCarthy's DNA matches descend from the younger Henry Daniel, and the land pattern fits a family holding passing from Henry to his sons and grandsons. No baptism or will naming the family has been found.
""", [BOND], ["His wife is not known. Trees that name her Alice Deacon may be confusing her with Eliza Deacon, who married the younger Henry in 1832.",
              "His death in 1833 is from other researchers' trees, not a record; the tithe book shows only that he was alive in 1830."], [TITHE, DNA])

addk("IDANHENRYJR", """
Henry Daniel, born about 1810, is very probably a younger brother of John Daniel of Raheen. He married Eliza Deacon by licence of the Diocese of Ossory in 1832. In 1830 the tithe book for Kilmaganny lists him (as Henry Daniel junior) at Blackbog, next to the elder Henry at Raheenarran, and in Griffith's Valuation (1850) a Henry Daniel held two lots at Raheenarran beside James Daniel, John's son. He died in the Carrick-on-Suir registration district in 1896, aged 86.

Nine of John McCarthy's DNA matches descend from him, several of them in North America, which suggests that some of his children emigrated. Those matches are the main genetic evidence that he and John Daniel were close kin.
""", [BOND, HD96], ["The death register (1896, aged 86) would give his townland and confirm that this is the Henry of Raheenarran.",
                    "Michael Daniel, son of a Henry Daniel, married Sarah Richardson at Fiddown in 1860; he may be one of this Henry's sons."], [TITHE, GVD, DNA])

addk("IDEACONELIZA", """
Eliza Deacon married Henry Daniel by licence of the Diocese of Ossory in 1832. Henry, very probably a younger brother of John Daniel of Raheen, farmed at Blackbog and Raheenarran in Kilmaganny parish.
""", [BOND], [], [])

# A period picture for Edward Boyle (no likeness of him survives)
R["I262553837179"]["pic"] = {"file": "Desátková válka.jpg",
    "title": "The Irish anti-tithe agitation: the affray at Carrickshock, 1831",
    "author": "engraving by David Henry Friston (1820–1906)", "licence": "Public domain"}

# ---- Findings from Ancestry record hints, December 2026 ----
ANC = lambda t: {"label": t + " (Ancestry record hint)"}
FS1901A = fsa("1901 census, Market Quay, Youghal: Michael Ahern, Eleanor, Bridget and Mary", "QPB2-QTTT")
MA = "I262553312930"
R[MA]["bio"] = R[MA]["bio"].replace("His wife's name is not yet in the tree.",
  "Ten years earlier, in 1901, he was a 63-year-old draper at Market Quay with his wife Eleanor, 56, also a draper, and two daughters, Bridget and Mary, both 18, who were very probably twins. Eleanor died between 1901 and 1911.")
R[MA]["records"] = R[MA].get("records", []) + [FS1901A]
addk("IAHERNELEANOR", """
Eleanor Ahern, the wife of Michael Ahern, was born in Co. Cork about 1845. In the 1901 census she was 56 and, like her husband, a draper at Market Quay, Youghal, where they lived with their daughters Bridget and Mary, both 18. She had died by April 1911, when Michael was recorded as a widower. She was very probably the mother of Bridget, who married Patrick Kickham in 1910 and was John McCarthy's great-grandmother.
""", [FS1901A], ["Her maiden name is not known. The Youghal civil birth registers for 1882–83 (Bridget and Mary) would give it.",
                 "Several Michael Aherns married Ellens in Co. Cork in the 1860s and 1870s; none has yet been tied to this couple."], [])
addk("IAHERNMARY1883", """
Mary Ahern was a daughter of Michael and Eleanor Ahern of Market Quay, Youghal. In the 1901 census she and her sister Bridget were both 18, so they were very probably twins, born about 1883.
""", [FS1901A], [], [])

WE = "I262553836720"
R[WE]["bio"] += "\n\nWilliam emigrated to Australia. He died at Alberton, in South Gippsland, Victoria, on 26 July 1898, aged about 35. The Victorian death index names his parents as James Daniel and Anne Boyle, and a newspaper notice of his death names his father James. Probate of his estate was granted in Victoria on 3 October 1898. He is buried at Alberton, where his gravestone survives."
R[WE]["refs"] = R[WE].get("refs", []) + [ANC("Australia, Death Index: Wm Edw Daniel, Alberton, 1898, father Jas Daniel, mother Boyle"),
                                          ANC("Victoria, Australia, Wills and Probate Records: William E. Daniel, probate 3 Oct 1898"),
                                          ANC("Global, Gravestone Photograph Index: William Edward Daniel, Alberton, Victoria")]

R[WJ]["bio"] = """
William Warren Carr, the youngest son of William Warren Carr and Sarah Daniel, was born at Raheenarran on 25 February 1904 and registered at Carrick-on-Suir. He was at home for the 1911 census.

Like his brother Cecil, he settled in Pembrokeshire, in south-west Wales. He married Alice M. James at Haverfordwest in the spring of 1939, and in 1945 he was on the electoral register at Pembroke St Mary. He died on 1 December 1981 and was buried in Pembrokeshire on 7 December. His death was registered at Pembroke with his full name and his exact date of birth, which ties him firmly to the Raheenarran family.
"""
R[WJ]["refs"] = R[WJ].get("refs", []) + [ANC("England & Wales Marriage Index: William W. Carr and Alice M. James, Haverfordwest, Apr–Jun 1939"),
                                          ANC("England & Wales Death Index: William Warren Carr, born 25 Feb 1904, died Jan qtr 1982, Pembroke"),
                                          ANC("UK Burial and Cremation Index: William Warren Carr, died 1 Dec 1981, buried 7 Dec 1981, Pembrokeshire"),
                                          ANC("Pembrokeshire Electoral Registers: William Carr, Pembroke St Mary, 1945")]

R[TD]["bio"] += "\n\nThomas married twice. On 26 June 1866, in Fiddown church, Thomas Daniell, son of John Daniell, married Eliza Norwood (indexed as 'Elira'). By 1901 he was at Blackbog with his wife Eliza, so Maria Power had very probably died. Curiously, a Catholic register records the baptism of a son John to Thomas Daniel and Mary Power, so their children may have been raised in Maria's church."
R[TD]["refs"] = R[TD].get("refs", []) + [ANC("Ireland, Select Marriages: Thomas Daniell and Elira Norwood, Fiddown, 26 Jun 1866, father John Daniell"),
                                         ANC("Ireland, Census, 1901: Thomas Daniel and Eliza, Blackbog")]
R[TD]["checks"] = R[TD].get("checks", []) + ["Is the Thomas of the 1866 Fiddown marriage the same man as the Thomas who married Maria Power in 1858? Both were sons of a John Daniel, and the 1901 census puts a Thomas and Eliza at Blackbog, but the 1901 age (61) is younger than his death age in 1905 (78)."]
addk("INORWOODELIZA", """
Eliza Norwood married Thomas Daniell, son of John Daniell, in Fiddown church on 26 June 1866. In 1901 Thomas and Eliza Daniel were farming at Blackbog, near Kilmoganny.
""", [], [], [ANC("Ireland, Select Marriages: Fiddown, 26 Jun 1866")])

AB = "I262555174524"
addk(AB, """
Abraham Daniel was a son of John Daniel of Raheen, born about 1832. He was very probably the Abraham Daniel who witnessed his brother James's wedding at Kilmoganny in 1853. On 1 February 1859, at Ballinamara in north Kilkenny, he married Mary McCullagh; the register names his father as John Daniel. They had at least one daughter, Lucy. Abraham farmed at Rahelty, Ballinamara, where he was recorded in the 1901 census, and he died on 5 April 1910, aged about 78.
""", [], ["Ballinamara is about twenty miles north of Raheen. The 1859 marriage register (with residences) would confirm that this John Daniel is John of Raheen."],
 [ANC("Ireland, Select Marriages: Abraham Daniel and Mary McCullagh, Ballinamara, 1 Feb 1859, father John Daniel"),
  ANC("Ireland, Census, 1901: Abraham Daniel, Rahelty, Ballinamara"),
  ANC("Ireland, Calendar of Wills and Administrations: Abraham Daniel, died 5 Apr 1910")])
addk("IMCCULLAGHMARY", """
Mary McCullagh married Abraham Daniel, son of John Daniel, at Ballinamara, Co. Kilkenny, on 1 February 1859. They farmed at Rahelty and had a daughter, Lucy.
""", [], [], [ANC("Ireland, Select Marriages: Ballinamara, 1 Feb 1859")])

R[JD]["bio"] = R[JD]["bio"].replace("Abraham (born about 1832), the wedding witness of 1853, makes a fifth.",
  "Abraham (born about 1832), the wedding witness of 1853, makes a fifth: when he married Mary McCullagh at Ballinamara in 1859, the register named his father as John Daniel. Thomas, too, married a second time, at Fiddown in 1866, again as a son of John.")

AL = "I262552053397"
R[AL]["refs"] = R[AL].get("refs", []) + [ANC("UK, World War I Pension Ledgers and Index Cards: Albert Carr, died 19 Jan 1918; dependant his mother, Sarah Carr"),
                                         ANC("UK, Army Registers of Soldiers' Effects: Albert Carr, died 19 Jan 1918")]
R["I262552053123"]["bio"] += "\n\nThe 1926 census, the first taken by the Irish Free State, found Sarah, by then a widow, still at Raheenarran with her daughter Olivia and her son Arthur. After Albert's death in France, the Ministry of Pensions recorded her as his dependent mother."
