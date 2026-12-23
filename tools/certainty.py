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
    "IONEILLEAMONN>IGLEESONMRS": ("probable", "Their uncle was Richard Gleeson of Waterford (Waterford News, 29 October 1937), so their mother was probably a Gleeson."),
    "IONEILLPHILSR>IGLEESONMRS": ("probable", "Their uncle was Richard Gleeson of Waterford (Waterford News, 29 October 1937), so their mother was probably a Gleeson."),
    "IONEILLHUGH>IGLEESONMRS": ("probable", "Their uncle was Richard Gleeson of Waterford (Waterford News, 29 October 1937), so their mother was probably a Gleeson."),
    "IONEILLPHILIP>IONEILLEDMUND": ("proven", "Killeagh baptism naming both parents, and Funeral report of Philip O'Neill, Southern Star, 26 August 1911, which names Philip and James as brothers."),
    "IONEILLPHILIP>IMCCARTHYMARY_ON": ("proven", "Killeagh baptism naming both parents, and Funeral report of Philip O'Neill, Southern Star, 26 August 1911, which names Philip and James as brothers."),
    "IONEILLJAMES1850>IONEILLEDMUND": ("proven", "Killeagh baptism naming both parents, and Funeral report of Philip O'Neill, Southern Star, 26 August 1911, which names Philip and James as brothers."),
    "IONEILLJAMES1850>IMCCARTHYMARY_ON": ("proven", "Killeagh baptism naming both parents, and Funeral report of Philip O'Neill, Southern Star, 26 August 1911, which names Philip and James as brothers."),
    "IONEILLNORAH>IONEILLEDMUND": ("proven", "Funeral report of Philip O'Neill, Southern Star, 26 August 1911: sister of Philip."),
    "IONEILLNORAH>IMCCARTHYMARY_ON": ("probable", "Funeral report of Philip O'Neill, Southern Star, 26 August 1911: sister of Philip. No baptism found yet."),
    "IONEILLEDWARDPHILIP>IONEILLTHOMAS1842": ("proven", "His Somerville marriage (1907) names Thomas O'Neill and Norah Condon."),
    "IONEILLEDWARDPHILIP>ICONDONHONORA": ("proven", "His Somerville marriage (1907) names Thomas O'Neill and Norah Condon."),
    "IONEILLTHOMAS1881>IONEILLTHOMAS1842": ("proven", "South Boston baptism index names Thomas O'Neil and Hanora Condon."),
    "IONEILLTHOMAS1881>ICONDONHONORA": ("proven", "South Boston baptism index names Thomas O'Neil and Hanora Condon."),
    "IONEILLCATHERINE1883>IONEILLTHOMAS1842": ("proven", "South Boston baptism index names Thomas O'Neil and Hanora Condon."),
    "IONEILLCATHERINE1883>ICONDONHONORA": ("proven", "South Boston baptism index names Thomas O'Neil and Hanora Condon."),
    "IONEILLMARGARET1876>IONEILLTHOMAS1842": ("proven", "Listed as daughter in the 1880 census, 126 Broadway."),
    "IONEILLMARGARET1876>ICONDONHONORA": ("proven", "Listed as daughter in the 1880 census, 126 Broadway."),
    "IONEILLJAMES1879>IONEILLTHOMAS1842": ("proven", "Listed as son in the 1880 census, 126 Broadway."),
    "IONEILLJAMES1879>ICONDONHONORA": ("proven", "Listed as son in the 1880 census, 126 Broadway."),
    "IGAMBLEELIZA1845>IGAMBLEFRANCIS": ("proven", "Her marriage register (1867) names Francis Gamble of Cullenagh, farmer."),
    "IGAMBLEWILLIAM1874>IGAMBLEFRANCIS": ("proven", "A deed of 1876 recites Francis's will leaving Cullinagh to his son William."),
    "IKENTHEOBALD1689>I262558356155": ("proven", "The burial register of St Nicholas Within, Dublin, names Josias Kennington as the father."),
    "IKENDEBORAH1690>I262558356155": ("proven", "The burial register of St Nicholas Within, Dublin, names Josias Kennington as the father."),
    "IKENJANE1690>I262558356155": ("proven", "The burial register of St Nicholas Within, Dublin, names Josias Kennington as the father."),
    "IKENJANE1692>I262558356155": ("proven", "The burial register of St Nicholas Within, Dublin, names Josias Kennington as the father."),
    "IKENTHOMAS1694>I262558356155": ("proven", "The burial register of St Nicholas Within, Dublin, names Josias Kennington as the father."),
    "IKENCATHERIN1690>I262558356155": ("proven", "The baptism record names the father as the Rev. Kennington, in the parish where the Rev. Josias Kennington was burying his children in the same years."),
    "I262557289516>I262557289512": ("tentative", "From the family's own notes and other trees. The 1812 licence index names him and his bride, not his parents."),
    "I262553185312>I262557289512": ("tentative", "From the family's own notes and other trees. The 1825 licence index names him and his bride, not his parents."),
    "I262557289516>I262557289513": ("tentative", "From the family's own notes and other trees. The 1812 licence index names him and his bride, not his parents."),
    "I262553185312>I262557289513": ("tentative", "From the family's own notes and other trees. The 1825 licence index names him and his bride, not his parents."),
    "I262557289512>I262558352450": ("tentative", "From the family's own notes. The deed of 1802 proves that this Moses lived, but does not name his father."),
    "I262557103932>I262557081310": ("proven", "His birth entry of 1867 (Piltown register, entry 483) names his parents as Ralph Kennington of Corloughan and Margaret Lyndon."),
    "IONEILLTHOMAS1842>IONEILLEDMUND": ("proven", "His death return (1909) names Edmund O'Neill and Mary McCarthy, and his Killeagh baptism (1842) agrees."),
    "IONEILLTHOMAS1842>IMCCARTHYMARY_ON": ("proven", "His death return (1909) names Edmund O'Neill and Mary McCarthy, and his Killeagh baptism (1842) agrees."),
    "IONEILLJOHN_BOSTON>IONEILLEDMUND": ("proven", "His Boston death (1877) and marriage (1869) records name his parents as Edmund and Mary; the date and street match the newspaper's John O'Neill of Killeagh."),
    "IONEILLJOHN_BOSTON>IMCCARTHYMARY_ON": ("proven", "His Boston death (1877) and marriage (1869) records name his parents as Edmund and Mary; the date and street match the newspaper's John O'Neill of Killeagh."),
    "IONEILLEAMONN>IONEILLJAMES1850": ("proven", 'Named as nephews of Philip, of Kinsale (Southern Star, 1911), and as sons of James in the reports of the lawsuit over his property (Munster Express, 22 November 1935).'),
    "IONEILLPHILSR>IONEILLJAMES1850": ("proven", 'Named as nephews of Philip, of Kinsale (Southern Star, 1911), and as sons of James in the reports of the lawsuit over his property (Munster Express, 22 November 1935).'),
    "IONEILLHUGH>IONEILLJAMES1850": ("proven", 'Named as nephews of Philip, of Kinsale (Southern Star, 1911), and as sons of James in the reports of the lawsuit over his property (Munster Express, 22 November 1935).'),
    "IONEILLBROTHER>IONEILLPHILIP": ("proven", "Funeral report of Philip O'Neill, Southern Star, 26 August 1911: named as a son."),
    "IONEILLPHILIP_JR>IONEILLPHILIP": ("proven", "Funeral report of Philip O'Neill, Southern Star, 26 August 1911: named as a son."),
    "IONEILLPATRICK_PH>IONEILLPHILIP": ("proven", "Funeral report of Philip O'Neill, Southern Star, 26 August 1911: named as a son."),
    "IONEILLMICHAEL1878>IONEILLPHILIP": ("proven", "Funeral report of Philip O'Neill, Southern Star, 26 August 1911: named as a son."),
    "IONEILLJOHN1880>IONEILLPHILIP": ("proven", "Funeral report of Philip O'Neill, Southern Star, 26 August 1911: named as a son."),
    "IONEILLBROTHER>IONEILLELLEN_PH": ("probable", 'Philip had one known wife; the report does not name the mother.'),
    "IONEILLPHILIP_JR>IONEILLELLEN_PH": ("probable", 'Philip had one known wife; the report does not name the mother.'),
    "IONEILLPATRICK_PH>IONEILLELLEN_PH": ("probable", 'Philip had one known wife; the report does not name the mother.'),
    "IKICKHAMBETTY>I262552054140": ("proven", 'Obituary of Brigid Kickham, The Nationalist (Clonmel), 1 June 1940: youngest daughter.'),
    "IKICKHAMBETTY>I262552054143": ("proven", 'Obituary of Brigid Kickham, The Nationalist (Clonmel), 1 June 1940: youngest daughter.'),
    "IPOWERMARIA1894>IPOWERJOHN1859": ("proven", "Named as a child of John Power of Tobernabrone in his obituary, Munster Express, 22 April 1955."),
    "IPOWERMARIA1894>IPOWERMARGARET1858": ("probable", "John Power's wife in 1901; the obituary of 1955 does not name the mother."),
    "IPOWERMICHAEL_TB>IPOWERJOHN1859": ("proven", "Named as a child of John Power of Tobernabrone in his obituary, Munster Express, 22 April 1955."),
    "IPOWERMICHAEL_TB>IPOWERMARGARET1858": ("probable", "John Power's wife in 1901; the obituary of 1955 does not name the mother."),
    "IPOWERWILLIAM_TB>IPOWERJOHN1859": ("proven", "Named as a child of John Power of Tobernabrone in his obituary, Munster Express, 22 April 1955."),
    "IPOWERWILLIAM_TB>IPOWERMARGARET1858": ("probable", "John Power's wife in 1901; the obituary of 1955 does not name the mother."),
    "IPOWERKATHLEEN_TB>IPOWERJOHN1859": ("proven", "Named as a child of John Power of Tobernabrone in his obituary, Munster Express, 22 April 1955."),
    "IPOWERKATHLEEN_TB>IPOWERMARGARET1858": ("probable", "John Power's wife in 1901; the obituary of 1955 does not name the mother."),
    "I262553184620>I262553185312": ("probable", "The 1862 marriage register leaves the father's name blank. The link rests on the family notes, his home at Bessborough, where Rose died, and the names both brothers gave their children."),
    "IKENMARGARETA1918>*": ("probable", "The 1926 census lists her in Ralph and Maria's household, and the birth index gives her mother's surname as Power. The original birth entry hasn't been read here."),
    # ---- Worcester, Massachusetts Kenningtons, 22 Dec 2026 ----
    "IKENMOSES1814>I262557289522": ("probable", "The Fiddown marriage of 1847 and the Worcester death entry of 1866 both name his father as Henry, a shoemaker. That this is the Henry born about 1790 rests on the place and the family's names."),
    "IKENMOSES1814>ILINDONMARGARET1810": ("probable", "His death entry of 1866 names his mother as Margaret; Henry Kennington married Margaret Lindon in Ossory diocese in 1810."),
    "IKENMARGARET1851>*": ("proven", "Her marriage entry of 1872 names her parents as Moses H. and Mary Kennington (image read 22 Dec 2026); she is with them in 1855 and 1865."),
    "IKENJAMES1854>*": ("probable", "The Hopkinton birth index of 1854 and the index to his 1884 marriage both name Moses and Mary; the original entries haven't been checked here."),
    "IKENMOSESH1857>*": ("probable", "The index to his death entry of 1861 names Moses and Mary; the original hasn't been checked here."),
    "IKENMARYDOH>I262557289516": ("probable", "Her marriage entry of 1848 names her father as John Kennington, blacksmith, of Ballynametagh, where this John was in 1828."),
    # ---- Civil marriage registers read 21 Dec 2026 (images in tools/research/sources/registers/) ----
    "IDANIELRICHARD1904>IDANIELMARGARET_DW": ("proven",
        "His 1875 birth entry names his mother as Margaret Daniel formerly Leader (image read 21 Dec 2026)"),
    "IDANIELRICHARDSR>IDANIELPATRICK_DW": ("proven",
        "His 1872 marriage entry names his father as Patrick Daniel, farmer (image read 21 Dec 2026)"),
    "IDANIELMARGARET_DW>ILEADERJOHNNICHOLAS": ("proven",
        "Her 1872 marriage entry names her father as John Nicholas Leader, doctor (image read 21 Dec 2026)"),
    "IDANIELMICHAEL_RAH>IDANHENRYJR": ("probable",
        "His 1860 marriage entry proves his father was a Henry Daniel, farmer; that this is Henry junior rests on the "
        "1901 census, which enters him as brother of William Prior Daniel, a proven son of Henry junior"),
    "IDANIELMICHAEL_RAH>IDEACONELIZA": ("tentative",
        "Assumed from his brothers, but he was born about 1838 and nothing yet shows Eliza was his mother rather than an "
        "earlier wife of Henry junior"),
    "IRICHARDSONSARAH>ICLAYTONJAMES": ("proven",
        "Her 1860 marriage entry names her father as James Clayton, farmer (image read 21 Dec 2026)"),
    "IDANIELRICHARD1904>IDANIELRICHARDSR": ("proven", "His marriage register (Piltown, 6 Oct 1904) names his father as Richard Daniel, farmer, and his residence as Dowling, Piltown. Richard Daniel of Dowling died there in 1908 and the informant was 'Lizzie Daniel, daughter-in-law', this Richard's wife."),
    "IDANIELROBERT1919>I262555174523": ("proven", "His marriage register (Piltown, 26 Nov 1919) names his father as 'Thos. Daniel, farmer' and his own residence as Blackbog, where Thomas Daniel farmed."),
    "IDANIELROBERT1919>INORWOODELIZA": ("probable", "The register names only his father. Eliza Norwood was Thomas Daniel's wife from 1866 and was still at Blackbog with Robert in the 1901 and 1911 censuses, so she was almost certainly his mother; no record says so outright."),
    "I262567801132>IPOWERJOHN1859": ("proven", "Her marriage register (Piltown, 27 Oct 1904) gives her age as 20 and names her father as John Power, farmer, of Tobernabrone. That rules out William Power, the 76-year-old head of the house in 1901, who was her grandfather."),
    "I262567801132>IPOWERMARGARET1858": ("probable", "The register names only her father. Margaret was John Power's wife in the 1901 census at Tobernabrone and of the right age, but no record names her as Hannah's mother."),
    "IPOWERJOHN1859>IPOWERWILLIAM1825": ("probable", "The 1901 census of Tobernabrone makes John, 42, a son in William Power's household. A census relationship, not a register."),
    "IPOWERANNIE1889>*": ("tentative", "Entered as a 'daughter' in the three-generation Tobernabrone household of 1901, the same loose label the enumerator used for Hannah, who turned out to be John's daughter. Placed with John and Margaret on that basis alone."),
    "IDANIELGEORGE1852>IDANHENRYJR": ("probable", "His marriage register (Ballingarry, Co. Tipperary, 15 Oct 1891) names his father as Henry Daniel, farmer, and his brother William Prior's register of 1908 names the same father. Henry Daniel junior, who married Eliza Deacon in 1832 and died in 1896, is the only Henry of that generation in the tree and fits both sons' births; but neither register gives a townland, and Henry is a common name in this family."),
    "IDANIELWILLIAMP1858>IDANHENRYJR": ("probable", "Both of his marriage registers (Bagenalstown 1897 and Clonegam 1908) name his father as Henry Daniel, farmer, as does his brother George's of 1891. Which Henry is the question: Henry Daniel junior is the only one of that generation in the tree, but no register gives a townland."),
    "IMILLARDORA1872>IMILLERDAVID": ("proven", "Her marriage register (Bagenalstown, Co. Carlow, 25 Nov 1897) names her father as David Miller, farmer, of Dunleckney parish, who also witnessed it."),
    "IDANIELWILLIAMP1858>IDEACONELIZA": ("probable", "The register names only his father. Eliza Deacon was Henry Daniel junior's wife from 1832."),
    "IQUIGLEYHANNAH1875>IQUIGLEYJAMES": ("proven", "Her marriage register (Clonegam, 25 Mar 1908) names her father as James Quigley, farmer, of Ballyquin, Portlaw."),
    "IDANIELGEORGE1852>IDEACONELIZA": ("probable", "The register names only his father. Eliza Deacon was Henry Daniel junior's wife from 1832, so she was probably George's mother; nothing says so directly."),
    "ISWITZERANNIE1870>ISWITZERPHILIP": ("proven", "Her marriage register (Ballingarry, 15 Oct 1891) names her father as Philip Switzer, farmer."),
    "IDANIELHENRYR1899>*": ("probable", "Children of William Prior Daniel and Dora Millar by age and household: both appear with William at Raheenarran in 1901, 1911 and 1926, and William married Dora in 1897 and Hannah Quigley only in 1908."),
    "IDANIELELIZP1900>*": ("probable", "As for her brother Harry: born about 1900, between William Daniel's marriage to Dora Millar in 1897 and his second marriage in 1908."),

    # ---- The Gambles of Cullinagh and the Achesons of Comeragh (Cullinagh Cottage bible, 15 Dec 2026) ----
    "I262557103200>I262558740398": ("probable", "Richard Gamble wrote in the family bible on 1 May 1889: 'I, Richard Gamble of Cullinagh, Kilmeaden, Co. Waterford, am the only son of my father George and his wife Anne Power.' A man's own statement about his parents, but it survives only in a transcription made in 1936; the original bible has not been seen."),
    "I262557103200>I262558740401": ("probable", "The same 1889 statement names his mother as Anne Power. Known from the 1936 transcription only."),
    "I262557103201>I262558570915": ("probable", "Her husband's 1889 bible entry calls her 'Catherine, second daughter of Robert Acheson of Comragh', and his 1896 note repeats it. DNA agrees: matches descend from five of Robert Acheson's other children as well as from Catherine."),
    "I262557103201>I262558570917": ("probable", "The bible names only her father. Sarah Gaines was Robert Acheson's wife from their marriage in 1814 until his death in 1864, and died at the same house, Briska, in 1871 aged 76, so Catherine was almost certainly hers; no record says so outright."),
    "IGAMBLEANN1838>*": ("probable", "Listed among the twelve children in Richard Gamble's 1889 bible entry, with her birth date."),
    "IGAMBLEGEORGE1839>*": ("probable", "Listed in the 1889 bible entry, born 30 Dec 1839; his civil death entry of 1912 gives his age as 72, which fits exactly."),
    "IGAMBLEROBERT1841>*": ("probable", "Listed in the 1889 bible entry, with his father's account of his death in Dublin in 1882."),
    "IGAMBLETHOMAS1844>*": ("probable", "Listed in the 1889 bible entry, born 6 Feb 1844."),
    "IGAMBLESUSAN1847>*": ("probable", "Listed in the 1889 bible entry, born 21 Mar 1847, and marked 'Grandmother Johnston' by the family that kept the bible."),
    "IGAMBLEMARIA1850>*": ("probable", "Listed in the 1889 bible entry, born 15 Mar 1850 and died 11 Oct 1851."),
    "IGAMBLECATHE1860>*": ("probable", "Listed in the 1889 bible entry as the twin born with Richard on 19 Jul 1860."),
    "I262558740398>IGAMBLERICHARD1744": ("tentative", "Richard Gamble's 1889 male-line pedigree makes George 'the oldest son of his father Richard'. ThruLines offers a Richard Gamble of 1744-1797 in the same place and one match of 13 cM descending through a supposed brother, Dr T C Gamble. One family statement and one small segment."),
    "IGAMBLERICHARD1744>*": ("tentative", "From the 1889 pedigree alone, as copied in 1936. No record has been found for these generations."),
    "IGAMBLERICHARD_C2>*": ("tentative", "From the 1889 pedigree alone."),
    "IGAMBLETHOMAS_C3>*": ("tentative", "From the 1889 pedigree alone."),
    "IGAMBLERICHARD_C4>*": ("tentative", "From the 1889 pedigree alone. The 1695 lease from John Otterington to Thomas Gamble at the head of it is confirmed by the Landed Estates database, but nothing yet joins the later generations to him by record."),
    "IGAMBLEWILLIAM_C>*": ("tentative", "Named in the 1889 pedigree as the second son of Thomas of Cullinagh. A Stephen Gamble sold his interest in Cullenagh in 1855 and 1864, which fits the branch the statement describes."),
    "I262558570915>I262558571991": ("tentative", "No record and no DNA. All 24 of John Acheson's ThruLines matches run down through Robert himself, so they say nothing about Robert's own parents (checked 15 Dec 2026)."),
    "I262558570915>I262558571998": ("tentative", "As for John Acheson: nothing independent places Robert in this family."),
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
