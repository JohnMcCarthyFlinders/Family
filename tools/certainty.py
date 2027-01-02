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
    "IONEILLEDWARD1908>IONEILLEDWARDPHILIP": ("proven", "Boston death return, 23 May 1908, which gives his parents and their address, 31 Kingston Street, Somerville."),
    "IONEILLEDWARD1908>IOCONNORMARY1907": ("proven", "Boston death return, 23 May 1908, which gives his parents and their address, 31 Kingston Street, Somerville."),
    "I262557482028>I262557481718": ("probable", "In 1851 James held the 26 acres under the lease made to Charles in 1790, and had the house plot too, so he was very probably his son and heir."),
    "IRICEJAMES_TM>*": ("probable", "In 1849 James shared with John Rice what was probably Richard's farm of 1827. Other researchers name him as a son. No record states it."),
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
    "IBRISCOESHAYLEE>IBRISCOEJOSEPH1882": ("proven", "Known first-hand to the family; her brother Rivers's death notice (2018), from Harristown House, names her as his sister."),
    "IBRISCOESHAYLEE>IBARNESIDA": ("proven", "Known first-hand to the family."),
    **{f"{i}>{p}": ("proven", "Named as a child of Moses and Doreen (Dodie) Kennington in the report of her death, Munster Express, 27 April 1984.")
       for i in ("IKENJIMMD", "IKENTOMMD", "IKENROBERTMD", "IKENAILEENMD", "IKENSARAHMD", "IKENJANEMD", "IKENVIOLETMD", "IKENANNMD", "IKENELLENMD") for p in ("I262557654412", "IJONESDOREEN")},
    "I262557654412>*": ("proven", "1911 and 1926 census, Ballyglassoon: a son in James and Margaret (Maggie) Kennington's house. His marriage entry (Piltown, 25 February 1949) names his father as James Kennington, farmer."),
    "IKICKHAMJOHN1881>*": ("probable", "Son of the widow Catherine Kickham of Castlejohn in the 1901 and 1911 census. William Kickham of Castlejohn, who married Catherine Kelly at Tullahaught, Co. Kilkenny, died in July 1881, and the widow was born in Co. Kilkenny."),
    "IKICKHAMEDMOND1836>I262556942324": ("proven", "His marriage entry (9 February 1875) names his father as Laurence Kickham, farmer. The Ballingarry register places Laurence Kickham and Catherine Rice at Coolquill in 1839, where Edmond farmed."),
    "IKICKHAMEDMOND1836>I262557481475": ("probable", "The Callan baptism of 1836 (Edward, son of Laurence Kickham and Catherine Rice) fits his age and Kilkenny birthplace in the 1911 census. His age at marriage, 28, would make him younger."),
    "IKICKHAMCATHERINE1841>*": ("proven", "Ballingarry register, 10 June 1841: daughter of Laurence Kickham and Catherine Rice."),
    "I262557481482>*": ("proven", "Ballingarry register, 22 February 1838: daughter of Laurence Kickham and Catherine Rice."),
    "I262552579584>*": ("proven", "Ballingarry register, 3 May 1839: son of Laurence Kickham and Catherine Rice of Coolquill."),
    **{f"{i}>*": ("probable", "Ballyneale register (index): child of William and Catherine Kickham. The townland and the mother's surname have not been read.") for i in ("IKICKHAMBRIDGET1871", "IKICKHAMELLEN1875", "IKICKHAMLAURENCE1878W")},
    **{f"{i}>*": ("proven", "1901 census, Tarsna: listed as a son in Edmond (Edward) and Margaret Kickham's house, and a chief mourner at Margaret's funeral (The Nationalist, 25 April 1903).") for i in ("IKICKHAMLAURENCE1879", "IKICKHAMPATRICK1883")},
    "I262556942324>I262557482024": ("tentative", "No record names his father. He lived at Coolquill in 1839; Edmund Kickham farmed there in 1821 and had more than one son; both Laurence and James Kickham of Coolquill named a son Edward or Edmond; and Laurence's son Edmond later lived at Tarsna, part of Edmund's farm. He could be a nephew."),
    "IKICKHAMTHOMAS_CQ>I262557482024": ("proven", "Deed of 1 February 1821 (Registry of Deeds, no. 520376): Thomas is called the eldest son of Edmund Kickham of Coolquill."),
    "IKICKHAMLAURENCE1816>*": ("proven", "Record seen: Laurence Kickham, baptism, Mullinahone, 8 May 1816: Thos Kickham and Ellenor Neill."),
    "I262557482024>*": ("tentative", "From other people's trees. No record joins Edmund Kickham of Coolquill to the Kickhams of Kilvemnon."),
    "I262557481475>*": ("probable", "She married from Tullamaine in 1835 with John Rice as a witness, and Bridget Rice was sponsor to her daughter in 1838. John Rice of Tullamaine was a son of Richard Rice and Bridget Healy, says the registration of his death (Queensland, 1883). Other researchers make Catherine his sister. No record names her parents."),
    "IRICEJOHN1802>*": ("probable", "The Queensland death index (5 January 1883, no. 1297) names his parents as Richard Rice and Bridget Healy; the certificate itself has not been read."),
    "ILYNDONTHOMAS1811>*": ("probable", "The settlement of 3 April 1783 names Thomas and Richard Lyndon, farmers of Gurtrush, as sons of the late John Lyndon and his widow Mary. Thomas and Richard senior held the same farm in 1811, so he is very probably the same Thomas."),
    **{f"{i}>ILYNDONJOHN_GT": ("proven", "Record seen: the marriage settlement of 3 April 1783 calls him a son of the late John Lyndon of Gurtrush.") for i in ("ILYNDONRICHARDSR", "ILYNDONJOHN1783")},
    **{f"{i}>ILYNDONMARY_GT": ("probable", "The settlement of 3 April 1783 names Mary as the widow of John Lyndon and him as John's son. It does not say outright that she was his mother.") for i in ("ILYNDONRICHARDSR", "ILYNDONJOHN1783")},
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
    "IPOWERMICHAEL_TB>IPOWERMARGARET1858": ("proven", "The civil birth register gives the mother as Margaret Power, formerly Power, and the father as John Power of Tobernabrone."),
    "IPOWERWILLIAM_TB>IPOWERJOHN1859": ("proven", "Named as a child of John Power of Tobernabrone in his obituary, Munster Express, 22 April 1955."),
    "IPOWERWILLIAM_TB>IPOWERMARGARET1858": ("proven", "Census 1911: aged 8, son, in the household of John and Margaret Power at Tobernabrone."),
    "IPOWERKATHLEEN_TB>IPOWERJOHN1859": ("proven", "Named as a child of John Power of Tobernabrone in his obituary, Munster Express, 22 April 1955."),
    "IPOWERKATHLEEN_TB>IPOWERMARGARET1858": ("proven", "The civil birth register gives the mother as Margaret Power, formerly Power, and the father as John Power of Tobernabrone."),
    "I262553184620>I262553185312": ("probable", "The 1862 marriage register leaves the father's name blank. The link rests on the family notes, his home at Bessborough, where Rose died, and the names both brothers gave their children. A newspaper of 1900 calls him the brother of Richard the blacksmith, who was John's son, but John seems to have had another son Moses, in Indiana."),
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
    "IPOWERLIZZIE1895>*": ("proven", "Census 1901 and 1911: a child in the household of John and Margaret Power at Tobernabrone."),
    "IPOWERANNEHANNAH>IPOWERMICHAEL_BG": ("proven", "Her marriage in 1897 names her father as Michael Power, farmer, of Ballygowan, and the 1868 birth index agrees."),
    "IPOWERANNEHANNAH>IEGANHANNAH": ("probable", "Birth index, 8 September 1868: parents Michael Power and Hannah Egan. The register itself has not been read."),
    "IPOWERMARGARET1858>IPOWERMICHAEL_BG": ("probable", "Her marriage in 1881 names her father as Michael Power, farmer, and her home as Ballygown. That he was also Anne Hannah's father rests on the same name, trade and townland."),
    "IPOWERMARGARET1858>IEGANHANNAH": ("probable", "Follows from being Anne Hannah's sister. A John Egan witnessed her marriage and a Mary Egan lived with her in 1911."),
    "IPOWERJOHN1859>IPOWERWILLIAM1825": ("proven", "His marriage register, 20 September 1881, names his father as William Power, farmer."),
    "IPOWERANNIE1889>*": ("proven", "The civil birth register, 17 December 1888, names John Power of Tobernabrone and Margaret Power, formerly Power."),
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
    "I262557103200>I262558740398": ("proven", "Record seen: the renewal of 20 October 1816 (memorial 536962) calls him 'minor, son and heir at law of George Gamble, late of Cullinagh, deceased'. The bible says the same."),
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
    "I262558740398>IGAMBLERICHARD1744": ("probable", "The 1889 bible makes George the eldest son of a Richard. Other trees give Richard Gamble and Jane Cronyn, and a deed of 1786 shows that they married at Cullenagh. No record yet names George as their son."),
    "I262558740398>ICRONYNJANE": ("probable", "Jane Cronyn married Richard Gamble of Cullenagh in 1786, the year before George is said to have been born. Other trees name her as his mother."),
    "IGAMBLERICHARD1744>IGAMBLERICHARD_C2": ("tentative", "From the 1889 bible alone. The deeds name only one son Richard for Thomas, so the bible may count the same man twice."),
    "IGAMBLERICHARD_C2>IGAMBLETHOMAS_C3": ("proven", "Record seen: a lease of 26 October 1793 (memorial 304690) names Richard as the eldest son of Thomas Gamble."),
    "IGAMBLETHOMAS_C3>IGAMBLERICHARD_C4": ("proven", "Record seen: Richard Gamble's will of 31 December 1764 (memorial 217717) names Thomas as his eldest son."),
    "IGAMBLETHOMAS_C3>IGAMBLESUSANNA_C4": ("tentative", "Susanna was Richard's wife in 1746. She may have been a second wife."),
    "IGAMBLERICHARD_C4>IGAMBLETHOMAS_1695": ("proven", "Record seen: a deed of 26 May 1739 (memorial 67490) names Richard and William as sons of Thomas Gamble, late of Cullinagh."),
    "IGAMBLERICHARD_C4>IGAMBLEANN_1695": ("probable", "Ann was Thomas's wife in 1726. No record says outright that she was the mother of his sons."),
    "IGAMBLEWILLIAM_C>IGAMBLETHOMAS_1695": ("proven", "Record seen: a deed of 26 May 1739 (memorial 67490) names Richard and William as sons of Thomas Gamble, late of Cullinagh."),
    "IGAMBLEWILLIAM_C>IGAMBLEANN_1695": ("probable", "Ann was Thomas's wife in 1726. No record says outright that she was the mother of his sons."),
    "I262558570915>I262558571991": ("tentative", "No record and no DNA. All 24 of John Acheson's ThruLines matches run down through Robert himself, so they say nothing about Robert's own parents (checked 15 Dec 2026)."),
    "I262558570915>I262558571998": ("tentative", "As for John Acheson: nothing independent places Robert in this family."),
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
    # -- The Westcourt Rices, 2 Jan 2027. Everything above Richard of Tullamaine rests on family tradition.
    # The link from Richard to his unnamed father carries no colour: the parent is a placeholder, and placeholders are not rated. --
    "IRICEUNK_TM>IRICEEDMOND_WX": ("tentative", "The same tradition. The 1771 will of Patrick Rice of Attateenoe names nephews Richard and Laughlin Rice beside Robert of Westcourt, so Edmond probably had sons of those names, but no record joins either to Tullamaine."),
    "IRICEROBERT_WX>IRICEEDMOND_WX": ("probable", "Walsh (1966): the Westcourt farm 'was assigned to Robert Rice by his father Edmond Rice' in 1757. Patrick Rice's will of 1771 names Edmond as his brother and Robert as his nephew. The original deed has not been seen."),
    "IRICEEDMUND1762>IRICEROBERT_WX": ("probable", "Robert Rice's will of 21 September 1787 names his sons, Edmund among them, and every published life of Edmund names Robert as his father. The will itself is lost; what survives is Betham's abstract."),
    "IRICEEDMUND1762>ITIERNEYMARGARET_WX": ("probable", "Robert's will names his wife Margaret, and Walsh (1966) and Keogh (2007) both name Margaret Tierney as Edmund's mother. The will is lost and no baptism survives."),
    "ITIERNEYMARGARET_WX>ITEARNEYJOHN_MX": ("probable", "Walsh (1966) calls Edmund's mother 'a daughter of John Tierney of Maxtown', and Shelly reports the Callan stone of John Tearney of Westcourt as the monument of Edmund's grandparents. No record names her among his children."),
    "ITIERNEYMARGARET_WX>ITEARNEYMARGARET_MX": ("tentative", "The 1777 stone names Margaret as John's wife, and a daughter Margaret among the children buried with him. Robert Rice's wife Margaret was alive in 1787, so the two Margarets cannot both be the same woman, and nothing shows that John's wife was the mother of Edmund's mother."),
}

# ---- Review of every link, 23 Dec 2026. Each link was read against the evidence now on file:
# registers, the 1901, 1911 and 1926 censuses, obituaries and wills. These decisions replace
# reasons that the automatic rules had taken from the wrong person's record, and levels set
# before the newer evidence was added. See tools/research/confidence_review_23dec2026.md. ----
def _r(level, why, *keys):
    for k in keys: OVERRIDES[k] = (level, why)

def _both(level, why, *kids):
    for k in kids:
        for x in [x for x in OVERRIDES if x.startswith(k + ">")]: del OVERRIDES[x]
        OVERRIDES[k + ">*"] = (level, why)

# -- James 'the Ripper' and Maggie; Moses and Jane; Ralph and Margaret --
_both("proven", "1926 census, Ballyglassoon: a daughter in James and Margaret Kennington's house; Percy's obituary (Kilkenny People, 12 November 1993) names Jenny as his sister.", "IKENJAMIE1915")
_both("proven", "1926 census, Ballyglassoon: a daughter in James and Margaret Kennington's house. The burial register has her as Eleanor Violet, aged 19, The Avenue (30 March 1939), and the newspaper names James as her father.", "IKENELLEN1919")
_both("proven", "1926 census, Ballyglassoon: a daughter in James and Margaret Kennington's house; her marriage entry (1954) names her father as James, and Percy's obituary (1993) names her as his sister.", "IKENMARGARETNEWMAN")
_r("proven", "Record seen: his birth entry (Piltown, 20 March 1873) names his mother as Jane Kennington formerly Gamble.", "I262552727415>I262553185316")
_both("proven", "Record seen: her birth entry (Piltown, 1 November 1878) names Moses Kennington, Avenue, and Jane formerly Gamble; the baptism extract agrees.", "I262553185320")
_r("proven", "Record seen: her marriage entry (Piltown, 10 August 1897, in Jim Kennington's extracts) calls her daughter of Moses Kennington, farmer, The Avenue.", "I262553185319>I262553184620")
_r("probable", "Born in 1875, while Moses was married to Jane Gamble (1862 to 1884). Her marriage entry names only her father.", "I262553185319>I262553185316")
_both("probable", "Buried at Graigavine from The Avenue at an age that fits only Moses and Jane's family there: Richard and Eliza Kennington, the other couple at The Avenue, married in 1867. No birth entry read yet.", "I262553185322", "I262553185326", "I262553185318")
_both("probable", "A birth entry of 11 December 1869 for a son of Moses Kennington and Jane formerly Gamble has been read, and the baptism index has a Richard born that day. That he is the Richard of The Avenue buried in 1881 is very likely.", "I262553185317")
_r("probable", "Born after Moses the shoemaker took out a licence to marry Rose Deacon in 1825. No record names his mother.", "I262553184620>I262553185313")
_r("probable", "His marriage entry (1860) names his father as Moses, shoemaker, who took out a licence to marry Rose Deacon in 1825. No record read so far names his mother.", "I262557081310>I262553185313")
_r("probable", "Her marriage entry (1854) names her father as Moses, shoemaker, who took out a licence to marry Rose Deacon in 1825. No record names her mother.", "I262553185315>I262553185313")
_r("proven", "Record seen: his birth entry of 1867 (Piltown register, entry 483) names his mother as Margaret formerly Lyndon.", "I262557103932>I262557103916")
_r("proven", "Record seen: his marriage entry (Piltown, 25 November 1897, in Jim Kennington's extracts) calls him son of Ralph Kennington, farmer, Corlohan.", "I262557103933>I262557081310")
_r("probable", "Born about 1862, two years after Ralph married Margaret Lyndon. Her marriage entry (1888) names only her father.", "I262557103923>I262557103916")
_both("probable", "Buried at Graigavine from Corloughan, where Ralph and Margaret's was the only Kennington family. No birth entry read yet.", "I262557103929", "I262557480364")
_both("tentative", "Placed here by family knowledge and other trees. His burial at Graigavine in 1886 fits, but no record read so far names his parents.", "I262557103925")
_r("probable", "Ellen was John Lyndon's wife when he died in 1878, and Ellen Lyndon of Gurtrush was present when Margaret's daughter was born in 1871. The entry does not say how they were related.", "I262557103916>ILYNDONELLEN")
_r("probable", "Her marriage in Fiddown Church (19 February 1868) names her father as John Lynden; known from a transcription only.", "ILYNDONMARY1845>I262557480178")
_r("probable", "Ellen was John Lyndon's wife when he died in 1878. No record names her as the mother.", "ILYNDONMARY1845>ILYNDONELLEN", "ILYNDONSARAH>ILYNDONELLEN")
_both("proven", "His obituary makes him a native of Ballylegan, one of a large family, and an article of 1966 calls Dr David Barry his brother; David's birth register names these parents.", "IBARRYTHOMAS1879")
_both("proven", "Named as a brother in the obituary of William Barry of Ballylegan (Irish Examiner, 25 April 1959), who is with these parents in the 1901 and 1911 censuses.", "IBARRYJOHN_HURLER", "IBARRYJAMES_HURLER")
_both("proven", "1901 census (index), Kilfinnane town, house 186: at home with his parents Patrick H. and Maryanne McCarthy.", "IMCCHENRY1885", "IMCCTHOMASE1890", "IMCCJUSTIN1893", "IMCCDANIELP1897")
_both("proven", "1911 census (index), 84 Main Street, Kilfinane: son of Mary Anne McCarthy, widow; in 1926 he is in his brother Daniel's house.", "IMCCPATRICK1901")
_both("probable", "1901 census (index): Ellen, 70, a widow, is mother of the head of the house, Patrick H. Henry McCarthy's gravestone was put up by his wife Ellen, and it also names Patrick's son Thomas E. of Castle Farm.", "IMCCPATRICKHENRY1849", "IMCCTHOMASH1855")
_both("probable", "1901 and 1911 censuses (index), String, Glanworth: his brothers there have the names of the brothers at his funeral in 1947, Patrick, Timothy and Richard.", "IBARRYDAVID")
_both("proven", "1901 or 1911 census, or both, Ballylegan: son or daughter in Timothy and Hannah Barry's house. The 1911 return gives fifteen children of the marriage.", "IBARRYEUGENE1871", "IBARRYEDMOND1876", "IBARRYBRIDGET1879", "IBARRYKATHLEEN1885", "IBARRYRICHARD1886", "IBARRYWILLIAM1889", "IBARRYGEORGE1891", "IBARRYHANNAH1893")
_both("probable", "1901 census, Gortrush: brother of Sarah Williams, whose marriage entry names John Lyndon of Gortrush as her father.", "ILYNDONJOHN1857")
_both("probable", "Witness at Sarah Lyndon's wedding in 1877 and sister in John Lyndon's house at Gortrush in 1911. Sarah's marriage entry names their father as John.", "ILYNDONANN")
_r("probable", "Her father Richard made marriage articles with Sarah Taylor in May 1811, nine years before Catherine was born. No record names her mother.", "ILYNDONCATHERINE1820>ITAYLORSARAH1811")

# -- James and Hannah of Corloughan; John and Anne Hannah of Ballygowan --
_both("proven", "1911 census, Corloughan: listed with James and Hannah Kennington, whose return gives four children born and four living, the four listed.", "IKENRALPH1905", "IKENMARGARET1907", "I262566991156", "IKENELLEN1910")
_both("probable", "Buried from Corlohan on 3 May 1914, aged 13 months; James and Hannah were the only Kenningtons there. The extract does not name her parents.", "IKENELIZESTHER1913")
_both("proven", "Record seen: the baptism extract (Jim Kennington's notes) lists this child under John and Anne Hannah Kennington of Ballygowan.", "IKENMARGARETG1898", "IKENRALPH1900", "IKENHANNAH1901", "IKENMICHAEL1902", "IKENROSANNA1903", "IKENJOHN1904", "IKENROBERT1906", "IKENRICHARD1908")

# -- The blacksmiths and the bachelor Ralph's family --
_both("proven", "Record seen: the birth entry in the Piltown register names Richard Kennington of the Avenue and Eliza formerly Gamble.", "IKENSON1868", "IKENRALPH1870_BG", "IKENROBERT1871", "IKENMARYANNE1873", "IKENELIZABETH1876", "IKENSUSAN1880")
_both("proven", "1926 census, Ballyglassoon: listed with Ralph and Maria Kennington, who had six children, all living; Maria's obituary (Kilkenny People, 3 January 1975) names all six.", "IKENETHEL1915", "IKENWILLIAM1917", "IKENMARGARETA1918", "IKENEMILY1920", "IKENJOHN1921", "IKENPHYLLIS1926")
_r("probable", "The Indianapolis death certificate names the parents as John Kennington and Ann Mathews. That he was the blacksmith of The Avenue rests on Richard's wife and children joining the same family in the same city. Robert's obituary of 1910 says he was from Kilkenny, and names Catherine and Jane as his sisters.", *[f"{c}>{p}" for c in ("IKENCATHERINE1828", "IKENROBERT1832", "IKENJANE1843") for p in ("I262557289516", "IMATHEWSANN")])
_r("tentative", "His certificate names his father as John Kennington and his grave record says 'Pilltown'. But Robert's obituaries of 1910 seem to name only two sisters, though John was alive in the same city. He may have been a cousin.", "IKENJOHN1829>I262557289516", "IKENJOHN1829>IMATHEWSANN")
_r("tentative", "A blacksmith beside Robert in Indianapolis in 1867 and 1868, and John is given a son Moses in another tree. No record names his parents, and there were three Moses Kenningtons at Ballyglassoon in 1850.", "IKENMOSES1840>I262557289516", "IKENMOSES1840>IMATHEWSANN")
_r("probable", "The index of Washington death records names the parents as Moses Kennington and Mary Barrett.", "IKENRICHARD1867W>IKENMOSES1840", "IKENRICHARD1867W>IBARRETTMARY")
_both("proven", "Record seen: the death certificate names the parents as Mose Kennington and Mary Barrett.", "IKENJOSEPHM1871")
_both("probable", "Son or daughter in Robert and Bridget Kennington's house in the censuses of 1860 to 1900 (index).", "IKENCATHERINE1858", "IKENJOHNR1859", "IKENELIZABETH1865", "IKENANNA1871", "IKENFRANK1875")
_both("proven", "The Gold Star Honor Roll of 1921 names his parents as Ralph and Effie Kealing Kennington, and the 1900 census has him in their house.", "IKENROBERTE1893")
_r("probable", "Son in John and Eliza Kennington's house in the censuses of 1870 and 1880 (index).", "IKENRALPH1861>IKENJOHN1829", "IKENRALPH1861>IKENELIZAJ")
_both("proven", "Dunn, Indiana and Indianans (1919), page 1442, names his parents as John Kennington and Elizabeth Brown.", "IKENRALPH1861")
_both("proven", "Record seen: the death certificate names the parents as John Kennington and Helena (or Anna) McGuire.", "IKENRALPHE1895", "IKENROBERTF1899", "IKENJAMESD1904")
_both("probable", "Listed as a child of John and Helena in the 1900 census or in the index of Indiana death certificates. The images have not been read.", "IKENCATHERINEE1893", "IKENEFFIE1897", "IKENMARYALICE1900", "IKENJOHNJ1903")
_both("probable", "The index of Indiana death certificates names his father as John. He gave the details for John's own certificate in 1950.", "IKENARTHUR1906")
_both("probable", "The index of Indiana death certificates names his father as James David. The image has not been read.", "IKENWILLIAMC1924")
_r("tentative", "Richard was John's son by the family chronology, and Ann Mathews was the mother of John's other children. No record names Richard's own mother.", "IKENRICHARD1843>IMATHEWSANN")
_r("tentative", "She was a daughter of John the blacksmith by her marriage entry. No record names her mother.", "IKENMARYDOH>IMATHEWSANN")
_r("probable", "The family's chronology says that the gravestone of John, blacksmith of The Avenue, in Fiddown churchyard was put up by his son Richard. The stone itself has not been seen.", "IKENRICHARD1843>I262557289516")
_r("proven", "Record seen: the death entry of Moses Kennington (6 October 1894) has Ralph as informant, 'son, present at death'.", "IKENRALPH1839>IKENMOSES1812")
_r("probable", "1901 census: sister of Ralph Kennington, whose father was this Moses.", "IKENCATHERINE1849>IKENMOSES1812")
_r("probable", "Griffith's Valuation (1850) lists a 'Moses Kennington (Ralph)' at Ballyglassoon, which was the valuers' way of saying Moses, son of Ralph.", "IKENMOSES1812>I262557289520")

# -- Older Kenningtons --
_both("tentative", "From other trees and the family's notes. No record names the parents of any of the five sons given to Moses and Mary.", "I262557289518", "I262557289520", "I262557289522")
_r("tentative", "An index entry for a Mary Kennington. She may be the Mary, daughter of Moses the shoemaker, who married in 1854 and is already on the tree.", "I262557657450>I262557289512")
_both("tentative", "The 2005 research gives this child and dates to Ralph and Frances, but no entry naming the parents has been read here.", "I262558352599", "I262558352601", "I262558352602", "I262558352450")
_r("tentative", "Possible, not proven. Josias was burying children in Dublin when Ralph was born (about 1690), but no record names Ralph's father, and other Kenningtons could fit.", "I262558352597>I262558356155")
_r("probable", "Canon Leslie's list of the Kerry clergy says that Thomas was his father. The Trinity College register agrees: a clergyman's son, born at Easington, taught by Mr Kennington.", "I262558356155>I262558356274")
_r("tentative", "No record names his mother.", "I262558356155>I262558356275")
_r("probable", "The 2005 research report makes him a son of the Rev. Josias. He entered Trinity College in 1699 as a clergyman's son. The original entry has not been read here.", "I262558356156>I262558356155")
_r("tentative", "The bishop's transcript of her baptism names only her father.", "I262558356276>I262558356275")
_both("tentative", "The Thomas baptised in 1623, a son of Robert, was too young to be the minister who came to Kerry: he would have been ordained at 15 and a father at 17. The minister's own parents are not known.", "I262558356274")
_both("tentative", "Taken from other people's trees. The record cited is of Anne, baptised at Wrawby in 1629, who has her own entry.", "I262558357659")
_both("tentative", "The records cited are for his burial, not a baptism, and the tree has held two different sets of parents for him.", "I262558357835")
_both("tentative", "Taken from other people's trees. He was born before parish registers began in 1538, so no baptism can exist.", "I262558358623")
_both("tentative", "The records cited are for his marriages, church posts and death; none names his parents. His birth date is also three years before Robert's marriage.", "I262558357702")
_both("probable", "Baptism index, Thornton Curtis, 10 January 1594, ten months after William Kennington married Jane Longe there; the original entry hasn't been checked here.", "I262558356808")

# -- Carrs and Warrens --
_both("proven", "1901 census: a child in William Warren and Sarah Carr's house at Raheenarran.", "I262552326770", "I262552053397", "I262552053398", "I262552053399", "I262552053400", "I262552326771")
_both("proven", "1911 census: a child in William Warren and Sarah Carr's house at Raheenarran.", "I262552053401", "I262552053008")
_both("probable", "The birth index gives the mother's surname as Daniel, in the right district; the register entry itself hasn't been read.", "ICARREVE1902", "ICARREVE1905")
_r("proven", "Record seen: the deed of 24 October 1892 calls him the son of Henry Carr and Mary Alice Carr otherwise Warren. His marriage in 1891 also names his father as Henry Carr.", "I262552053402>ICARRHENRY1828")
_r("proven", "Record seen: the deed of 24 October 1892 calls William Warren Carr the son of Henry Carr and Mary Alice Carr otherwise Warren.", "I262552053402>ICARRMARYW")
_both("probable", "The birth index names Henry Carr and Mary Warren; the original entry hasn't been read.", "ICARRJOHNT1865")
_r("proven", "Record seen: his marriage entry (Ballinakill, 24 June 1889) names his father as Henry Carr.", "ICARRGEORGE1868>ICARRHENRY1828")
_r("probable", "The birth index (21 February 1868) names Henry Carr and Mary Warren; the original entry hasn't been read.", "ICARRGEORGE1868>ICARRMARYW")
_r("probable", "Record seen: her marriage entry (Abbeyleix, 10 July 1884) names her father as Henry Carr, farmer, and a Henry Carr was a witness. That he is Henry of Lisbigney is very likely.", "ICARREVELYN>ICARRHENRY1828")
_r("probable", "If Henry of Lisbigney was her father, Mary Warren was her mother: he was a bachelor when they married in 1855, and she outlived him.", "ICARREVELYN>ICARRMARYW")
_r("proven", "Record seen: his marriage entry (Abbeyleix, 6 December 1855) names his father as Henry Carr, farmer.", "ICARRHENRY1828>ICARRHENRYSR")
_both("probable", "1926 census, Raheenarran: a grandchild in Sarah Carr's house. Arthur, married in July 1923, and his wife were the only young couple there.", "ICARRWILLIAM1924", "ICARRSARAH1924", "ICARRBRIDGET1925")

# -- Daniels --
_both("probable", "Valerie Daniels' family notes (2023) give the exact birth date and the Kilmoganny baptism. The register entry hasn't been read here.", "I262553955274", "I262553955276", "I262553955280", "I262553955283")
_r("proven", "Record seen: his gravestone at Alberton calls him the beloved son of the late James Daniel of Kilkenny, Ireland, and the Victorian death index (1898) names the same father.", "I262553836720>I262552729491")
_r("probable", "The Victorian death index (1898) names his mother as Anne Boyle. No other record read here names her.", "I262553836720>I262553836810")
_r("proven", "1901 census, Newtown, Kilculliheen: Anne Daniel, widow, in the house of her son James.", "I262553955285>I262553836810")
_r("probable", "The Kilmoganny baptism index has him in 1869, and his mother Anne was James Daniel's wife from 1853 to 1893. The register entry hasn't been read here.", "I262553955285>I262552729491")
_r("tentative", "The sons' marriage entries name only their father. That his widow was the Mary Daniel who died at Ballycahane in August 1864 is a possibility, not a finding.", "I262552729491>IUNK_DANIEL_M", "I262555174523>IUNK_DANIEL_M", "I262555174524>IUNK_DANIEL_M", "IDANSAMUEL>IUNK_DANIEL_M")
_r("probable", "His marriage (Ballinamara, 1 February 1859) names his father as John Daniel, and an Abraham Daniel witnessed James's wedding in 1853. That this John was John of Raheen is likely, not certain.", "I262555174524>I262553837161")
_r("probable", "Son of John Daniel in his marriage entry (Fiddown, 21 January 1863), and a Samuel Daniel reported John of Raheen's death in 1864.", "IDANSAMUEL>I262553837161")
_r("tentative", "The tithe book of 1830 lists a Henry Daniel at Raheenarran and a Henry 'junior' at Blackbog, which suggests father and son. No record says so.", "IDANHENRYJR>IDANHENRYSR")
_r("probable", "Born about 1838, six years after Henry Daniel junior married Eliza Deacon. No record names his mother.", "IDANIELMICHAEL_RAH>IDEACONELIZA")
_both("proven", "1901 census, Blackbog: a child in the house of Thomas Daniel and his wife Eliza; in 1911 still with their widowed mother.", "IDANIELJOHN1867", "IDANIELALICE1876")
_r("proven", "1901 census, Blackbog: son in the house of Thomas Daniel and his wife Eliza; in 1911 still with his widowed mother.", "IDANIELROBERT1919>INORWOODELIZA")
_both("proven", "1926 census, Dowling: a daughter in Richard and Elizabeth Daniel's house; the couple married in 1904.", "IDANIELMARGARETB1907", "IDANIELROSEANNA1911", "IDANIELLOUISA1912")
_both("proven", "1901 census, Dowling: daughter in the house of Richard Daniel and his wife Margaret.", "IDANIELCHARLOTTE1881", "IDANIELMARGARET1882")
_r("proven", "Her marriage entry (1893) names her father as Richard Daniel, farmer, of Dowling.", "IDANIELREBECCA1877>IDANIELRICHARDSR")
_r("probable", "Born about 1877 at Dowling, five years after Richard Daniel married Margaret Leader. Her marriage entry names only her father.", "IDANIELREBECCA1877>IDANIELMARGARET_DW")
_both("proven", "1901 census, Raheenarran: a child in the house of William Prior Daniel and his wife Dora, who had married in 1897.", "IDANIELHENRYR1899", "IDANIELELIZP1900")
_both("proven", "1911 census, Raheenarran: son of George Daniel, in the house of George and his wife Annie, who had married in 1891.", "IDANIELJOHN1896")
_both("proven", "1926 census, Knocklofty Demesne: son in the house of Robert J. Cumming and his wife Sarah, married 29 years.", "ICUMMINGWILLIAMJ1912", "ICUMMINGJAMESJOE1916")

# -- Gambles and Achesons --
_r("proven", "Record seen: her marriage entry (Kilmeaden, 1 October 1862) names her father as Richard Gamble, farmer.", "I262553185316>I262557103200")
_r("probable", "Listed among Richard and Catherine's twelve children in his bible entry of 1889 (known from a 1936 copy).", "I262553185316>I262557103201", "I262558740405>I262557103201")
_both("probable", "Listed among Richard and Catherine's twelve children in his bible entry of 1889 (known from a 1936 copy).", "I262558570926", "I262558570927", "I262558570929")
_r("probable", "The index of his marriage (Dublin, 1856) calls him son of Robert, and the licence gives his home as Briskey, Kilmacthomas, where Robert Acheson lived.", "I262558570921>I262558570915")
_r("probable", "Born in 1828, while Robert was married to Sarah Gaines (1814 to 1864). No record names his mother.", "I262558570921>I262558570917")
_both("probable", "Named as a son of Thomas Gamble and Matilda Webster in Australian records (index entries, not read in the original).", "IGAMBLERICHARDM", "IGAMBLEROY")
_r("probable", "Named as the son of Thomas Gamble in his First World War service record (index).", "IGAMBLENORMAN>IGAMBLETHOMAS1844")
_r("probable", "Webster, one of his names, was Matilda's surname, and she had married Thomas in 1884.", "IGAMBLENORMAN>IWEBSTERMATILDA")

# -- McCarthys, Dillons, Fitzgeralds, Gubbinses --
_r("proven", "Named with John McCarthy on the headstone that John's widow Kate put up at Kilfinane, and she was living with him as his mother in 1901; the index of his birth in 1867 names both parents.", "I262552053966>I262552336254")
_both("probable", "The civil birth index (26 September 1871) names John McCarthy and Kate Dillon; the original entry hasn't been read.", "IMCCELLEN1871")
_both("tentative", "From other people's trees. No baptism can prove it: the Catholic registers of Kilfinane begin in June 1832, after he was born.", "I262552336254", "I262552668185")
_both("proven", "Named as a son in the report of Nora MacCarthy's funeral (1945) and as a brother in Col. J. M. MacCarthy's obituary (1976).", "I262553183441")
_both("proven", "1926 census, Kilfinnane: daughter of Nora McCarthy, widow of Thomas Patrick; also named as a daughter in the report of Nora's funeral (1945).", "I262553183444")
_r("probable", "The index of the 1867 marriage names William Hurley's father as James. The register itself has not been read.", "I262823560074>I262552702972")
_both("probable", "The Catholic register index of the baptism names Maurice Fitzgerald and Mary Gubbins; the original entry hasn't been read.", "I262553312193", "I262553312194")
_both("probable", "Baptised on 20 December 1846 (Catholic register). He farmed Mortlestown after Maurice, and a William Fitzgerald of Mortlestown was present at Maurice's death in 1878.", "I262553312187")
_both("probable", "He carried Mary Teresa Gubbins's surname as a middle name, and a J. G. Fitzgerald witnessed the marriage of Maurice's son in 1870. No baptism read yet.", "I262553312188")
_both("tentative", "Taken from other people's family trees; no record yet links this child to this parent.", "I262553312189")
_both("tentative", "From other people's trees. The register entry cited is not her baptism, and the birth dates now given for her and for William (1798) cannot both be right.", "I262553311877")
_both("tentative", "Taken from other people's trees, and the birth year given (1800) is only two years after the father's.", "I262553312184", "I262553312185")

# -- Kickhams and Walshes --
_both("proven", "Named as a child in Brigid Kickham's obituary (The Nationalist, 1 June 1940), which names P. J. Kickham as her husband.", "I262552054149", "I262552054144", "I262552054146")
_both("proven", "1901 census, Castlejohn: daughter in John and Mary Kickham's house.", "I262552668546")
_both("probable", "The Catholic register entry (Ballydavid, 19 June 1825) names Thomas Kickham and Elenor Neil. The parish is some way from Mullinahone, so it could be another couple.", "I262557481474")
_r("probable", "Named as a child of Charles Kickham, blacksmith of Mullinahone, in his lease of 24 April 1790. That he was the Charles Joseph on this tree is very likely.", "I262557482034>I262557481718", "I262557482033>I262557481718", "I262557482036>I262557481718")
_r("tentative", "The lease of 1790 calls Charles's wife Mary 'otherwise Coffee', not Clancy, so the mother is in doubt.", "I262557482034>I262557482026", "I262557482033>I262557482026", "I262557482036>I262557482026")
_both("tentative", "From other people's trees, with no source for his dates. The parents of the priest Fr Roger Kickham, who may be the same man, are not known.", "I262557482027")
_both("tentative", "Kinship with the Kickhams of Kilvemnon is likely: Michael and Margaret Kickham stood sponsor to his son in 1814, and Patrick Kickham's obituary (1950) makes the family cousins of the novelist. But no record names his parents.", "I262557480968")
_both("tentative", "From other people's trees. The Mullinahone registers begin only about 1809, so no record names his parents.", "I262557481718", "I262557481717")

# -- O'Neills, Aherns, Byrnes --
_r("proven", "Record seen: her marriage entry (Youghal, January 1868) calls her daughter of Edmund O'Neill, and Philip O'Neill's funeral report (1911) names her daughter as his niece.", "IONEILLKATE>IONEILLEDMUND")
_both("probable", "The index of her marriage (Youghal, 25 April 1874) names Edmond O'Neill and Mary McCarthy; the original entry hasn't been read.", "IONEILLMARYANNE")
_r("proven", "1901 census, Ballycarnane: son in the house of Philip O'Neill and his wife Ellen.", "IONEILLMICHAEL1878>IONEILLELLEN_PH", "IONEILLJOHN1880>IONEILLELLEN_PH")
_both("probable", "The South Boston baptism index names Thomas O'Neil and Hanora Condon; the original entry hasn't been read.", "IONEILLTHOMAS1881", "IONEILLCATHERINE1883")
_r("proven", "Record seen: her marriage entry (Youghal, 26 October 1893) names her father as Edward Loughlin.", "IAHERNELEANOR>ILOUGHLINEDW")
_r("probable", "Baptised at Glanworth, where the index gives the father as Eugene, between other children of Eugene Byrne and Bridget Callaghan. Her name is not in this child's index entry.", "IBYRNEJOHN1838>ICALLAGHANBRIDGET", "IBYRNEMARGARET1849>ICALLAGHANBRIDGET")
_r("probable", "The index of her marriage (Kilworth, 22 October 1865) names her father as Eugene Byrne, and her sister Bridget later lived with Hannah's son.", "I262553311262>I262553311260")
_r("tentative", "Hannah is not among the Glanworth baptisms of Eugene and Bridget's children, and no record names her mother.", "I262553311262>ICALLAGHANBRIDGET")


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
        for x in (F[f].get("husb"), F[f].get("wife")):
            if x: known.update(kids(x))                                      # and their children from any other marriage
            for g in (P[x]["famc"] if x in P else []): known.update(c for c in F[g]["chil"] if c in P)      # his parents' own brothers and sisters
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

    def year(x, types):
        return next((e["sort"][0] for e in P[x]["events"] if e["type"] in types and e.get("sort") and e["sort"][0]), None)

    def impossible(c, p):
        """Dates that rule the link out as they stand, whatever the sources say."""
        b, pb, pd = year(c, {"BIRT", "BAPM", "CHR"}), year(p, {"BIRT", "BAPM", "CHR"}), year(p, {"DEAT", "BURI"})
        if b and pb and b - pb < 13: return f"The dates cannot both be right: {nm(p)} would have been {max(b - pb, 0)} when this child was born."
        if b and pd and b > pd + 1: return f"The dates cannot both be right: {nm(p)} died in {pd}, before this child was born."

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


        bad = impossible(c, p)
        if bad: return "tentative", bad
        if weak:
            return "tentative", weak[0]
        if doubt:
            return "probable", doubt[0]

        # Only a citation on the birth or baptism itself counts. One attached to the person in general
        # is often for a marriage, a burial or somebody else's baptism.
        bc = cites(c, {"BIRT", "BAPM", "CHR"})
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
    stale = [k for k in OVERRIDES if not (k in out or (k.endswith(">*") and any(o.startswith(k[:-1]) for o in out)))]
    if stale: print("overrides that match no link:", stale)
    json.dump(out, open(os.path.join(D, "certainty.json"), "w"), ensure_ascii=False, separators=(",", ":"))
    print("certainty:", counts)
    return out


if __name__ == "__main__":
    main()
