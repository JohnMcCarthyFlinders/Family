# ---- Remaining mysteries, worked from Ancestry hints and civil indexes (Dec 2026) ----
M1868A = igr("Civil marriage index: Michael Ahern and Kate O'Neill, 26 Jan 1868, Youghal", "cima-2985035")
M1893A = igr("Civil marriage index: Michael Ahern and Helena Loughlin, 26 Oct 1893, Youghal", "cima-2146064")
D1908A = igr("Civil death index: Helena Ahern, 1908, aged 63, Youghal", "cide-4964555")
M1910K = igr("Civil marriage: Patrick Kickham and Bridget Ahern, 6 Sep 1910, Youghal", "cima-1881742")
C1911A = fsa("1911 census, Market Quay, Youghal: Michael Ahern, 74, widowed, shopkeeper, Roman Catholic", "QYX8-KVN2")
D1885A = igr("Civil death index: Catherine Ahern, 1885, aged 46, Youghal", "cide-7032563")
D1892A = igr("Civil death index: Kate Ahern, 1892, aged 46, Youghal", "cide-3738717")

MA = "I262553312930"
R[MA]["bio"] = R[MA]["bio"].replace(
  "Eleanor died between 1901 and 1911.",
  "Michael seems to have married twice. A Michael Ahern married Kate O'Neill at Youghal on 26 January 1868, and a Michael Ahern married Helena Loughlin there on 26 October 1893. Helena fits the 'Eleanor' of the 1901 census: a Helena Ahern died in Youghal in 1908 aged 63, so born about 1845, the same year as Eleanor, and Michael was a widower by 1911. If so, Bridget and Mary, born about 1882-83, were Kate's daughters, and Helena was their stepmother. Kate probably died in the 1880s; a Catherine Ahern aged 46 died in Youghal in 1885, and a Kate Ahern aged 46 in 1892.")
R[MA]["records"] = R[MA].get("records", []) + [M1868A, M1893A, C1911A]
R[MA]["checks"] = R[MA].get("checks", []) + [
  "Youghal had several Michael Aherns. Read the 1868 and 1893 register images: the 1893 entry should call him a widower, a draper or shopkeeper of Market Quay, and both entries name his father."]

addk("IAHERNELEANOR", """
Helena (Eleanor) Ahern, born Loughlin, was very probably Michael Ahern's second wife. A Michael Ahern married Helena Loughlin at Youghal on 26 October 1893. In the 1901 census 'Eleanor' Ahern was 56 and, like her husband, a draper at Market Quay, where they lived with Michael's daughters Bridget and Mary, both 18. A Helena Ahern died in Youghal in 1908, aged 63, which fits; Michael was a widower in the 1911 census.

Because she married Michael only in 1893, about ten years after Bridget and Mary were born, she was probably their stepmother rather than their mother.
""", [M1893A, FS1901A, D1908A], ["The marriage and death are matched from the civil indexes only. The 1893 register image would confirm that this Michael was the Market Quay draper, a widower, and would give Helena's father's name."], [])

addk("IONEILLKATE", """
Catherine (Kate) O'Neill was very probably the mother of Bridget Ahern, John McCarthy's great-grandmother. A Michael Ahern married Kate O'Neill at Youghal on 26 January 1868. Michael's later wife, Helena Loughlin, married him only in 1893, after Bridget and her sister Mary were born about 1882-83, and another researcher's tree independently gives Bridget's mother as Catherine O'Neill.

Kate probably died in the 1880s, leaving Michael a widower with young daughters. Two deaths in the Youghal index could be hers: Catherine Ahern, aged 46, in 1885, and Kate Ahern, aged 46, in 1892.
""", [M1868A, D1885A, D1892A], [
  "Not proven. The Youghal civil birth registers for Bridget and Mary (1882-84) give the mother's maiden name and would settle it.",
  "The other tree calls her 'Kate the Fenian', a nickname with no source yet found."], [])

addk("IAHERNMARY1883", """
Mary Ahern was a daughter of Michael Ahern of Market Quay, Youghal, very probably by his first wife, Kate O'Neill. In the 1901 census she and her sister Bridget were both 18, so they were very probably twins, born about 1883. The 'Eleanor' then keeping house was probably their stepmother.
""", [FS1901A], [], [])

R["I262552054143"]["bio"] = R["I262552054143"]["bio"].replace(
  "the daughter of Michael Ahern, a Youghal shopkeeper.",
  "the daughter of Michael Ahern, a Youghal shopkeeper and draper, and very probably of his first wife, Kate O'Neill, who seems to have died while Bridget was small. Her stepmother Helena (Eleanor) Loughlin married her father in 1893.")
R["I262552054143"]["records"] = R["I262552054143"].get("records", []) + [M1910K]

# William Warren Carr: Ancestry's suggested parents (Edward Carr and Catherine Cunningham) belong to a Donegal family
WW = "I262552053402"
R[WW]["checks"] = R[WW].get("checks", []) + [
  "Ancestry suggests 'Edward Carr and Catherine Cunningham' as his parents, from other members' trees and shared DNA. That couple lived at Currs, Co. Donegal (Edward 1809-1895); nothing connects them to Lisbigney or Abbeyleix, and William's own marriage names his father as Henry Carr. The suggestion was not accepted."]

# Kate McCarthy = Catherine Dillon
KM1856 = fsa("Kilfinane Catholic register: marriage of John McCarthy and Catherine Dillon, 26 Jan 1856", "6PVM-2J46")
KB1857 = fsa("Kilfinane Catholic register: baptism of Maria McCarthy, Mar 1857, parents John McCarthy and Catherine Dillon", "6PW9-WPXH")
KB1867 = fsa("Irish civil birth: Thomas McCarty, 20 Oct 1867, parents John McCarty and Catherine Dillon", "QPRD-5VYC")
KT = "I262552335905"
R[KT]["bio"] = R[KT]["bio"].replace("Her own maiden name is not yet known.",
  "Her maiden name was Dillon. John McCarthy married Catherine Dillon in the Catholic church at Kilfinane on 26 January 1856, and the same couple had a daughter Maria baptised there in March 1857, Thomas Patrick on 21 October 1867 (born the day before) and Ellen born on 26 September 1871. Since she married in 1856, she was probably born about 1835 or earlier; the age of 55 given in 1901 is too young, a common slip in that census.")
R[KT]["records"] = R[KT].get("records", []) + [KM1856, KB1857, KB1867]
R[KT]["checks"] = R[KT].get("checks", []) + [
  "Her parents are not yet known. The 1856 entry in the Kilfinane register (National Library of Ireland, registers.nli.ie) names witnesses, who are often relatives.",
  "Ancestry suggests a Catherine Dillon, born about 1835 in Ireland, living in Lambeth, London, in 1851. Nothing yet ties her to Kilfinane."]
addk("IMCCMARIA1857", """
Maria McCarthy was the first known child of John McCarthy and Catherine (Kate) Dillon of Kilfinane, baptised in the Catholic church there in March 1857, a year after her parents married. She was an elder sister of Thomas Patrick McCarthy.
""", [KB1857], [], [])
addk("IMCCELLEN1871", """
Ellen McCarthy was born at Kilfinane on 26 September 1871, a daughter of John McCarthy and Kate Dillon, and a younger sister of Thomas Patrick McCarthy.
""", [fsa("Irish civil birth index: Ellen Mc Carthy, 26 Sep 1871, Kilfinane, parents John Mc Carthy and Kate Dillon", "FPT1-62Z")], [], [])

# Kate Byrane (Byrne): the Mallow marriage, 1870
KBY = "I262552326857"
KBM = fsa("Irish civil marriage index: Kate Byrne and Maurice Fitzgerald, Feb 1870, Mallow; father Eugene Byrne", "QGYQ-DLYB")
R[KBY]["bio"] = R[KBY]["bio"].replace("She married Maurice Fitzgerald of Ardpatrick at Mallow in 1870 and was widowed in 1895.",
  "She married Maurice Fitzgerald in the Catholic church at Mallow in February 1870. The civil register describes him as a bachelor and farmer of Mortlestown, Co. Limerick, son of Maurice Fitzgerald, farmer, and her as a spinster of Kilworth, daughter of Eugene Byrne, farmer. The witnesses were J. G. Fitzgerald, probably one of Maurice's brothers, and Bridget Byrne, probably Kate's sister or another relative. She was widowed in 1895.")
R[KBY]["records"] = R[KBY].get("records", []) + [KBM]
R[KBY]["checks"] = R[KBY].get("checks", []) + [
  "Her mother is not yet known. Ancestry suggests a 'Bridget Byrnes' as her mother from other members' trees; a Bridget Byrne witnessed the 1870 marriage, so she is as likely to have been a sister.",
  "The day of the marriage is given as 18, 23 and 28 February 1870 in different sources; the register image on irishgenealogy.ie would settle it."]

# Leads from Ancestry's DNA-based suggestions (other members' trees, not records)
R["I262557103916"]["checks"] = R["I262557103916"].get("checks", []) + [
  "Her mother is not known. AncestryDNA ThruLines suggests an 'Ellen', wife of a Lyndon of Kilkenny, with five DNA matches descending through Margaret; it comes from other members' trees and gives no surname or source. Margaret married at Fiddown in 1860 as the daughter of John Lyndon."]
R[MA]["checks"] = R[MA].get("checks", []) + [
  "Ancestry suggests James Ahern and Ellen Keeffe as his parents, from other members' trees and shared DNA. Not checked against records; his 1868 and 1893 marriage entries name his father."]

# The 1868 Youghal register entry, read from the image (John McCarthy, Dec 2026)
REG1868 = {"label": "Youghal Catholic chapel marriage register, 1868, p. 1141 no. 50 (register image read by John McCarthy; civil index cima-2985035)",
           "url": "https://www.irishgenealogy.ie/view/?record_id=cima-2985035"}
R[MA]["bio"] = R[MA]["bio"].replace(
  "A Michael Ahern married Kate O'Neill at Youghal on 26 January 1868,",
  "A Michael Ahern married Kate O'Neill in the Catholic chapel at Youghal in January 1868 (the day reads as the 26th). The register calls him a bachelor of full age, a shipwright living on The Strand, son of Michael Ahern, farmer; Kate was a spinster and shop assistant of Grattan Street, daughter of Edmund O'Neill, and the witnesses were Thomas McCarthy and Mary Jane O'Neill. The shipwright of 1868 is not yet proved to be the draper of Market Quay, but a shop-assistant wife and a quayside address fit the later business.")
R[MA]["bio"] = R[MA]["bio"].replace("later business. and a Michael Ahern married Helena", "later business. A Michael Ahern then married Helena")
R[MA]["records"] = [r for r in R[MA]["records"] if r is not M1868A] + [REG1868]
R[MA]["checks"] = [c for c in R[MA]["checks"] if not c.startswith("Ancestry suggests James Ahern")] + [
  "The 1868 register names his father as Michael Ahern, farmer. Ancestry's suggestion of 'James Ahern and Ellen Keeffe' as his parents, from other members' trees, does not fit that.",
  "Read the 1893 register entry (Helena Loughlin): if it calls him a widower and a draper or shopkeeper of Market Quay, the two marriages are the same man."]
R["IONEILLKATE"]["bio"] = R["IONEILLKATE"]["bio"].replace(
  "A Michael Ahern married Kate O'Neill at Youghal on 26 January 1868.",
  "A Michael Ahern married Kate O'Neill in the Catholic chapel at Youghal in January 1868. The register describes her as of full age, a spinster and shop assistant living in Grattan Street, daughter of Edmund O'Neill; one witness, Mary Jane O'Neill, was probably her sister.")
R["IONEILLKATE"]["records"] = [REG1868] + [r for r in R["IONEILLKATE"]["records"] if r is not M1868A]
addk("IAHERNMICHSR", """
Michael Ahern, a farmer, is named as the father of Michael Ahern, shipwright of The Strand, Youghal, in his son's marriage to Kate O'Neill in January 1868. Nothing more is yet known of him; the identification of his son with Michael Ahern, the later draper of Market Quay, is probable but not proven.
""", [REG1868], [], [])
addk("IONEILLEDMUND", """
Edmund O'Neill is named as the father of Kate O'Neill in her marriage to Michael Ahern at Youghal in January 1868. His occupation in the register is hard to read (possibly labourer).
""", [REG1868], [], [])

# The 1893 Youghal register entry, read from the image (John McCarthy, Dec 2026)
REG1893 = {"label": "Youghal Roman Catholic chapel marriage register, 26 Oct 1893, no. 44 (register image read by John McCarthy; civil index cima-2146064)",
           "url": "https://www.irishgenealogy.ie/view/?record_id=cima-2146064"}
R[MA]["bio"] = R[MA]["bio"].replace(
  "The shipwright of 1868 is not yet proved to be the draper of Market Quay, but a shop-assistant wife and a quayside address fit the later business. A Michael Ahern then married Helena Loughlin there on 26 October 1893. Helena fits the 'Eleanor' of the 1901 census: a Helena Ahern died in Youghal in 1908 aged 63, so born about 1845, the same year as Eleanor, and Michael was a widower by 1911. If so, Bridget and Mary, born about 1882-83, were Kate's daughters, and Helena was their stepmother.",
  "On 26 October 1893, in the same chapel, Michael Ahern, a widower whose father Michael Ahern had died, married Helena Bracken alias Loughlin, a widow and shopkeeper of Youghal, daughter of the late Edward Loughlin. The father's name ties this widower to the bachelor of 1868, and Helena is plainly the 'Eleanor' who kept the drapery with him at Market Quay in 1901: a Helena Ahern died in Youghal in 1908 aged 63, so born about 1845, the same year as Eleanor, and Michael was a widower again by 1911. The shop may well have been Helena's before it was his. Bridget and Mary, born about 1882-83, ten years before this second marriage, were therefore very probably Kate O'Neill's daughters, and Helena was their stepmother.")
R[MA]["records"] = [r for r in R[MA]["records"] if r is not M1893A] + [REG1893]
R[MA]["checks"] = [c for c in R[MA]["checks"] if not c.startswith("Read the 1893 register entry")] + [
  "His occupation in the 1893 entry was read as 'Shepherd', which would be odd in Youghal town; it may be worth a second look in case it is 'Shipwright', as in 1868.",
  "Kate O'Neill as the mother of Bridget and Mary rests on the dates: the Youghal civil birth entries for 1882-84 give the mother's maiden name and would prove it."]
R["IAHERNELEANOR"]["bio"] = """
Helena Ahern, born Loughlin, was Michael Ahern's second wife. She was the daughter of Edward Loughlin, who had died by 1893, and had been married before, to a Mr Bracken: when she married Michael Ahern in the Catholic chapel at Youghal on 26 October 1893 she was a widow and a shopkeeper, entered in the register as 'Helena Bracken alias Loughlin'. Michael was a widower.

In the 1901 census she appears as 'Eleanor' Ahern, 56, a draper like her husband, at Market Quay, Youghal, with his daughters Bridget and Mary, both 18. A Helena Ahern died in Youghal in 1908, aged 63, which fits; Michael was a widower in the 1911 census. She was Bridget's stepmother.
"""
R["IAHERNELEANOR"]["records"] = [REG1893, FS1901A, D1908A]
R["IAHERNELEANOR"]["checks"] = ["Her first husband, Mr Bracken, and their marriage are not yet traced; a Bracken–Loughlin marriage in or near Youghal before 1893 would give his first name.",
  "The 1908 death is matched from the civil index only."]
R["IONEILLKATE"]["bio"] = R["IONEILLKATE"]["bio"].replace(
  "Michael's later wife, Helena Loughlin, married him only in 1893, after Bridget and her sister Mary were born about 1882-83,",
  "When Michael married again in 1893 he was a widower, and his second wife, Helena Loughlin, married him ten years after Bridget and her sister Mary were born about 1882-83,")
addk("ILOUGHLINEDW", """
Edward Loughlin is named, as deceased, as the father of Helena Bracken alias Loughlin in her marriage to Michael Ahern at Youghal on 26 October 1893.
""", [REG1893], [], [])


# 1910 marriage register, no. 242 (image read Dec 2026)
PK = "I262552054140"; BA = "I262552054143"
R[PK]["bio"] = R[PK]["bio"].replace(
  "He had married Ahern's daughter Bridget within the previous year.",
  "He had married Ahern's daughter Bridget in the Catholic church at Youghal on 6 September 1910. The register calls him an accountant and his father, John Kickham, a shopkeeper, though John had been a slate maker in 1901.")
R[PK]["records"] = R[PK].get("records", []) + [M1910K]
R[BA]["bio"] = R[BA]["bio"].replace(
  "In 1911 she was 28,",
  "She married Patrick Kickham, an accountant, in the Catholic church at Youghal on 6 September 1910. The register names her father as Michael Ahern, shopkeeper, and the witnesses were Michael Hennessy and her sister Mary Ahern. In 1911 she was 28,")
R[BA]["checks"] = [c for c in R[BA].get("checks", []) if not c.startswith("Her parents' line rests")] + [
  "Her father is now proven by two records: the 1910 marriage register (father Michael Ahern, shopkeeper) and the 1911 census. Her mother is not yet proven; the marriage register does not name mothers, so her Youghal birth entry is still needed."]
R[BA]["bio"] = R[BA]["bio"].replace("on Market Quay with her new husband, Patrick Kickham.", "on Market Quay with Patrick.")

# Bridget's civil birth entry, 1882 (cibi-11905252, read by John McCarthy, Dec 2026): proves Kate O'Neill as her mother
B1882 = {"label": "Civil birth: Bridget Ahern, 1882, Youghal; father Michael Aherne, Strand Street, ship carpenter; mother Kate Ahern formerly O'Neill (register entry read by John McCarthy)",
         "url": "https://www.irishgenealogy.ie/view/?record_id=cibi-11905252"}
KO = "IONEILLKATE"
R[KO]["bio"] = R[KO]["bio"].replace(
  "was very probably the mother of Bridget Ahern, John McCarthy's great-grandmother.",
  "was the mother of Bridget Ahern, John McCarthy's great-grandmother. Bridget's civil birth entry in 1882 names her parents as Michael Aherne, a ship carpenter of Strand Street, Youghal, and Kate Ahern, formerly O'Neill.")
R[KO]["records"] = R[KO].get("records", []) + [B1882]
R[KO]["checks"] = [c for c in R[KO].get("checks", []) if not c.startswith("Not proven")]
R[BA]["bio"] = R[BA]["bio"].replace("was born in Co. Cork about 1883", "was born in Youghal, Co. Cork, in 1882").replace(
  "and very probably of his first wife, Kate O'Neill, who seems to have died while Bridget was small.",
  "and his first wife, Kate O'Neill, who seems to have died while Bridget was small. Her civil birth entry gives her father as Michael Aherne, a ship carpenter of Strand Street, and her mother as Kate Ahern, formerly O'Neill. Her father later turned shopkeeper and draper.")
R[BA]["records"] = [B1882] + R[BA].get("records", [])
R[BA]["checks"] = [c for c in R[BA]["checks"] if not c.startswith("Her father is now proven")] + [
  "Both parents are now proven: her 1882 birth entry names Michael Aherne and Kate formerly O'Neill, and her 1910 marriage and the 1911 census confirm her father. The exact birth day is in the register image."]
R[MA]["bio"] = R[MA]["bio"].replace("were therefore very probably Kate O'Neill's daughters", "were Kate O'Neill's daughters (Bridget's 1882 birth entry names her mother as Kate formerly O'Neill and her father as a ship carpenter of Strand Street)")
R[MA]["records"] = R[MA]["records"] + [B1882]
R[MA]["checks"] = [c for c in R[MA]["checks"] if not c.startswith("Kate O'Neill as the mother") and not c.startswith("His occupation in the 1893")] + [
  "In 1868 he was a shipwright of The Strand and in 1882 a ship carpenter of Strand Street, so the 1893 occupation read as 'Shepherd' is very probably 'Shipwright'."]
R["IAHERNMARY1883"]["bio"] = R["IAHERNMARY1883"]["bio"].replace("very probably by his first wife, Kate O'Neill", "by his first wife, Kate O'Neill, who is named as Bridget's mother in her 1882 birth entry")
R["I262553312930"]["bio"] = R["I262553312930"]["bio"]
R[BA]["bio"] = R[BA]["bio"].replace("the daughter of Michael Ahern, a Youghal shopkeeper and draper, and his first wife", "the daughter of Michael Ahern and his first wife")
R[KO]["bio"] = R[KO]["bio"].replace(", and another researcher's tree independently gives Bridget's mother as Catherine O'Neill.", ". Another researcher's tree also gives Bridget's mother as Catherine O'Neill.")
R[MA]["bio"] = R[MA]["bio"].replace("Michael seems to have married twice.", "Michael married twice.")
R[MA]["checks"] = [c for c in R[MA]["checks"] if not c.startswith("Youghal had several Michael Aherns")]
R[KO]["checks"] = R[KO]["checks"] + ["Her death is not yet fixed: Catherine Ahern, 46, in 1885 and Kate Ahern, 46, in 1892 are both possible. The death entry that gives a ship carpenter's or shopkeeper's wife would settle it."]
R[BA]["bio"] = R[BA]["bio"].replace("was born in Youghal, Co. Cork, in 1882", "was born on 24 April 1882 in Strand Street, Youghal, Co. Cork")
R[BA]["checks"] = [c.replace(" The exact birth day is in the register image.", "") for c in R[BA]["checks"]]

# Kate's death entry, 17 Aug 1892 (read by John McCarthy)
D1892K = {"label": "Civil death: Kate Ahern, 17 Aug 1892, Market Square, Youghal, married, 46, shopkeeper; informant Michael Ahern, husband (register entry read by John McCarthy)",
          "url": "https://www.irishgenealogy.ie/view/?record_id=cide-3738717"}
R[KO]["bio"] = R[KO]["bio"].replace(
  "Kate probably died in the 1880s, leaving Michael a widower with young daughters. Two deaths in the Youghal index could be hers: Catherine Ahern, aged 46, in 1885, and Kate Ahern, aged 46, in 1892.",
  "By 1892 Kate was herself a shopkeeper, living with Michael at Market Square, Youghal. She died there on 17 August 1892, aged 46, of apoplexy (a stroke) after only a few hours' illness; her husband Michael was with her and registered the death. Her age makes her born about 1846, so she was about 22 when she married. Bridget was ten, and Michael married again fourteen months later.")
R[KO]["records"] = [x for x in R[KO]["records"] if x not in (D1885A, D1892A)] + [D1892K]
R[KO]["checks"] = [c for c in R[KO]["checks"] if not c.startswith("Her death is not yet fixed")]
R[BA]["bio"] = R[BA]["bio"].replace("who seems to have died while Bridget was small.", "who died suddenly at their home on Market Square in August 1892, when Bridget was ten.")
R[MA]["bio"] = R[MA]["bio"].replace(
  "Kate probably died in the 1880s; a Catherine Ahern aged 46 died in Youghal in 1885, and a Kate Ahern aged 46 in 1892.",
  "Kate, by then a shopkeeper herself, died suddenly of apoplexy at their home on Market Square on 17 August 1892, with Michael present.").replace(
  "The shop may well have been Helena's before it was his.",
  "Both his wives were shopkeepers: Kate had been a shop assistant when they married and kept the shop by 1892, so the business was probably hers and Michael's before Helena joined it.")
R[MA]["records"] = [x for x in R[MA]["records"] if x not in (D1885A, D1892A)] + [D1892K]
R["IAHERNELEANOR"]["bio"] = R["IAHERNELEANOR"]["bio"].replace("Michael was a widower.\n", "Michael was a widower: his first wife, Kate O'Neill, had died suddenly at their Market Square home in August 1892.\n")

# The twins: Mary's birth entry is on the same register page as Bridget's
B1882M = {"label": "Civil birth: Mary Ahern, 1882, Youghal (Bridget's twin, same register page; father a ship carpenter of Strand Street)",
          "url": "https://www.irishgenealogy.ie/view/?record_id=cibi-11584897"}
R["IAHERNMARY1883"]["bio"] = R["IAHERNMARY1883"]["bio"].replace(
  "In the 1901 census she and her sister Bridget were both 18, so they were very probably twins, born about 1883.",
  "She and her sister Bridget were twins, born on 24 April 1882 at Strand Street, Youghal, when their father was a ship carpenter; both births are entered on the same page of the civil register. Their mother died suddenly in August 1892, when the twins were ten. Mary was a witness at Bridget's wedding in 1910.")
R["IAHERNMARY1883"]["records"] = [B1882M] + R["IAHERNMARY1883"].get("records", [])
R[MA]["bio"] = R[MA]["bio"].replace("who were very probably twins.", "who were twins, born at Strand Street on 24 April 1882.")
R[BA]["bio"] = R[BA]["bio"].replace("was born on 24 April 1882 in Strand Street, Youghal, Co. Cork,", "was born on 24 April 1882 in Strand Street, Youghal, Co. Cork, a twin with her sister Mary,")
R[KO]["bio"] = R[KO]["bio"].replace("after Bridget and her sister Mary were born about 1882-83", "after the twins Bridget and Mary were born in 1882")
R["IAHERNMARY1883"]["bio"] = R["IAHERNMARY1883"]["bio"].replace(
  "The 'Eleanor' then keeping house was probably their stepmother.",
  "In the 1901 census, aged 18, the twins were living at Market Quay with their father and their stepmother Helena ('Eleanor'), both drapers.")
R[MA]["bio"] = R[MA]["bio"].replace("Bridget and Mary, born about 1882-83, ten years before", "The twins Bridget and Mary, born in 1882, eleven years before")
R[BA]["bio"] = R[BA]["bio"].replace(
  "Co. Cork, a twin with her sister Mary, the daughter of Michael Ahern and his first wife, Kate O'Neill,",
  "Co. Cork. She and her twin sister Mary were the daughters of Michael Ahern and his first wife, Kate O'Neill,")
R[KO]["checks"] = R[KO]["checks"] + [
  "No older children found. The civil birth index before 1900 leaves the mother's maiden name blank, so it can't be searched by mother. Ancestry's index of the Youghal Catholic baptism registers (to 1880) has about 80 Ahern baptisms for 1868-80, and none is for a Michael with a Kate or Catherine. Older children may have been baptised elsewhere, or under a spelling such as Hearn, or there may simply have been none that survived."]

# John Kickham and Mary Walsh: civil marriage 1866 (cima-3114735), register read by John McCarthy
M1866K = {"label": "Civil marriage: John Kickham and Mary Walsh, 24 Sep 1866, RC chapel, Ballyneale (Carrick-on-Suir district; register entry read by John McCarthy)",
          "url": "https://www.irishgenealogy.ie/view/?record_id=cima-3114735"}
B1842W = {"label": "Possible baptism: Maria Walsh, 28 Sep 1842, Ballyneale, daughter of Michael Walsh and Mary (Ancestry index of the NLI registers)",
          "url": "https://www.ancestry.com.au/search/collections/61039/records/2678542"}
JK, MW = "I262552579584", "I262552579585"
R[JK]["bio"] = R[JK]["bio"].replace(
  "He married Mary Walsh at Ballyneale on 24 September 1866,",
  "He married Mary Walsh in the Catholic chapel at Ballyneale on 24 September 1866. The civil register gives him as 28, a slate master living at Castlejohn, and her as 25, a servant at Mullennaglogh; both their fathers were dead, and the witnesses were Patrick Phelan and Mary Sheehan. They")
R[JK]["records"] = R[JK].get("records", []) + [M1866K]
R[MW]["bio"] = R[MW]["bio"].replace(
  "Mary Walsh married John Kickham at Ballyneale, Co. Tipperary, in September 1866",
  "Mary Walsh married John Kickham in the Catholic chapel at Ballyneale, Co. Tipperary, on 24 September 1866. The civil register calls her 25, a servant living at Mullennaglogh, whose father was already dead; it names neither father, and the witnesses were Patrick Phelan and Mary Sheehan. She and John")
R[MW]["records"] = R[MW].get("records", []) + [M1866K, B1842W]
R[MW]["checks"] = R[MW].get("checks", []) + [
  "Her parents are not yet known. The 1866 marriage register leaves both fathers' names blank. The Ballyneale baptism registers (from 1839) have only one Mary Walsh for 1839-43: Maria, baptised 28 September 1842, daughter of Michael Walsh and Mary. That fits her age of 58 in 1901, but not the Co. Kilkenny birthplace the census gives; the register page (mother's maiden name, townland, sponsors) would test it."]
R[MW]["bio"] = R[MW]["bio"].replace("She and John and raised", "She and John raised")
R[JK]["bio"] = R[JK]["bio"].replace("Mary Sheehan. They and they had", "Mary Sheehan. They had")
# The 1842 "Maria Walsh" baptism was misindexed: the register (read by John McCarthy) shows Mary, daughter of William Vaughan(?) and Catherine Scully, with Michael Walsh and Margaret Scully as sponsors
R[MW]["records"] = [x for x in R[MW]["records"] if x is not B1842W]
R[MW]["checks"] = [c for c in R[MW]["checks"] if not c.startswith("Her parents are not yet known.")] + [
  "Her parents are not yet known. The 1866 marriage register leaves both fathers' names blank. Ancestry's index lists a 'Maria Walsh, daughter of Michael Walsh', baptised at Ballyneale in 1842, but the register itself shows Mary, daughter of William Vaughan (?) and Catherine Scully; Michael Walsh was the godfather. No other Mary Walsh is indexed at Ballyneale for 1839-43, so she was probably baptised in a neighbouring parish, which would fit the Co. Kilkenny birthplace in the 1901 census.",
  "Naming pattern: the eldest Kickham daughter was Margaret and a son was Michael, so her parents may have been a Michael and a Margaret Walsh. This is only a hint."]
# Correction: the entry read was 16 Oct 1842 (Mary, dau. of William Vaughan? and Catherine Scully; sponsors Michael Walsh and Margaret Scully), not the indexed 28 Sep 1842 Maria Walsh entry
R[MW]["records"] = R[MW]["records"] + [B1842W]
R[MW]["checks"] = [c for c in R[MW]["checks"] if not c.startswith("Her parents are not yet known.")] + [
  "Her parents are not yet known. The 1866 marriage register leaves both fathers' names blank. The Ballyneale baptism registers (from 1839) index only one Mary Walsh for 1839-43: Maria, baptised 28 September 1842, daughter of Michael Walsh and Mary. That fits her age of 58 in 1901, but not the Co. Kilkenny birthplace the census gives. The register entry, just before the October 1842 heading, should give the mother's maiden name and sponsors. (A Michael Walsh was also godfather at Ballyneale on 16 October 1842, with a Margaret Scully.)"]

# 28 Sep 1842 entry read from the register (John McCarthy): Mary, dau. of Michael Walsh and Margaret Mara; sponsors Thomas Walsh and Mary Quinn
B1842W = {"label": "Baptism: Mary Walsh, 28 Sep 1842, Ballyneale, daughter of Michael Walsh and Margaret Mara; sponsors Thomas Walsh and Mary Quinn (register read by John McCarthy; Ancestry index wrongly gives the mother as 'Maria Walsh')",
          "url": "https://www.ancestry.com.au/search/collections/61039/records/2678542"}
R[MW]["records"] = [x for x in R[MW]["records"] if "Maria Walsh, 28 Sep 1842" not in x["label"]] + [B1842W]
R[MW]["bio"] = R[MW]["bio"].replace(
  "Mary Walsh married John Kickham",
  "Mary Walsh was very probably the Mary baptised at Ballyneale, Co. Tipperary, on 28 September 1842, daughter of Michael Walsh and Margaret Mara (O'Meara); her godparents were Thomas Walsh and Mary Quinn. That date fits her age in the 1901 census, and her own children's names fit it too: her eldest daughter was Margaret and one of her sons Michael, following the usual Irish custom of naming children after their grandparents.\n\nMary married John Kickham", 1)
R[MW]["checks"] = [c for c in R[MW]["checks"] if not c.startswith("Her parents are not yet known.") and not c.startswith("Naming pattern")] + [
  "Her parents (Michael Walsh and Margaret Mara) rest on a single baptism: the only Mary Walsh in the Ballyneale registers for 1839-43, matching her age and her children's names. The entry gives no townland, and the 1901 census says she was born in Co. Kilkenny, so it is probable, not proven. Brothers or sisters baptised at Ballyneale to Michael Walsh and Margaret Mara, or Walsh godparents at her children's baptisms, would strengthen it."]
for pid, bio in [("IWALSHMICHAEL", "Michael Walsh was very probably the father of Mary Walsh, who married John Kickham in 1866. A Mary, daughter of Michael Walsh and Margaret Mara, was baptised at Ballyneale, Co. Tipperary, on 28 September 1842, with Thomas Walsh and Mary Quinn as godparents. He had died by September 1866, when his daughter's marriage register records her father as deceased. A Michael Walsh was also godfather at Ballyneale in October 1842."),
                 ("IMARAMARGARET", "Margaret Mara (O'Meara) was very probably the mother of Mary Walsh, who married John Kickham in 1866. She and her husband Michael Walsh had a daughter Mary baptised at Ballyneale, Co. Tipperary, on 28 September 1842. Mary's eldest daughter was named Margaret, probably after her.")]:
    addk(pid, bio, [B1842W], ["Identification as Mary Walsh Kickham's parent is probable, not proven: it rests on one baptism entry."], [])

# Another child of Michael Walsh and Margaret Mara at Ballyneale (index read by John McCarthy)
B1840W = {"label": "Baptism: [first name not indexed] Walsh, 14 Nov 1840, Ballyneale, child of Michael Walsh and Margaret Mara (Ancestry index of the NLI registers)",
          "url": "https://www.ancestry.com.au/search/collections/61039/records/2678224"}
for pid in ("IWALSHMICHAEL", "IMARAMARGARET"):
    R[pid]["bio"] = R[pid]["bio"].rstrip() + " An earlier child of Michael Walsh and Margaret Mara was baptised at Ballyneale on 14 November 1840, so the couple were living in the parish from at least 1840."
    R[pid]["records"] = R[pid]["records"] + [B1840W]
R[MW]["records"] = R[MW]["records"] + [B1840W]
R[MW]["checks"] = [c.replace("Brothers or sisters baptised at Ballyneale to Michael Walsh and Margaret Mara, or Walsh godparents at her children's baptisms, would strengthen it.",
  "A Michael Walsh and Margaret Mara also had a child baptised at Ballyneale on 14 November 1840, which shows the couple lived in the parish. A Bridget, daughter of Michael and Margaret Walsh, was baptised there on 4 February 1845; her entry should confirm whether the mother was a Mara.") for c in R[MW]["checks"]]

B1845W = {"label": "Baptism: Bridget Walsh, 4 Feb 1845, Ballyneale, daughter of Michael Walsh and Margaret 'Mane' (= Mara) (Ancestry index of the NLI registers)",
          "url": "https://www.ancestry.com.au/search/collections/61039/records/2678912"}
addk("IWALSHBRIDGET1845", "Bridget Walsh was baptised at Ballyneale, Co. Tipperary, on 4 February 1845, the daughter of Michael Walsh and Margaret Mara (indexed as 'Mane', a misreading of the same name). She was very probably a younger sister of Mary Walsh, who married John Kickham in 1866. Nothing more is yet known of her.", [B1845W], ["The mother's surname is indexed as 'Mane'; the register image would confirm 'Mara'."], [])
for pid in ("IWALSHMICHAEL", "IMARAMARGARET", MW):
    R[pid]["records"] = R[pid]["records"] + [B1845W]
for pid in ("IWALSHMICHAEL", "IMARAMARGARET"):
    R[pid]["bio"] = R[pid]["bio"].replace("so the couple were living in the parish from at least 1840.", "and a daughter Bridget on 4 February 1845, so the couple were living in the parish from at least 1840 to 1845.")
R[MW]["checks"] = [c.replace("A Bridget, daughter of Michael and Margaret Walsh, was baptised there on 4 February 1845; her entry should confirm whether the mother was a Mara.",
  "Their daughter Bridget was baptised there on 4 February 1845 (mother indexed as 'Mane', surely Mara). Three children of the couple in the parish, two years apart, with Mary between them, make the identification strong, though still short of proof.") for c in R[MW]["checks"]]
# Register images read (John McCarthy): 1845 mother is "Mara"; 1840 entry leaves the child's name blank, sponsors appear to be Maras (second: Mary Mara)
R["IWALSHBRIDGET1845"]["bio"] = R["IWALSHBRIDGET1845"]["bio"].replace("Margaret Mara (indexed as 'Mane', a misreading of the same name)", "Margaret Mara (the register plainly reads 'Mara'; the index's 'Mane' is a misreading)")
R["IWALSHBRIDGET1845"]["checks"] = []
for pid in ("IWALSHMICHAEL", "IMARAMARGARET"):
    R[pid]["bio"] = R[pid]["bio"].replace("An earlier child of Michael Walsh and Margaret Mara was baptised at Ballyneale on 14 November 1840,",
      "An earlier child of theirs was baptised at Ballyneale on 14 November 1840 (the priest left the child's name blank), with godparents who seem both to have been Maras, one of them Mary Mara,")
R[MW]["checks"] = [c.replace("(mother indexed as 'Mane', surely Mara)", "(the register reads 'Mara')").replace("Three children of the couple", "Three children of the couple, the 1840 one with Mara godparents,") for c in R[MW]["checks"]]

# ---- Session of 10 December 2026: Fitzgerald / Gubbins / Byrne (Griffith's, 1901-11 census, civil indexes) ----
IG = "https://www.irishgenealogy.ie/view/?record_id="
GV = "https://griffiths.librariesireland.ie/record/"
def ig(label, rid): return {"label": label + " (irishgenealogy.ie index)", "url": IG + rid}
GV_MORT = {"label": "Griffith's Valuation, Mortlestown, parish of Particles, 1852: Maurice Fitzgerald jun. (Libraries Ireland)", "url": GV + "799842"}
GV_MORT_P = {"label": "Griffith's Valuation, printed page for Mortlestown (holdings 5a-5d)", "url": "https://griffiths.librariesireland.ie/page/163172?record=799842"}
GV_GRAIGUE = {"label": "Griffith's Valuation, Graigue, parish of Kilworth, 1852: Eugene Byrne (Libraries Ireland)", "url": GV + "301742"}
C1901_MORT17 = rec("1901 census return, Mortlestown house 17: Catherine Fitzgerald, Bridget Byrne, Catherine McCarthy (Form A)", "nai000986992")
D1878MF = ig("Death: Maurice Fitzgerald, 1878, Kilmallock, aged 74", "cide-6235750")
D1874MF = ig("Death: Maria Fitzgerald, registered 1874, Kilmallock, aged 63", "cidenc-355269")
D1872MF = ig("Death: Maurice Fitzgerald, 1872, Kilmallock, aged 80", "cide-7335197")
D1879EB = ig("Death: Eugene Byrne, 1879, Fermoy, aged 73", "cide-6204801")
D1924KF = ig("Death: Katherine Fitzgerald, 1924, Kilmallock, aged 79", "cide-2728958")
D1928BB = ig("Death: Bridget Byrne, 1928, Kilmallock, aged 76", "cide-1649777")
D1906RG = ig("Death: Robert Gubbins, 1906, Tipperary, aged 82", "cide-4871821")
D1891HG = ig("Death: Hanora Gubbins, 1891, Mallow, aged 68", "cide-3783514")
P1926JGF = {"label": "England & Wales probate calendar 1926: James Gubbins Fitzgerald of Dudley House, Beddington (Ancestry)", "url": "https://www.ancestry.com.au/discoveryui-content/view/5121749:1904"}

addk("I262553311972", """
Maurice (Mauritius) Fitzgerald was born about 1804, probably in the parish of Knockainey, Co. Limerick, and married Mary Teresa Gubbins at Bulgaden in July 1830. Over the next 25 years they had about sixteen children, born between 1830 and 1855 and mostly at Ardpatrick, among them Maurice (1840), the great-great-grandfather of John McCarthy.

Griffith's Valuation, printed for this part of Limerick in 1852, shows how substantial the family was. "Maurice Fitzgerald, jun." held a house, office and 33 acres at Mortlestown directly from the Court of Chancery, which was then administering the landlord's estate. He also held a second, larger holding of 182 acres with a house and offices, listed as vacant, and between them the two were valued at £140 a year, among the largest farms in the townland. On his land lived a second, older "Maurice Fitzgerald" in a house and office, and Ellen Walsh in a house and garden. The "jun." means there was a senior Maurice Fitzgerald alive in 1852, very probably his father living on the family farm.

Maurice died in 1878, his death registered at Kilmallock with his age as 74. His son Maurice farmed at Mortlestown after him, and his son William was still farming there in 1901 and 1911.
""", [GV_MORT, GV_MORT_P, D1878MF], [
  "The senior Maurice Fitzgerald of 1852 is not yet identified. A Maurice Fitzgerald died in the Kilmallock district in 1872 aged 80; he would fit as an older relative, though if he was this Maurice's father the ages (born about 1792 and 1804) are very close. His death register entry (irishgenealogy.ie image) should give his townland.",
  "His own parents are unknown. The tree names his birthplace as Knockainey ('Knockany and Patrickswell') without a source."], [])

addk("I262553311877", """
Mary Teresa Gubbins was born about 1810, a daughter of William Gubbins and Margaret Madden, whose family was baptised at Bulgaden near Kilmallock. She married Maurice Fitzgerald at Bulgaden in July 1830 and spent her married life at Mortlestown in Ardpatrick, where in 1852 the Fitzgeralds held more than 200 acres. She bore about sixteen children; one of her sons was named James Gubbins Fitzgerald, keeping her family's name alive.

She died on 31 December 1873. Her death was registered at Kilmallock early in 1874, under the name Maria Fitzgerald, aged 63, which fits a birth about 1810.

Several of her brothers and sisters are recorded in other members' trees as emigrants to the United States: Joseph, James and Catherine to Chicago, Edward to Morris, Illinois, and John to the California gold country, where he is said to have died at Jackson, Amador County, in 1884. Her brother Robert stayed in Ireland and became an auctioneer in Tipperary Town; a Robert Gubbins died in the Tipperary district in 1906, aged 82.
""", [D1874MF, D1906RG], [
  "The emigrant brothers and sisters rest on other members' trees, not on records attached here. Their dates are uncertain: Catherine and Fannie are both given the same death date (3 May 1916) in Chicago, which is probably a copying error, and Find a Grave gives James M. Gubbins of Chicago a birth year of 1827 rather than 1834."], [])

addk("I262553312164", """
William Gubbins was the father of Mary Teresa Gubbins, who married Maurice Fitzgerald of Mortlestown in 1830. He and his wife Margaret Madden had their children baptised at Bulgaden, near Kilmallock, from about 1818 to the 1830s. The tree gives his death as 27 April 1864 at Emly, Co. Tipperary.
""", [], [
  "His death is not yet confirmed. The only William Gubbins death indexed for 1864 in this area is in the Kilmallock district aged 50, which is too young for a man whose children were born from about 1818. Civil death registration began in 1864, so the entry should be findable on irishgenealogy.ie under Tipperary or Kilmallock if the date is right."], [])

addk("I262553312166", """
Margaret Madden was the wife of William Gubbins and the mother of Mary Teresa Gubbins (born about 1810). Two of her sons, Joseph and James, carried Madden as a middle name. The tree records her death in 1868 at Ballinacurra, in the parish of Kilbreedy, near Kilmallock.
""", [], [
  "No death of a Margaret Gubbins is indexed on irishgenealogy.ie for 1864-72, so the 1868 date and place need a source."], [])

addk("I262553311260", """
Eugene Byrne was born about 1806 and farmed at Graigue, just outside Kilworth, Co. Cork. The tithe applotment of 1828 lists him with 123 acres, the second largest holding in the townland (tithe acres were usually the larger Irish acre).

Griffith's Valuation (1852) shows him holding a house, offices and 43 acres at Graigue from Messrs Aylmer and Twiste, valued at £54 5s, with good land valued at more than £1 an acre. Five cottages on his holding were let to David Finn, Margaret McNamara, James Hanlon, John Gearan and Daniel Fenton, probably labourers who worked his farm.

His daughter Kate married Maurice Fitzgerald of Mortlestown in 1870, and his daughter Bridget, who never married, later lived with Kate at Mortlestown. Eugene died at Kilworth on 25 August 1879; the death was registered at Fermoy with his age as 73.
""", [GV_GRAIGUE, D1879EB, C1901_MORT17], [
  "The fall from 123 acres in 1828 to 43 in 1852 may partly reflect different acres (Irish acres in the tithe, statute acres in Griffith's), but he may also have given up land during the Famine years.",
  "His wife is not known. The Kilworth Catholic registers, which begin in 1829, should show the baptisms of Kate (about 1847) and Bridget (about 1852-59) with their mother's name."], [])

# Kate Byrane: 1901 household, sister Bridget, the 1911 'Kate McCarthy' resolved, death index
KB = "I262552326857"
R[KB]["bio"] = R[KB]["bio"].rstrip() + "\n\n" + (
  "On census night 1901, six years a widow, she was living in her own house at Mortlestown as \"Catherine Fitzgerald\", 50, an annuitant, "
  "born in Co. Cork, who could read and write and spoke Irish and English. With her were her unmarried sister Bridget Byrne, also an annuitant, "
  "and her three-year-old granddaughter Catherine McCarthy (Kathleen, Norah's eldest daughter). Kathleen was also entered on her parents' return "
  "in Kilfinane that night, so she was counted twice. Her brother-in-law William Fitzgerald was farming in the same townland. Her death in 1924 was registered "
  "at Kilmallock as Katherine Fitzgerald, aged 79.")
R[KB]["records"] = R[KB]["records"] + [C1901_MORT17, D1924KF, D1928BB]
R[KB]["checks"] = [c for c in R[KB]["checks"] if not c.startswith("In that return the woman is entered under the surname McCarthy")
                   and not c.startswith("Her mother is not yet known.")] + [
  "The 1911 return lists the mother-in-law as Kate McCarthy, 64, born in Co. Cork. Thomas McCarthy's own mother was born in Co. Limerick (1901 census), so this is Kate Fitzgerald née Byrne entered under the household's surname. Resolved.",
  "Her sister Bridget Byrne very probably died in the Kilmallock district in 1928, aged 76 (index only; her age in 1901 was 42, so the ages disagree by several years).",
  "Her mother is not yet known. The Kilworth Catholic baptism registers (from 1829) should name her."]

KD = "I262552335905"
R[KD]["checks"] = [c for c in R[KD]["checks"] if not c.startswith("The 1911 return at Mortlestown")]

R["I262552326856"]["bio"] = R["I262552326856"]["bio"].rstrip() + "\n\n" + (
  "He grew up on one of the largest farms in Mortlestown: in 1852 his father, also Maurice, held over 200 acres there. His brother William was still "
  "farming in Mortlestown in 1901 and 1911, and another brother, James Gubbins Fitzgerald, was probably the \"J. G. Fitzgerald\" who witnessed his "
  "wedding in 1870.")
R["I262552326856"]["records"] = R["I262552326856"]["records"] + [GV_MORT, D1878MF]

addk("I262553312188", """
James Gubbins Fitzgerald was born at Mortlestown, Ardpatrick, in December 1850, one of the youngest sons of Maurice Fitzgerald and Mary Teresa Gubbins, and carried his mother's surname as his middle name. He was very probably the "J. G. Fitzgerald" who witnessed his brother Maurice's marriage at Mallow in 1870.

He later settled in England. When he died on 7 May 1926 he was living at Dudley House, Beddington, Surrey, south of Croydon. Probate was granted in London on 8 June 1926 to the National Bank Limited, and his estate came to £5,771 8s 11d, a considerable sum. A bank acting as executor suggests he had no wife or children to act for him.
""", [P1926JGF], [
  "His career in England is not yet known. The 1881-1911 England censuses should find him; he does not appear under the obvious search terms, so he may be indexed as 'J. G.' or with a mis-spelt surname."], [])

addk("I262552335783", """
Kathleen (Catherine, "Kitty") McCarthy was born in Co. Limerick on 6 April 1898, the eldest daughter of Thomas Patrick McCarthy and Norah Fitzgerald. On census night 1901, aged three, she was counted twice: as "Kitty E." with her parents above the shop in Kilfinane, and as "Catherine McCarthy, granddaughter" in her grandmother Kate Fitzgerald's house at Mortlestown. In 1911 she was 12 and living with the family at Mortlestown.

She later moved to England and died at Finchley, London, on 6 March 1963.
""", [C1901_MORT17, rec("1901 census return, Kilfinane Town (Form A)", "nai000986463")], [
  "Her life in England (marriage, if any, and occupation) is not yet researched; the England and Wales indexes for 1920-63 should find her."], [])

# ---- Death registers read by John McCarthy, 10 Dec 2026 ----
D1878MF["label"] = "Death: Maurice Fitzgerald, 17 May 1878, Mortlestown, Ardpatrick; widower, 74, farmer; informant William Fitzgerald, present at death (register read by John McCarthy)"
D1879EB["label"] = "Death: Eugene Byrne, 25 Aug 1879, Kilworth; married, 73, farmer; informant John Byrne, present at death (register read by John McCarthy)"
D1928BB = ig("Death: Bridget Byrne, 2 Nov 1927 (registered Feb 1928), Kilfinane; spinster, 76, daughter of a farmer; informant Thomas P. McCarthy, grand-nephew (register read by John McCarthy)", "cide-1649777")
D1872MF_X = ig("Death: Maurice Fitzgerald, 20 Oct 1872, Killacolla, Rockhill; widower, 80, labourer (register read by John McCarthy) - not this family", "cide-7335197")
D1864WG = ig("Death: William Gubbins, 20 Sep 1864, Parish of Dromin; married, 50, farmer; informant his brother James Gubbins (register read by John McCarthy) - probably not this William", "cide-8661408")

MF = "I262553311972"
R[MF]["bio"] = R[MF]["bio"].replace(
  "Maurice died in 1878, his death registered at Kilmallock with his age as 74.",
  "Maurice died at Mortlestown on 17 May 1878, a widower aged 74, after three months of 'general debility'. His son William, who was with him when he died, registered the death.")
R[MF]["checks"] = [c for c in R[MF]["checks"] if not c.startswith("The senior Maurice Fitzgerald of 1852")] + [
  "The senior Maurice Fitzgerald of 1852 is not yet identified. The Maurice Fitzgerald who died in the Kilmallock district in 1872 aged 80 is ruled out: he was a labourer at Killacolla, Rockhill, not a farmer at Mortlestown. The senior Maurice may have died before civil registration began in 1864."]
R[MF]["records"] = [r for r in R[MF]["records"] if "cide-7335197" not in r["url"]]

EB = "I262553311260"
R[EB]["bio"] = R[EB]["bio"].replace(
  "Eugene died at Kilworth on 25 August 1879; the death was registered at Fermoy with his age as 73.",
  "Eugene died at Kilworth on 25 August 1879, aged 73, after three months' illness with an ulcerated stomach. He was still married, so his wife outlived him. The death was registered by John Byrne, who was with him when he died, very probably a son.")
R[EB]["checks"] = R[EB]["checks"] + ["John Byrne, the informant at his death in 1879, is probably a son; nothing yet confirms it."]

KB = "I262552326857"
R[KB]["records"] = [r for r in R[KB]["records"] if "cide-1649777" not in r["url"]] + [D1928BB]
R[KB]["checks"] = [c for c in R[KB]["checks"] if not c.startswith("Her sister Bridget Byrne very probably died")]
R[KB]["bio"] = R[KB]["bio"].rstrip() + (
  " Her sister Bridget outlived her: she died at Kilfinane on 2 November 1927, aged 76, and her death was registered by her grand-nephew Thomas P. McCarthy, Kate's grandson, who was with her when she died.")

addk("IBYRNEBRIDGET", """
Bridget Byrne was a daughter of Eugene Byrne, a farmer at Graigue, Kilworth, Co. Cork, and the younger sister of Kate Byrne, who married Maurice Fitzgerald of Mortlestown. She was very probably the Bridget Byrne who witnessed Kate's wedding at Mallow in 1870.

She never married. In 1901 she was living with her widowed sister at Mortlestown, Ardpatrick, both of them described as annuitants, so both had an income of their own. She later lived at Kilfinane with Kate's McCarthy grandchildren, and died there on 2 November 1927, aged 76, of a cerebral haemorrhage. Her death register calls her a spinster and a farmer's daughter; the informant was her grand-nephew Thomas P. McCarthy, who was with her when she died.
""", [C1901_MORT17, D1928BB], [
  "Her age is inconsistent: 42 in 1901 (born about 1859) but 76 at her death in 1927 (born about 1851). The Kilworth Catholic baptism register would settle it."], [])

WG = "I262553312164"
R[WG]["records"] = R[WG]["records"] + [D1864WG]
R[WG]["checks"] = [
  "His death is not yet found. Only two William Gubbins deaths were registered in Ireland in 1864: an infant at Tipperary, and a farmer of the parish of Dromin, near Bruff, who died on 20 September 1864 aged 50 (the figure may read 60), his brother James Gubbins registering it. Even at 60 that man was born about 1804, too young to be the father of Mary Teresa (born about 1810), so the tree's date of 27 April 1864 at Emly is unsupported. He may have died before civil registration began in 1864.",
  "The Dromin farmer is still worth keeping in mind: a William with a brother James fits the family's names, and the Gubbinses of Dromin and Bulgaden may be one family."]

addk("I262552337659", """
Tom (Thomas) McCarthy was born in Co. Limerick about 1906, a son of Thomas Patrick McCarthy and Norah Fitzgerald. He was five at the 1911 census at Mortlestown, and was seven when his father died in 1913. He was very probably the "Thomas P. McCarthy" who, in November 1927, was with his great-aunt Bridget Byrne when she died at Kilfinane and registered her death.

The family's photographs include a hurling team and a marriage licence for Tom and his wife Christine. He emigrated to the United States, and died on Long Island, New York, on 14 June 1968.
""", [rec("1911 census return, Mortlestown (Form A, p.1)", "nai002734412"), D1928BB], [
  "The 'Thomas P.' who registered Bridget Byrne's death could in principle be another McCarthy grandson of Kate, but Tom is the only Thomas in the family; the middle initial (P) is not yet confirmed for him.",
  "His emigration, his marriage to Christine, and his US records (passenger list, naturalisation, 1940 and 1950 censuses) are not yet researched."], [])

# ---- Eugene Byrne's family: Glanworth & Ballindangan baptisms and the 1911 census (Ancestry hints, 10 Dec 2026) ----
def anc(label, rid): return {"label": label + " (Ancestry index)", "url": "https://www.ancestry.com.au/search/collections/61039/records/" + rid}
B1850 = anc("Baptism: Bridget Byrnes, 14 Sep 1850, Glanworth and Ballindangan; father Eugene, mother Bridget Callaghan", "6127752")
B1845 = anc("Baptism: Catharina Byrne, 12 Feb 1845, Glanworth and Ballindangan, of Gortnahown; father 'Ed', mother Bridget Callaghan", "6126788")
B1838 = anc("Baptism: John Byrne, 11 Jan 1838, Glanworth and Ballindangan; father Eugene", "6124858")
B1839 = anc("Baptism: Alicia Burn, 4 Nov 1839, Glanworth and Ballindangan; father Eugene", "6125319")
B1841 = anc("Baptism: David Burn, 30 Jun 1841, Glanworth and Ballindangan; father Eugene", "6125771")
B1849 = anc("Baptism: Margaret Byrne, 4 Apr 1849, Glanworth and Ballindangan; father Eugene", "6127569")
C1911_KILLALLY = rec("1911 census return, Killally East, Kilworth, house 3: David Barry, physician, and his aunt Bridget Byrne (Form A)", "nai001933369")

R[EB]["bio"] = R[EB]["bio"].replace(
  "His daughter Kate married",
  "Eugene's wife was Bridget Callaghan. Their children were baptised in the neighbouring Catholic parish of Glanworth and Ballindangan: John (1838), Alice (1839), David (1841), Catherine (1845), Margaret (1849) and Bridget (1850). In 1845 the family was living at Gortnahown, a townland in Glanworth parish, a few miles west of Kilworth; by 1852 they were farming at Graigue.\n\nHis daughter Kate married")
R[EB]["bio"] = R[EB]["bio"].replace("very probably a son.", "his eldest son, baptised in 1838.")
R[EB]["records"] = R[EB]["records"] + [B1838, B1839, B1841, B1845, B1849, B1850]
R[EB]["checks"] = [c for c in R[EB]["checks"] if not c.startswith("His wife is not known") and not c.startswith("John Byrne, the informant")] + [
  "The 1828 tithe entry at Graigue may be a different Eugene Byrne, since the family was living at Gortnahown in Glanworth parish in 1845. Griffith's for Glanworth parish (about 1851) would show whether he still held land there.",
  "John Byrne, the 1879 informant, is taken to be the son baptised in 1838; the death register does not state the relationship."]

R[KB]["bio"] = R[KB]["bio"].replace("was born at Kilworth, Co. Cork, about 1847,",
  "was very probably the Catharina Byrne baptised at Glanworth, Co. Cork, on 12 February 1845, a daughter of Eugene Byrne and Bridget Callaghan of Gortnahown (her age at death, 79, fits 1845),") if "was born at Kilworth, Co. Cork, about 1847," in R[KB]["bio"] else R[KB]["bio"]
R[KB]["records"] = R[KB]["records"] + [B1845]
R[KB]["checks"] = [c for c in R[KB]["checks"] if not c.startswith("Her mother is not yet known")] + [
  "Her baptism is matched by name, parents and age only: the 1845 entry gives the father as 'Ed' rather than Eugene. Her mother, Bridget Callaghan, is named in her sister Bridget's 1850 baptism."]

BB = "IBYRNEBRIDGET"
R[BB]["bio"] = """
Bridget Byrne was baptised at Glanworth, Co. Cork, on 14 September 1850, the youngest known child of Eugene Byrne and Bridget Callaghan, who later farmed at Graigue, Kilworth. She was the younger sister of Kate Byrne, who married Maurice Fitzgerald of Mortlestown, and very probably the Bridget Byrne who witnessed Kate's wedding at Mallow in 1870.

She never married. In 1901 she was living with her widowed sister at Mortlestown, Ardpatrick, both described as annuitants, with incomes of their own. By 1911 she was back near Kilworth, keeping house at Killally East for her nephew Dr David Barry, 45 and unmarried, a physician and surgeon. He was the son of one of her sisters, so Alice or Margaret Byrne married a Barry.

She later lived at Kilfinane with Kate's McCarthy grandchildren, and died there on 2 November 1927, aged 76, of a cerebral haemorrhage. Her death register calls her a spinster and a farmer's daughter; the informant was her grand-nephew Thomas P. McCarthy, who was with her when she died.
"""
R[BB]["records"] = [B1850, C1901_MORT17, C1911_KILLALLY, D1928BB]
R[BB]["checks"] = [
  "Her age in 1901 (42) is about eight years too young; her baptism (1850), the 1911 census (61) and her death (76) agree.",
  "Dr David Barry of Killally East (born about 1866) is not yet placed: his mother was one of Bridget's sisters, probably Alice (1839) or Margaret (1849). A Barry–Byrne marriage in the Fermoy or Mitchelstown area in the early 1860s would settle it."]
R[KB]["bio"] = R[KB]["bio"].replace("of Gortnahown (her age at death, 79, fits 1845), a daughter of Eugene Byrne of Kilworth. She married",
  "of Gortnahown, who later farmed at Graigue, Kilworth (her age at death, 79, fits 1845). She married")

# ---- Registers read by John McCarthy, 10 Dec 2026 (evening) ----
B1845["label"] = "Baptism: Catharine, 12 Feb 1845, Glanworth and Ballindangan, of Gortnahowne; father 'Ed.' Byrne, mother Bridget Callaghan; sponsors probably Thomas Ryan and Kate Rice (register read by John McCarthy)"
R[KB]["checks"] = [c for c in R[KB]["checks"] if not c.startswith("Her baptism is matched by name")] + [
  "Her baptism is matched by mother's name, place and age: the 1845 register itself gives the father as 'Ed.' Byrne (read by John McCarthy), an abbreviation not usual for Eugene. Mother Bridget Callaghan and the townland Gortnahowne fit Eugene's family, and no other Byrne–Callaghan couple appears in the parish, so it is kept as probable."]

R[EB]["bio"] = R[EB]["bio"].replace(
  "Their children were baptised",
  "Their eldest known daughter, Hannah, married Timothy Barry, a farmer at Ballylegan near Kilworth; their son David, born there on 23 August 1866, became a physician and surgeon. The younger children were baptised")
R[EB]["bio"] = R[EB]["bio"].replace("John (1838), Alice (1839)", "John (1838), Alice (1839)")

addk("I262553311262", """
Hannah Byrne was a daughter of Eugene Byrne, a farmer of Graigue, Kilworth, Co. Cork, and a sister of Kate Byrne (Mrs Maurice Fitzgerald of Mortlestown). She married Timothy Barry, a farmer at Ballylegan, near Kilworth. Their son David was born at Ballylegan on 23 August 1866, his birth registered by his father a week later, with the mother entered as "Hanna Barry, formerly Byrne".

David became a doctor: in 1911 he was a 45-year-old physician and surgeon, unmarried, living at Killally East, Kilworth, with his aunt Bridget Byrne keeping house for him.
""", [rec("1911 census return, Killally East, Kilworth, house 3 (Form A)", "nai001933369")], [
  "Her baptism is not among the Glanworth entries for Eugene and Bridget Byrne (1838-50), so she may have been born before 1838, or baptised in Kilworth; her mother is therefore not confirmed as Bridget Callaghan.",
  "The Barry-Byrne marriage (probably early 1860s, Kilworth or Fermoy) and the rest of the Barry children are not yet traced."], [])

addk("IBARRYDAVID1866", """
David Barry was born on 23 August 1866 at Ballylegan, near Kilworth, Co. Cork, the son of Timothy Barry, a farmer, and Hannah Byrne. His mother's sister Kate was the great-great-grandmother of John McCarthy, so David was a first cousin of Norah Fitzgerald.

He qualified in medicine through the Royal College of Physicians and Surgeons. In 1911 he was 45, single, and practising from Killally East, Kilworth, where his aunt Bridget Byrne, then 61, kept house for him.
""", [rec("1911 census return, Killally East, Kilworth, house 3 (Form A)", "nai001933369")], [
  "His medical career (qualification year, appointments, death) is not yet researched; the Medical Directory and Irish newspapers would give it."], [])

R["IONEILLEDMUND"]["bio"] = """
Edmund O'Neill is named as the father of Kate O'Neill when she married Michael Ahern at Youghal in January 1868.

He was very probably the Edmond O'Neill, farmer, who died at Ballycrenane, in the parish of Ballymacoda about eight miles west of Youghal, on 7 August 1889, aged 80, after four weeks' illness with apoplexy (a stroke). He was still married, so his wife outlived him. His son Philip O'Neill of Mount Belle, who was with him when he died, registered the death.

A Catholic baptism records a son Philip born to Edmund Neile and Mary McCarthy, with Philip Neile and Margaret McCarthy as sponsors; the clerk first wrote the names the wrong way round and corrected them. That makes Mary McCarthy very probably his wife, and Kate's mother.
"""
R["IONEILLEDMUND"]["checks"] = [
  "The link between Kate's father and the Ballycrenane farmer rests on the name, the district and Ancestry hints, not on a record naming both. Kate's own baptism (about 1846, probably in the Ballymacoda or Youghal Catholic registers) would settle it.",
  "In the 1868 marriage register his occupation was read as possibly 'labourer'; in 1889 he was a farmer.",
  "The parish and date of Philip's baptism are not yet recorded here."]
R["IONEILLEDMUND"]["records"] = R["IONEILLEDMUND"].get("records", []) + [
  {"label": "Death: Edmond O'Neill, 7 Aug 1889, Ballycrenane; married, 80, farmer; informant Philip O'Neill, son (register read by John McCarthy; irishgenealogy.ie, Youghal district)", "url": "https://www.irishgenealogy.ie/search/?church-or-civil=civil&firstname=Edmond&lastname=O%27Neill&location=Youghal&yearStart=1889&yearEnd=1889&event-death=1"}]

R[MF]["checks"] = R[MF]["checks"] + [
  "Ancestry suggests an 'Ellen Drake' (born about 1792, died 1872 at Clonakilty, wife of a Thomas Fitzgerald) as his mother, from one member's tree. It does not fit: Clonakilty is in west Cork, and the 1852 valuation points to a father named Maurice. Rejected unless new evidence appears."]
R[EB]["bio"] = R[EB]["bio"].replace("Their eldest known daughter, Hannah, married", "His daughter Hannah, probably the eldest, married")

# ---- Edmund O'Neill's family at Ballycarnane, Killeagh (10 Dec 2026, late) ----
GV_BALLYCARNANE = {"label": "Griffith's Valuation, Ballycarnane, parish of Killeagh, printed 1853: Edward O'Neill, 41a 2r 9p from John Courtney (Libraries Ireland)", "url": GV + "334069"}
GV_BALLYCARNANE_P = {"label": "Griffith's Valuation, printed page for Ballycarnane (holding 5a)", "url": "https://griffiths.librariesireland.ie/page/54033?record=334069"}
C1901_BALLYCARNANE = {"label": "1901 census, Ballycarnane house 3, Killeagh: Philip O'Neill, 61, farmer, with wife Ellen and sons Michael and John (National Archives of Ireland)",
                      "url": "https://nationalarchives.ie/collections/search-the-census/census-record/#census_year=1901&id=6016793"}
B1839PH = anc("Baptism: Philip Neile, 8 Aug 1839, Killeagh; father Edmund Neile, mother Mary McCarthy", "6043067")
B1846MN = anc("Baptism: Mary Neile, 20 Feb 1846, Killeagh; father Edmund Neile, mother Mary McCarthy", "6044400")
B1850JO = anc("Baptism: James, Dec 1850, Killeagh; father Edmund O'Neile, mother Mary McCarthy; sponsors Michael [?] and Julia Neile (register read by John McCarthy; Ancestry indexes him as 'Geo?', father 'Edward')", "6045055")
M1868KO = anc("Marriage: Kate O'Neil and Michael Ahern, 26 Jan 1868, Youghal; her parents Edmond O'Neil and Mary McCarthy", "9271952")
M1874MA = anc("Marriage: Mary Anne O'Neill and William Moane, 25 Apr 1874, Youghal; her parents Edmond O'Neill and Mary McCarthy", "9272564")
FAG_EO = {"label": "Find a Grave memorial 282268823: Edmond O'Neill, d. 7 Aug 1889, The Hill Cemetery, Ballymacoda (no photograph)", "url": "https://www.findagrave.com/memorial/282268823"}
FAG_KA = {"label": "Find a Grave memorial 282268824: Kate O'Neill Ahern, d. 17 Aug 1891 [1892], The Hill Cemetery, Ballymacoda (no photograph)", "url": "https://www.findagrave.com/memorial/282268824"}
D1889EO = {"label": "Death: Edmond O'Neill, 7 Aug 1889, Ballycarnane; married, 80, farmer; informant Philip O'Neill, son, of Mount Belle (register read by John McCarthy; irishgenealogy.ie, Youghal district)",
           "url": "https://www.irishgenealogy.ie/search/?church-or-civil=civil&firstname=Edmond&lastname=O%27Neill&location=Youghal&yearStart=1889&yearEnd=1889&event-death=1"}

R["IONEILLEDMUND"]["bio"] = """
Edmund O'Neill, also written Edmond, Neile and sometimes Edward, farmed at Ballycarnane, a townland of about 160 acres just east of Killeagh village in east Cork, some eight miles west of Youghal. He was born about 1809.

He married Mary McCarthy, and their children were baptised in the Catholic parish of Killeagh: Philip in August 1839, Mary in February 1846 and James in December 1850. Kate, the ancestor, was born about 1846. When she married Michael Ahern at Youghal in 1868 the register named her parents as Edmond O'Neil and Mary McCarthy, and her sister Mary Anne married William Moane there in 1874 with the same parents named.

Griffith's Valuation, printed in 1853, lists him as "Edward O'Neill" holding a house, offices and 41 acres at Ballycarnane from John Courtney, valued at £40 a year. That was one of the larger farms in the townland, and a comfortable holding by the standards of post-Famine Imokilly. A Denis Ahern farmed next door.

He died at Ballycarnane on 7 August 1889, aged 80, after four weeks' illness with apoplexy (a stroke). He was still married, so Mary outlived him. His son Philip, who was with him when he died, registered the death. Find a Grave records his burial in The Hill Cemetery at Ballymacoda. Philip was still farming Ballycarnane in 1901.
"""
R["IONEILLEDMUND"]["records"] = [x for x in R["IONEILLEDMUND"]["records"] if not x["label"].startswith("Death: Edmond O'Neill")] + [
  D1889EO, GV_BALLYCARNANE, GV_BALLYCARNANE_P, M1868KO, B1839PH, B1846MN, B1850JO, M1874MA, C1901_BALLYCARNANE, FAG_EO]
R["IONEILLEDMUND"]["checks"] = [
  "Proven: Kate's 1868 marriage entry names her parents as Edmond O'Neil and Mary McCarthy, and the 1889 death, the 1853 valuation and the 1901 census all place this family at Ballycarnane.",
  "The 1889 register's place, read at first as 'Ballycrenane' near Ballymacoda, is Ballycarnane in Killeagh parish (the tithe books spell it Ballycrenane). 'Mount Belle', Philip's address, is Mountbell, the next townland west.",
  "Not him: the Edmond O'Neill of Kilcraheen and Barnfield, Ightermurragh (Griffith's 1853; tithe 1833 'Kilcurriheen', an Ancestry hint), who was probably the Edmund Neile whose wife was Mary Halloran (a daughter Ellen baptised at Ballymacoda in 1837). A Mary Halloran was his neighbour at Barnfield.",
  "Another Ancestry tree gives his birth as 30 Sep 1810 at Ferry, Aghada, son of Philip O'Neill and Catherine Henebry. No baptism has been found to support it. Naming his eldest son Philip, and a Philip Neile standing sponsor in 1839, would fit a father named Philip.",
  "Kate's own baptism (about 1846) has not been found in the Killeagh index; it may be unindexed or under another spelling.",
  "Find a Grave's memorials for him and Kate were added together, with no photograph. A headstone photograph would show who else is named on the stone.",
  "When Mary McCarthy died (after 1889, before 1901) is not yet found."]

addk("IMCCARTHYMARY_ON", """
Mary McCarthy was the wife of Edmund O'Neill, a farmer at Ballycarnane near Killeagh, Co. Cork, and the mother of Kate O'Neill (Mrs Michael Ahern of Youghal). Her name is given in the baptisms of her children at Killeagh (Philip 1839, Mary 1846 and James 1850) and in the marriages of her daughters Kate (1868) and Mary Anne (1874) at Youghal.

She was still living when Edmund died in August 1889, but she was not in Philip's household at Ballycarnane in 1901.
""", [M1868KO, B1839PH, B1846MN, B1850JO, M1874MA], [
  "Her own baptism and parents are unknown. A Margaret McCarthy, godmother to Philip in 1839, may have been her sister or mother.",
  "Her death between 1889 and 1901 (Youghal registration district) is not yet found under O'Neill or Neill."], [])

addk("IONEILLPHILIP", """
Philip O'Neill, the son of Edmund O'Neill and Mary McCarthy, was baptised at Killeagh on 8 August 1839. His godparents were Philip Neile and Margaret McCarthy, probably a grandfather and an aunt or grandmother. In the register the clerk first wrote the child's and father's names the wrong way round, then struck them through and swapped them.

In 1889 he was living at Mountbell (then written Mount Belle), next to his father's farm, and he was with Edmund when he died. He probably married Ellen Kelleher in 1873; the civil index has a Philip O'Neill marrying in Youghal district that year. By 1901 he had the farm at Ballycarnane himself: a 61-year-old farmer who spoke Irish and English, with his wife Ellen, 55, and their sons Michael (23) and John (21), both working the farm. He was Kate O'Neill's brother.

He died at Ballycarnane on 14 August 1911, aged 72, after a month's heart failure. He was by then a widower, so Ellen had died in the previous ten years. His son John, who was with him, registered the death. He was buried at Killeagh.
""", [B1839PH, D1889EO, C1901_BALLYCARNANE], [
  "Ellen's maiden name, Kelleher, and the 1873 marriage come from Ancestry index hints (Catholic baptisms of their children; civil marriage index) not yet read in full.",
  "Ellen died between the 1901 census and August 1911; her death (Youghal district, probably as Ellen O'Neill) is not yet found.",
  "The 1911 census (2 April) would show the household a few months before his death, and whether Ellen was still alive then."], [])
D1911PO = {"label": "Death: Philip O'Neill, 14 Aug 1911, Ballycarnane; widower, 72, farmer; informant John O'Neill, son (register read by John McCarthy; irishgenealogy.ie, Youghal district, no. 218)",
           "url": "https://www.irishgenealogy.ie/search/?church-or-civil=civil&firstname=Philip&lastname=O%27Neill&location=Youghal&yearStart=1911&yearEnd=1911&event-death=1"}
R["IONEILLPHILIP"]["records"].append(D1911PO)

addk("IONEILLMARYANNE", """
Mary Anne O'Neill, daughter of Edmond O'Neill and Mary McCarthy, married William Moane in the Catholic church at Youghal on 25 April 1874. She was a younger sister of Kate O'Neill. She was probably the Mary baptised at Killeagh on 20 February 1846, daughter of Edmund Neile and Mary McCarthy.
""", [M1874MA, B1846MN], [
  "The 1846 Killeagh baptism is only probably hers: the record gives Mary, not Mary Anne.",
  "Kate's 1868 marriage was witnessed by a Mary Jane O'Neill. She may be this Mary Anne under a different second name, or a cousin.",
  "'Moane' may be the indexer's reading of Mohan or Moan; the civil marriage entry (Youghal, 1874) would confirm the spelling."], [])

addk("IONEILLJAMES1850", """
James, son of Edmund O'Neile and Mary McCarthy, was baptised at Killeagh in December 1850 by Mr Power; his godparents were a Michael whose surname is hard to read and Julia Neile, probably a relative of his father. Ancestry's index misreads the entry, giving the child as "Geo?" and the father as "Edward". Another researcher's tree gives Edmund and Mary McCarthy a son James, born at Killeagh on 1 December 1850 and died at Kinsale on 1 October 1922.
""", [B1850JO], ["The day of the month is cut off at the page edge in the copy read; the baptisms around it run from 3 to about 10 December.",
  "Leads from Ancestry hints, not yet checked: a James O'Neil who married Bridget Gleeson, and a James O'Neill of Kinsale whose son sailed to New York."], [])

R["IONEILLKATE"]["records"] = R["IONEILLKATE"]["records"] + [M1868KO, FAG_KA]
R["IONEILLKATE"]["checks"] = R["IONEILLKATE"]["checks"] + [
  "Her parents are confirmed by the Catholic index of her 1868 marriage: Edmond O'Neil and Mary McCarthy. Her family farmed at Ballycarnane, Killeagh; her brother Philip was baptised there in 1839 and her sister Mary in 1846, but her own baptism is not yet found.",
  "Find a Grave lists Kate O'Neill Ahern, died 17 August 1891, at The Hill Cemetery, Ballymacoda, where her father is buried. The day and month match her civil death (17 Aug 1892), so the year is probably a transcription slip."]

# ---- The Lyndons (Lindens) of Gortrush, Fiddown (10 Dec 2026, evening) ----
NAIC = "https://nationalarchives.ie/collections/search-the-census/census-record/#census_year="
GV_GORTRUSH = {"label": "Griffith's Valuation, Gortrush, parish of Fiddown, printed 1850: William, Charles, John and George Linden, tenants of the Earl of Bessborough (Libraries Ireland)", "url": GV + "716931"}
GV_GORTRUSH_P = {"label": "Griffith's Valuation, printed page for Gortrush (holdings 1-5)", "url": "https://griffiths.librariesireland.ie/page/147023?record=716931"}
M1860ML = ig("Civil marriage: Ralph Kennington and Margaret Lynden, Fiddown, 29 Mar 1860; her father John Lyndon", "cima-3298951")
M1868ML = {"label": "Civil marriage: William Proctor (29, son of John Proctor) and Mary Lynden (23, daughter of John Lynden), Fiddown, 19 Feb 1868 (FamilySearch transcription)", "url": "https://www.familysearch.org/ark:/61903/1:1:QGV8-RBJK"}
M1846CL = {"label": "Civil marriage: William Norwood and Catherine Lynden (daughter of Richard Lynden), Fiddown, 11 Feb 1846 (irishgenealogy.ie index; father from FamilySearch)", "url": IG + "cima-3169585"}
M1847EL = ig("Marriage: William Norwood (26, farmer, son of William Norwood) and Ellen Linden (29, daughter of Robert Linden, farmer), both of Gortrush, Fiddown Church, 16 Feb 1847; witnesses John and Charles Lynden (register read by John McCarthy)", "cima-3177028")
D1878JL = ig("Death: John Lynden, 28 May 1878, Gortrush; married, 64, farmer; informant Ellen Lynden, present at death (register read by John McCarthy)", "cide-6757992")
C1901JL = {"label": "1901 census, Gortrush house 6, Fiddown: John Lyndon, 44, farmer, Church of Ireland, with his sisters Sarah Williams and Annie Keeffe and nephew Joseph Doherty", "url": NAIC + "1901&id=6860354"}
C1911JL = {"label": "1911 census, Gurtrush house 10, Fiddown: John Lyndon, 54, farmer, single, Church of Ireland, with his sister Ann, 56", "url": NAIC + "1911&id=3395011"}
C1901WL = {"label": "1901 census, Gortrush house 12: William Lyndon, 80, widowed farmer, Roman Catholic, with Edmond, Ellen and Stasia (a separate, Catholic family)", "url": NAIC + "1901&id=6860381"}

addk("I262557480178", """
John Lyndon (also written Linden and Lynden) farmed at Gortrush, a townland in Fiddown parish, Co. Kilkenny, just north-east of Fiddown village and about two miles from Piltown. The whole townland belonged to the Earl of Bessborough, whose seat, Bessborough House, stood nearby.

When Griffith's Valuation of the parish was printed in 1850, four Linden households held about 110 acres of Gortrush between them: William (31 acres), Charles (28), John (24) and George (26), each with a house and farm buildings, in holdings so alike that they look like a family farm divided among brothers. John's holding was valued at £27 5s a year.

He was the father of Margaret, who married Ralph Kennington in Fiddown Church on 29 March 1860, and of Mary, who married William Proctor there on 19 February 1868. Both registers describe him as a farmer of Gortrush. He died at Gortrush on 28 May 1878, aged 64, after a week's pneumonia. His wife Ellen, who could not write and signed with her mark, was with him and registered the death.

The family were Church of Ireland. His daughter Sarah married John Henry Williams, a gardener of Knocktopher, in Piltown Church in December 1877, with her sister Anne as a witness; the register names her father as John Lyndon, farmer, of Gortrush. Sarah's brother John, born about 1857, kept the farm: in 1901 and 1911 he was a bachelor farmer at Gortrush with his sister Ann, and in 1901 Sarah (then Mrs Williams), a sister recorded as Annie Keeffe and a nephew, Joseph Doherty, were also in the house. A separate, Roman Catholic Lyndon family, headed by William Lyndon (1819-1903), lived at Gortrush too.

**Probable parents.** John was very probably a son of **Richard Lyndon, cabinet maker**, and **Sarah Taylor**:
- **1811.** Richard's father **Thomas Lyndon** and **Richard Lyndon senior**, farmers of Gurtrush, made marriage articles for Richard, then a cabinet maker in Waterford, and Sarah Taylor of Silverspring. On the marriage they made over their interest in about 20 acres of Gurtrush, held by lease from the Earl of Bessborough, together with the houses, stock and farming tools.
- **1846.** Richard's daughter **Catherine**, of Gurtrush, married William Norwood. Her father was entered as "Richard Lynden, cabinet maker", and **George Lynden** was a witness.
- **1850.** Griffith's Valuation shows four Linden farms at Gortrush, held by William, Charles, John and George. They look like the shares of one family's farm.
- **John's own family.** John was born about 1814 and farmed there, and he named a daughter Sarah.

No record names his parents outright, so this is probable, not proven.

**Tybroughney.** The earliest Lyndon found on the estate was a **John Lyndon** who, with Richard Furness, held the whole townland of **Tibberaghny (Tybroughney)**, 210 acres in Iverk, before Lord Duncannon re-let it in October 1737. The townland is the one around Tybroughney Castle, about 5 km west of Gortrush. He is probably an earlier member of the same family, but nothing yet links him to Thomas and Richard.

**Marriage, probably 1834.** The surviving index of marriage licence bonds for the Diocese of Ossory, which includes Fiddown, lists **John Lynden and Eleanor James, 1834**. Ellen is a common form of Eleanor, and his wife in 1878 was Ellen, so this is very probably his marriage. That would make Ellen's maiden name James. The bonds themselves were burnt in 1922; only the index survives, and it gives no place. Another John Lyndon took out a licence to marry Sarah Daniel in 1838. Since Ellen was John's widow, that is probably a different John, though the Daniels of Raheenarran were neighbours of the Kenningtons.

**The Lyndons of Gortrush before him.** The family were long-standing tenants of the Ponsonbys (Viscounts Duncannon, later Earls of Bessborough):
- **1737.** A John Lyndon was a previous occupier of land at Tibberaghny, next to Fiddown, which Lord Duncannon let to Robert Elliott.
- **1811.** Richard Lyndon senior and Thomas Lyndon, both farmers of Gurtrush, signed marriage articles for **Richard Lyndon junior, cabinet maker of Waterford, son of Thomas**, who was marrying Aphra Taylor of Silverspring. The deed notes that the Earl of Bessborough had earlier leased Gurtrush to the Lyndon family.

The Ossory licence index also lists these Lyndon marriages:
- **1765.** John Lyndon and Alice Clifford.
- **1807.** John Lyndon and Mary Cosgrave.
- **1816.** Jane Lyndon and Arthur John Goffe.
- **1827.** Susanna Lyndon and Richard Egan.
- **1832.** Charles Lyndon and Maria Carroll. This is probably the Charles who held 28 acres at Gortrush in 1850.
- **1836.** Anne Jane Lindon and Charles Dudgeon.

None of these records names John's parents. A John Lyndon who married in 1807 would fit as his father, since John was born about 1814 and carried the same name. That is only a possibility.
""", [GV_GORTRUSH, GV_GORTRUSH_P, M1860ML, M1868ML, D1878JL, C1901JL, C1911JL, M1846CL, M1847EL, C1901WL], [
  "His wife was Ellen (from his death register, 1878). Probably Eleanor James: Ossory marriage licence index, 'Eleanor James and John Lynden, 1834' (FamilySearch, Diocese of Ossory Marriage License Indexes 1691-1845, image 373). Probable, not proven: the bond, which would give residence, is lost. AncestryDNA ThruLines also suggests an 'Ellen' as the mother of Margaret's line. Ruled out: the Mary Lyndon who died at Piltown in 1876, aged 60, a farmer's wife (register read by John McCarthy).",
  "Parents probable, not proven: Richard Lyndon, cabinet maker, and Sarah Taylor (marriage articles 1811, memorial 439963; Catherine's marriage 1846). Proof would be a baptism (Fiddown registers before 1877 are lost) or a deed or will naming John as Richard's son. Check Ossory wills index and post-1858 will calendars for Richard Lyndon/Lynden of Gurtrush, and the tithe book for Gortrush. Another, weaker candidate: the John Lyndon who married Mary Cosgrave by Ossory licence in 1807. Next: the 1811 memorial image (vol. 636, p. 535) and the earlier Bessborough lease it recites; Ossory wills index; Bessborough estate rentals. The older Lindens of Gortrush also included Robert, whose daughter Ellen (29) married William Norwood in Fiddown Church in 1847 with John and Charles Lynden as witnesses, and Richard, whose daughter Catherine married another William Norwood there in 1846. John was probably a son of one of them; Ancestry suggests Richard.",
  "Another probable child: Eliza (Mrs Joseph Doherty, whose son Joseph was John junior's nephew; her children went to Ontario and the United States). 'Annie Keeffe' in 1901 may be Ann under a wrong surname.",
  "Probably a cousin, not a daughter: Sarah Anne Lyndon, born at Gortrush about 1848, single, Church of Ireland, living on dividends, a visitor in 1901 at 36 Newtown Road Lower, Waterford, in the house of Francis C. Cobbe, a brewery accountant, whose wife Elizabeth Mary was born at Piltown. John already had a daughter Sarah (Mrs Williams), so Sarah Anne probably belonged to one of the other Linden households at Gortrush.",
  "Ellen's death is not in the Carrick-on-Suir index between 1878 and 1901. Possible but unproven: Ellen Lynde, who died in the District Lunatic Asylum, Waterford, on 21 Sep 1879, aged 61 (born about 1818), sixteen months after John. The register (page 544, entries 156 and 162, read by John McCarthy) calls her a spinster, but both informants were officials and condition is often wrong in asylum entries. Against it: Fiddown is in Co. Kilkenny, whose district asylum was in Kilkenny city. The Waterford asylum's admission register (residence, marital status, next of kin) would settle it; ask Waterford City and County Archives. No Ellen Lyndon is in the petty sessions index for 1878-79.",
  "Not the same family: John Lyndon, customs pensioner of Piltown (died 1918), was a Roman Catholic, very probably the son of William Lyndon and Mary Reilly baptised at Templeorum in 1843."], [])

R["I262557103916"]["bio"] = """
Margaret Lyndon was born about 1839, the daughter of John Lyndon, a farmer at Gortrush, a townland on the Bessborough estate just north-east of Fiddown village. She married Ralph Kennington of Corloughan in Fiddown Church on 29 March 1860, and over twenty years had eleven children, including the twins Ellen and Margaret, born and baptised on 3 March 1877. In 1901 she was 60, the farmer's wife at Corloughan, and could read and write. She was buried on 17 March 1905, aged 66.

Her sister Mary married William Proctor in Fiddown Church in 1868 and had seven children, two of whom later settled in Ontario. Her sister Sarah married John Henry Williams in 1877. Her brother John, about eighteen years younger, still farmed at Gortrush in 1911 with their sister Ann, and was very probably the John Lyndon who witnessed the Kennington weddings in 1904. Her father died at Gortrush in 1878 with his wife Ellen, very probably Margaret's mother, beside him.
"""
R["I262557103916"]["records"] = R["I262557103916"]["records"] + [M1860ML, GV_GORTRUSH]

addk("ILYNDONMARY1845", """
Mary Lyndon (Lynden, sometimes Maria), a daughter of John Lyndon of Gortrush and a younger sister of Margaret Kennington, was born about 1845. On 19 February 1868, in Fiddown Church, she married William Proctor, a son of John Proctor; she was 23 and he 29.

They had at least seven children between 1868 and 1880: John, Robert, Sarah Agnes, Simon, Richard, Frances and Margaret. Robert and Sarah later married in Ontario, Canada. In 1911 Mary was living at Ballytobin, near Callan, Co. Kilkenny.
""", [M1868ML, {"label": "FamilySearch shared tree: Mary Lynden (GC3W-QYT), with her husband and children", "url": "https://www.familysearch.org/tree/person/details/GC3W-QYT"}], [
  "The children and the 1911 residence come from FamilySearch indexes and its shared tree, not yet checked against the registers."], [])

D1878JL_ = D1878JL
addk("ILYNDONELLEN", """
Ellen Lyndon was the wife of John Lyndon, a farmer at Gortrush, Fiddown, Co. Kilkenny. She was **probably born Eleanor James**: the Ossory marriage licence index lists "Eleanor James and John Lynden" in 1834. She was with him when he died of pneumonia on 28 May 1878 and registered the death, signing with her mark, so she could not write. She is very probably the mother of his children, from Margaret (born about 1839) to John (born about 1857), and the "Ellen" that AncestryDNA's ThruLines suggests as Margaret's mother.
""", [D1878JL], [
  "Maiden name probably James (Ossory licence index, 1834); not proven, since the bond itself is lost. Her birth and death are not yet found. She does not appear in the Carrick-on-Suir death index under Lyndon, Lynden or Linden between 1878 and 1901 (she was not in her son John's house in 1901). An Ellen Lynde who died in the Waterford District Lunatic Asylum on 21 Sep 1879, aged 61, may be her: the age fits and the date is sixteen months after John's death, but the register calls her a spinster. The asylum's admission register would settle it.",
  "That she was the mother of all John's children is an assumption: no baptism or birth record yet names the mother."], [])

M1877SL = ig("Marriage: John Henry Williams (gardener, Knocktopher, son of John Williams, farmer) and Sarah Lyndon (Gortrush, daughter of John Lyndon, farmer), Piltown Church, 19 Dec 1877; witnesses Alexander McKinley and Anne Lyndon (register read by John McCarthy)", "cima-2914185")
addk("ILYNDONSARAH", """
Sarah Lyndon, a daughter of John Lyndon of Gortrush and a younger sister of Margaret Kennington, married John Henry Williams, a gardener from Knocktopher, in Piltown Church on 19 December 1877. Her sister Anne was a witness. In 1901 she was 48, married, and back at Gortrush in her brother John's house.
""", [M1877SL, C1901JL], ["Her husband's later life, and whether they had children, is not yet traced."], [])
R["I262557480178"]["records"] = R["I262557480178"]["records"] + [M1877SL]

addk("ILYNDONTHOMAS1811", """
Thomas Lyndon was a farmer at Gurtrush (Gortrush), Fiddown, on the Earl of Bessborough's estate. On 15 May 1811 he and Richard Lyndon senior, also a farmer of Gurtrush, made marriage articles for Thomas's son **Richard**, a cabinet maker in Waterford, who was about to marry Sarah Taylor of Silverspring. On the marriage they made over to Richard their right in the farm of about 20 acres, held by lease from the Earl of Bessborough, "with their houses, household furniture, beds and bedding, stock, farming utensils".

The deed does not say how Richard senior was related to Thomas. He may have been his father or his brother.

The Lyndons had been tenants of the Ponsonbys, Viscounts Duncannon and later Earls of Bessborough, for a long time. In 1737 Lord Duncannon re-let the townland of Tibberaghny (Tybroughney), the land around Tybroughney Castle, "as Richard Furness and John Lyndon lately held the same". That John Lyndon may well have been a kinsman of Thomas, perhaps an ancestor, but no record joins them (see the 15 December 2026 search below).

**What the 1737 lease tells us about Tybroughney.**
- **The holding.** "Richard Furness and John Lyndon lately held" the whole townland of Tibrid (Tibberaghny), 210 plantation acres in the barony of Iverk.
- **The timing.** The new lease to Robert Elliott of Clonmore ran from 1 May 1737, so the Lyndon–Furness tenancy had ended by then. It was let for the lives of Edward Elliott "of said Tibrid", his son Richard, and John Elliott of Garrangibbon, at £42 a year.
- **The standing.** A joint tenancy of a whole townland at that rent was a substantial holding. John Lyndon was a large tenant farmer, or a middleman who sublet, not a cottier.
- **The likely end of the tenancy.** "Lately held" usually means a lease had expired or a tenant had died.

**Not there in 1659.** The 1659 "census" lists Tibraghny with 37 people, none English and all Irish, and no titulado. Colonel John Ponsonby held Kildalton ("Killmodaly"), the later Bessborough. No Lyndon appears anywhere in Co. Kilkenny. So the Lyndons came to Tybroughney between 1659 and the early 1730s, as tenants under the Ponsonbys. They were probably among the Protestant tenants that settler landlords brought in after the Restoration.
""", [], ["Thomas's own parents, wife and dates are unknown. A 'John Lyndon and Alice Clifford' took out an Ossory marriage licence in 1765; they could be Thomas's parents (unproven).",
  "Searched without result (11 Dec 2026): Registry of Deeds index (only memorial 62809 names a Lyndon at Tibrid); FamilySearch full text of the deed books for Tibrid, Tibberaghny, Furness and Lyndon in the 1700s (the machine reading of the early volumes is patchy); Phillimore's Ossory wills index to 1800 (no Lyndon wills in Ossory).",
  "To find the earlier Lyndon tenancy of Tybroughney: (1) a Ponsonby lease to Furness and Lyndon, probably 1700s-1720s, may be in the Registry of Deeds under Ponsonby/Duncannon as grantor (Grantors index on irishdeedsindex.net); (2) the 1659 'census' (Pender), Co. Kilkenny, barony of Iverk, Tibberaghny: free PDF from the Irish Manuscripts Commission (the online text copy stops before Kilkenny); (3) eighteenth-century Bessborough estate papers, privately held (enquiries via West Sussex Record Office).",
  "To prove Thomas > Richard > John: the Bessborough estate rentals 1826-1842 at the National Library of Ireland (MS 29,791 (1)-(17)) list the Kilkenny tenants year by year; the 1831 census extracts for the barony of Iverk (FamilySearch film 100158 item 63, DGS 7246482, selected surnames, images viewable only at a FamilySearch centre or affiliate library); the National Archives will calendars after 1858 for Richard (died 1864?) and John (died 1878)."], [])

addk("ILYNDONRICHARD1811", """
Richard Lyndon (Lynden) was a cabinet maker, the son of Thomas Lyndon, farmer of Gurtrush. In May 1811 he was living in the City of Waterford when his father and Richard Lyndon senior made the Gurtrush farm over to him on his intended marriage to Sarah Taylor of Silverspring, Co. Kilkenny, whose portion was £91.

He went back to Gurtrush. In 1846 his daughter Catherine, of Gurtrush, married William Norwood in Fiddown Church, and the register calls him "Richard Lynden, cabinet maker". He was very probably the father of John Lyndon of Gortrush (born about 1814) and of the other Lindens who shared Gortrush in 1850: William, Charles and George.
""", [], ["When he died is unknown; he is not in Griffith's Valuation of 1850, so he had probably died or handed the farm on by then.",
  "Children other than Catherine are inferred, not proven."], [])

addk("ITAYLORSARAH1811", """
Sarah Taylor of Silverspring, Co. Kilkenny, was the sister of John Taylor, a farmer there. Marriage articles of 15 May 1811 settled her marriage to Richard Lyndon, cabinet maker of Waterford, with a portion of £91. The volunteer index reads her name as "Aphra", but the register clearly says "a Sarah Taylor spinster". The clerk writes the capital S as he does in "Spinster" on the same line.
""", [], ["The marriage itself is not found, and her children are inferred: Catherine (born about 1820), and probably John Lyndon of Gortrush, who named a daughter Sarah."], [])

addk("ILYNDONCATHERINE1820", """
Catherine Lynden, of Gurtrush, daughter of Richard Lynden, cabinet maker, married William Norwood, a farmer of Gurtrush and son of John Norwood, in Fiddown Church on 14 February 1846. The marriage was by licence, and both were 26. The witnesses were John Norwood and George Lynden, probably her brother. The Norwoods had held part of Gurtrush since at least the 1780s.
""", [], ["Her children and later life are not yet traced."], [])

# ---- 12 Dec 2026: civil records for Percy Kennington and Catherine Kickham (parentage known to the family) ----
B1912RPK = ig("Civil birth: Richard (Percy) Kennington, 1 May 1912, Carrick-on-Suir district; mother's birth surname Kennington", "cibi-962718")
B1911CK = ig("Civil birth: Catherine Kickham, 11 Jul 1911, Youghal district; mother's birth surname Ahern", "cibi-1108527")
B1909RGM = ig("Civil birth: Robert Mc Carthy, 13 Feb 1909, Kilmallock district; mother's birth surname Fitzgerald", "cibi-923243")
M1941CK = ig("Civil marriage: Catherine Kickham and Robert McCarthy, 2 Sep 1941, Clogheen district", "cima-1377760")
R["I262552053010"]["records"] = R["I262552053010"].get("records", []) + [B1912RPK]
R["I262552053080"]["records"] = R["I262552053080"].get("records", []) + [B1911CK, M1941CK]
_unused_conflict = ["Conflict to resolve: the 1941 marriage register names Robert's father as 'John McCarthy, banker', but the 1911 census has Robert, 2, in the household of Thomas Patrick McCarthy and Norah at Mortlestown, and his civil birth index entry (13 Feb 1909, Kilmallock district, mother's birth surname Fitzgerald) fits Norah, who married Thomas Patrick in 1896. The 1941 entry is probably a slip, but the birth register entry names the father: read it (image: https://www.irishgenealogy.ie/files/civil/birth_returns/births_1909/01618/1648743.pdf)."] + R["I262552053082"].get("checks", [])
R["I262552053082"]["records"] = [B1909RGM] + R["I262552053082"].get("records", []) + [M1941CK]

# ---- 12 Dec 2026 (later): Kilfinane headstone, Robert's birth and death registers, Mary Teresa Coman ----
GR_KLFN78 = {"label": "McCarthy headstone, Kilfinane Old graveyard: John (d. 1887), Mary S. [Teresa] Coman (d. 1892), Thomas P. (d. 1913), Nora née Fitzgerald (d. 1945) (Historic Graves LI-KLFN-0078)", "url": "https://historicgraves.com/kilfinnane-old/li-klfn-0078/grave"}
D1967RGM = {"label": "Death: Robert Gerard McCarthy, 1 May 1967, 66 Main Street, Cashel, aged 58, bank manager (irishgenealogy.ie)", "url": IG + "cide-554148"}
M1887COMAN = ig("Marriage: William Coman and Mary T. McCarthy, 12 Jan 1887, Kilfinane chapel (Kilmallock district)", "cima-2397230")
D1892COMAN = ig("Death: Mary Teresa Coman, 1 Oct 1892, Main Street, Tipperary, aged 31", "cide-3839851")
for _pid in ["I262552336254", "I262552335905", "I262552053966", "I262552335782"]:
    if _pid in R: R[_pid]["records"] = R[_pid].get("records", []) + [GR_KLFN78]
R["IMCCMARYTERESA1861"] = {'bio': 'Mary Teresa McCarthy was born at Kilfinane, Co. Limerick, about 1861, a daughter of John McCarthy, merchant, and his wife Kate (Catherine Dillon), and an elder sister of Thomas Patrick McCarthy.\n\nOn 12 January 1887, aged 24, she married William Coman, a 25-year-old merchant from Tipperary and son of Patrick Coman, merchant, in the Catholic chapel at Kilfinane. Her husband\'s father and a Mary McCarthy were the witnesses.\n\nShe and William lived on Main Street, Tipperary, where he was a hardware merchant. She had suffered from Bright\'s disease (kidney disease) for three years when she died there on 1 October 1892, aged 31, after ten hours in a uraemic coma; William was with her. Her mother remembered her on the family headstone at Kilfinane as "her daughter Mary S. Coman", with the date 21 October and age 32.', 'records': [{'label': 'Marriage: William Coman and Mary T. McCarthy, 12 Jan 1887, Kilfinane chapel (Kilmallock district) (irishgenealogy.ie index)', 'url': 'https://www.irishgenealogy.ie/view?record_id=cima-2397230'}, {'label': 'Death: Mary Teresa Coman, 1 Oct 1892, Main Street, Tipperary, aged 31 (irishgenealogy.ie index)', 'url': 'https://www.irishgenealogy.ie/view?record_id=cide-3839851'}, {'label': 'McCarthy headstone, Kilfinane Old graveyard: John (d. 1887), Mary S. [Teresa] Coman (d. 1892), Thomas P. (d. 1913), Nora née Fitzgerald (d. 1945) (Historic Graves LI-KLFN-0078)', 'url': 'https://historicgraves.com/kilfinnane-old/li-klfn-0078/grave'}], 'checks': ['Children of William and Mary Teresa Coman (1887-1892), if any: Tipperary district births.', 'Where she is buried: the Kilfinane stone commemorates her, but she died in Tipperary.'], 'refs': []}
R["ICOMANWILLIAM1862"] = {'bio': 'William Coman, son of Patrick Coman, merchant, was a merchant in Tipperary town. He married Mary Teresa McCarthy of Kilfinane on 12 January 1887, when he was 25, and was a hardware merchant on Main Street, Tipperary, when she died there in October 1892.', 'records': [{'label': 'Marriage: William Coman and Mary T. McCarthy, 12 Jan 1887, Kilfinane chapel (Kilmallock district) (irishgenealogy.ie index)', 'url': 'https://www.irishgenealogy.ie/view?record_id=cima-2397230'}, {'label': 'Death: Mary Teresa Coman, 1 Oct 1892, Main Street, Tipperary, aged 31 (irishgenealogy.ie index)', 'url': 'https://www.irishgenealogy.ie/view?record_id=cide-3839851'}], 'checks': ['His later life and any second marriage are not traced.'], 'refs': []}
if "IMCCMARIA1857" in R:
    R["IMCCMARIA1857"]["checks"] = R["IMCCMARIA1857"].get("checks", []) + ["Her later life is unknown. The 'Mary S. Coman' on the family headstone was her younger sister Mary Teresa (born about 1861), not Maria: a second daughter named Mary suggests Maria may have died young."]
_r = R["I262552053082"]
for _x in _r["records"]:
    if _x["url"].endswith("cibi-923243"): _x["label"] = "Civil birth: Robert Gerald McCarthy, 13 Feb 1909, Kilfinane; father Thomas McCarthy, merchant; mother Nora formerly Fitzgerald (irishgenealogy.ie)"
_r["records"] = _r["records"] + [D1967RGM]
_r["bio"] = 'Robert Gerald McCarthy was born at Kilfinane, Co. Limerick, on 13 February 1909, the son of Thomas Patrick McCarthy, a shopkeeper and farmer, and Norah Fitzgerald. He appears as "Robert, 2" in the family\'s 1911 census return at Mortlestown, Ardpatrick, alongside his parents, his sister Kathleen, his brothers Tom and Patrick, the baby Nora and a grandmother.\n\nHis father died when Robert was four. He married Catherine Kickham, a Youghal-born woman whose family had moved to Enniscorthy, and their son Rory was born in Cork in 1944. Robert, by then a bank manager, died at his home, 66 Main Street, Cashel, Co. Tipperary, on 1 May 1967, aged 58; Catherine registered the death.\n\nFamily notes remember Robert as working in a bank, possibly the Royal Irish Bank. When he married Catherine Mary Kickham at St Mary\'s, Cahir, on 2 September 1941, he was a bank clerk living at Turner\'s Cross, Cork. The marriage register names his father as "John McCarthy, banker", but his birth register settles it: his father was Thomas McCarthy, merchant (John was his grandfather\'s name).'
_r["checks"] = ["Death notices in the Limerick Leader, Nationalist (Clonmel) or Irish Independent, May 1967 (Irish Newspaper Archives; NLI reading room free access); his bank's staff records (he was a clerk in Cork in 1941 and a manager in Cashel by 1967)."]
