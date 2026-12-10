# Kickham line, rebuilt from the Catholic parish registers (exec'd from research.py)
FSK = "https://www.familysearch.org/ark:/61903/1:1:"
def fs(label, ark): return {"label": label + " (FamilySearch index)", "url": FSK + ark}
NLI = {"label": "National Library of Ireland: Catholic parish registers (browse Mullinahone, Callan and Ballingarry)", "url": "https://registers.nli.ie/"}
HUM = {"label": "Mark Humphrys, Kickham family of Mullinahone: Laurence Kickham of Kilvemnon (1770–1841)", "url": "https://humphrysfamilytree.com/Kickham/laurence.kilvemnon.html"}
HUMC = {"label": "Mark Humphrys, Kickham family of Mullinahone: Charles Kickham and Mary Clancy and their children", "url": "https://humphrysfamilytree.com/Kickham/charles.html"}
KNOCK = {"label": "Dictionary of Irish Biography: Charles Joseph Kickham (1828–1882)", "url": "https://www.dib.ie/biography/kickham-charles-joseph-a4521"}
UNPROVEN = ("Anything above Thomas Kickham and Ellen Neill rests on other members' trees. The Mullinahone Catholic registers "
            "begin only about 1809, so no surviving church record can name Thomas's parents.")

addk("I262557480968", """
Thomas Kickham is the earliest Kickham on this line who is proved by record. With his wife Ellen (Ellenor) Neill, or O'Neill, he had at least four children baptised in the Catholic chapel of Mullinahone, Co. Tipperary:
- Martin, 28 October 1812
- John, 5 May 1814
- Laurence, 8 May 1816
- Mary, 14 April 1819
A daughter Ellen, born about 1825, is also given to them in the tree, without a record. If Martin was the first child, Thomas and Ellen probably married about 1811, and Thomas was born about 1780–90.

**His family: probably the Kickhams of Kilvemnon.** The tree now makes Thomas a son of Thomas Kickham and Mary Elliot of Kilvemnon, and a brother of Laurence Kickham of Kilvemnon (1770–1841). This is **probable, not proven**. The case for it comes from the Mullinahone register itself:
- At the baptism of Thomas's son John on 5 May 1814 the sponsors were **Michael Kickham and Margaret Kickham**. Sponsors were usually close kin, and the trees give Laurence of Kilvemnon a brother Michael and a sister Margaret.
- The same Michael Kickham stood sponsor in 1811 for Charles, son of Laurence of Kilvemnon, so one man served both families.
- On 8 May 1816 Thomas's son Laurence was baptised immediately after Thomas, son of Laurence of Kilvemnon and Joan Cleary, whose sponsors were Pat Magrath and an Ellen Kickham. Two Kickham families bringing children to the font together suggests close kin; the boys were each named after the other father.

What it does not prove is who Thomas's parents were. The Kilvemnon generation above Laurence (Thomas Kickham, died about 1800, and Mary Elliot) comes only from other members' trees; Mark Humphrys, who has studied these registers, calls it possible but unproven.

**What changed earlier.** The tree used to make Thomas a son of Charles Joseph Kickham (born 1752) and of Thomas Kickham and Mary Elliot at once, with a birth in 1745 and a death in 1841 at 96. Those dates belong to Laurence of Kilvemnon, who died on 19 March 1841 aged 71. Above Kilvemnon, online trees had also joined the family to the Kirkhams of Poulton-le-Fylde, Lancashire, through an invented 'Charles Kirkham Kickham' born 1694. Kickham and Kirkham are different surnames and nothing supports the link, so it has been rejected and those people are no longer shown.

**The famous Kickhams.** If the Kilvemnon link holds, Charles Joseph Kickham (1828–1882), the Fenian and author of Knocknagow, belongs to the same family: the trees make his grandfather Charles Joseph Kickham (born 1752) another son of Kilvemnon. That step is also unproven.
""", [fs("Baptism of Martin Kickham, Mullinahone, 28 Oct 1812", "X39P-RDX4"),
      fs("Baptism of John Kickham, Mullinahone, 5 May 1814", "X392-H78R"),
      fs("Baptism of Laurence Kickham, Mullinahone, 8 May 1816", "X39K-PC85"),
      fs("Baptism of Mary Kickham, Mullinahone, 14 Apr 1819", "X39N-JG2L")],
 [UNPROVEN, "To test the Kilvemnon link: check the sponsors at the 1819 baptism of Mary, and at Laurence of Kilvemnon's children's baptisms (1809–1820s) for Thomas or Ellen Kickham; look for Thomas in the 1820s–30s tithe book for Mullinahone parish, and in Griffith's Valuation (1850).",
  "The marriage of Thomas and Ellen has not been found; it may predate the Mullinahone registers or have taken place in Ellen's parish."],
 [NLI, HUM, HUMC, KNOCK])

addk("I262557481467", """
Ellen (Ellenor) Neill, also written O'Neill, was the wife of Thomas Kickham of Mullinahone, Co. Tipperary. She is named as the mother at the baptisms of Martin (1812), John (1814), Laurence (1816) and Mary (1819) in the Mullinahone Catholic registers. Nothing is yet known of her birth, her family or her death.
""", [fs("Baptism of Laurence Kickham, Mullinahone, 8 May 1816", "X39K-PC85"),
      fs("Baptism of Martin Kickham, Mullinahone, 28 Oct 1812", "X39P-RDX4")], [], [NLI])

addk("I262556942324", """
Laurence Kickham was baptised in the Catholic chapel of Mullinahone, Co. Tipperary, on 8 May 1816, the son of Thomas Kickham and Ellen (Ellenor) Neill. The register settles his mother's name. The tree had also given him a second mother, Joan Cleary, but she was really Johanna Cleary, wife of Laurence Kickham of Kilvemnon, whose son Thomas was baptised at Mullinahone the same day. She has been removed.

On 26 February 1835 a Laurence Kickham married Catherine Rice in the Catholic parish of Callan, Co. Kilkenny, a few miles east of Mullinahone. The couple's children were baptised at:
- Callan: Edward, 6 February 1836
- Ballingarry, Co. Tipperary: John, 3 May 1839, the future slate maker of Castlejohn; Catherine, 10 June 1841
The tree also gives them a Bridget, born at Ballingarry on 22 February 1838.
William, who died at Castlejohn in 1881, was probably born around 1842.

The tree has Laurence marrying again, to Mary Bryan, after Catherine's death.
""", [fs("Baptism of Laurence Kickham, Mullinahone, 8 May 1816", "X39K-PC85"),
      fs("Marriage of Laurence Kickham and Catherine Rice, Callan, 26 Feb 1835", "6KB8-K6LY"),
      fs("Baptism of Edward Kickham, Callan, 6 Feb 1836", "62ZY-HNXR"),
      fs("Baptism of John Kickham, Ballingarry, 3 May 1839", "XSL2-981N"),
      fs("Baptism of Catherine Kickham, Ballingarry, 10 Jun 1841", "XSLM-MY4X")],
 ["Weak point: the Laurence baptised in 1816 would have been only 18 when he married Catherine Rice in 1835, very young for a rural Irishman of the time. Catherine was born about 1806, ten years older. There was more than one Laurence Kickham in the district: another, with a wife Mary Sandy, had a daughter Betty baptised at Mullinahone in 1832. So the Laurence who married Catherine Rice may have been an older cousin. The link between the 1816 baptism and the 1835 marriage is the tree's assumption, not a record.",
  "Edward (1836) and Catherine (1841) are not yet in the tree."],
 [NLI, HUM])

addk("I262557481475", """
Catherine Rice married Laurence Kickham in the Catholic parish of Callan, Co. Kilkenny, on 26 February 1835. The tree gives her birth as 1806 at Tullamaine, a townland in Callan parish. She is named as the mother at the baptisms of Edward (Callan, 1836) and of Bridget (1838), John (1839) and Catherine (1841) at Ballingarry, Co. Tipperary.
""", [fs("Marriage of Laurence Kickham and Catherine Rice, Callan, 26 Feb 1835", "6KB8-K6LY"),
      fs("Baptism of John Kickham, Ballingarry, 3 May 1839", "XSL2-981N")],
 ["The 1806 birth at Tullamaine comes from the tree and has not been checked against the Callan registers."], [NLI])

# extend John's own entry with the record trail
R["I262552579584"]["bio"] = R["I262552579584"]["bio"].replace(
    "John Kickham was born at Coolgeric, Co. Tipperary, in 1838 or 1839.",
    "John Kickham was baptised at Ballingarry, Co. Tipperary, on 3 May 1839, the son of Laurence Kickham and Catherine Rice. The tree gives his birthplace as Coolgeric, presumably a townland in Ballingarry parish.")
R["I262552579584"]["records"] = R["I262552579584"].get("records", []) + [
    fs("Baptism, Ballingarry, 3 May 1839", "XSL2-981N"),
    fs("Civil marriage to Mary Walsh, Ballyneale, 24 Sep 1866", "QGV8-JJLD"),
    fs("1901 census, Castlejohn", "QPB5-GRQX")]

for pid, ark, lab in (("I262557481469", "X39P-RDX4", "Martin"), ("I262557481470", "X392-H78R", "John"), ("I262557481472", "X39N-JG2L", "Mary")):
    d0 = {"I262557481469": "28 October 1812", "I262557481470": "5 May 1814", "I262557481472": "14 April 1819"}[pid]
    extra = (" The tree says he went to America and died in Santa Clara County, California, on 28 August 1907; that has not been checked."
             if pid == "I262557481470" else "")
    addk(pid, f"""
{lab} Kickham was baptised in the Catholic chapel of Mullinahone, Co. Tipperary, on {d0}, a child of Thomas Kickham and Ellen Neill and a sibling of Laurence, from whom Catherine McCarthy (née Kickham) descends.{extra}
""", [fs(f"Baptism of {lab} Kickham, Mullinahone", ark)], [], [NLI])

addk("I262557481717", """
Laurence Kickham of Kilvemnon was a Catholic farmer at Kilvemnon, south of Mullinahone, Co. Tipperary. His gravestone gives his death as 19 March 1841, aged 71, so he was born about 1770. He married Johanna Cleary, who died at Kilvemnon on 8 June 1866. Their children were baptised at Mullinahone between about 1808 and 1816: Edward, Michael (1809), Charles (1811), Catherine (1813) and Thomas (8 May 1816).

He is not a direct ancestor. He matters to this tree because his family was mixed up with that of Thomas Kickham and Ellen Neill. His son Thomas was baptised on the same day as their son Laurence, and the tree had given Laurence of Kilvemnon's death to Thomas, and his wife to Thomas as well.
""", [], ["Online trees make him a son of Thomas Kickham (died about 1800) and a grandson of Charles Kickham (died 1767). Mark Humphrys, who has worked through the Mullinahone records, calls this possible but unproved."], [HUM])

HUMI = {"label": "Mark Humphrys, Kickham of Mullinahone: origins, the Cromwellian settler tradition and DNA", "url": "https://humphrysfamilytree.com/Kickham/index.html"}
RODI = {"label": "Registry of Deeds Index Project (search Kickham and Kirkham)", "url": "https://irishdeedsindex.net/search/index.php"}
HMR = {"label": "Laffan, Tipperary's Families: the Hearth Money Records for 1665-6-7 (1911), PDF at Ask About Ireland", "url": "https://askaboutireland.ie/reading-room/digital-book-collection/digital-books-by-county/tipperary/laffan-tipperarys-familie"}

addk("I262557482003", """
Thomas Kickham of Kilvemnon, near Mullinahone, is the earliest Kickham now shown on this line. He is said to have died about 1800, and his wife is given as Mary Elliot. Laurence Kickham of Kilvemnon (1770–1841) and, probably, Thomas Kickham who married Ellen Neill were his sons. **None of this generation is proven by record**: it comes from other members' trees, though it agrees with Mark Humphrys's reading that Laurence and Thomas were brothers and close kin of Charles Kickham (born 1752), grandfather of the Fenian Charles J. Kickham. Humphrys also reports DNA matches tying the Kilvemnon Kickhams closely to the Fenian's family.

**The Cromwellian tradition.** Family historians (Maher 1955, Heffernan 1958, Comerford 1979) say the Kickhams descend from a Protestant settler of the 1650s named Kirkham, born in Lancashire. He was a farrier-sergeant in Cromwell's army who was given land in Tipperary. Heffernan adds that a Kickham was town clerk of Cashel in 1672. No record has yet named the settler. The burnt Act of Settlement rolls once listed a Thomas Kirkham among the certificates for adventurers and soldiers, and a Robert Kirkam, a London bowyer, among the adventurers. Nothing ties either man to Mullinahone.

**Early deeds.** The Registry of Deeds Index Project has only three Kickham or Kirkham entries for Tipperary (extracts read by John McCarthy):
- **17 Feb 1717.** John Kickham, yeoman, of St Johnstown near Fethard, witnessed a mortgage of 126 acres at Garranquoile, Middlethird. The Bacons were the borrowers and Samuel Jacob of Ballinagarry the lender. His fellow witnesses were Matthew and John Jacob and Edmund Headen, all yeomen of St Johnstown (memorial 15523).
- **30 May 1720.** John Kirkham of Mortlestown witnessed an earlier deed recited in a lease. In that lease the Everards of Fethard let land to John Jacob of Coolmore, gent; Matthew Jacob of Mobarnane was his executor (memorial 70143, registered 1740). This is probably the Mortlestown in Cooleagh parish, Middlethird, a few miles from Fethard.
- **3 Jan 1795.** Charles Kickham, farmer, of Mullinahone, took over a house on 3 acres at Banacrana (Bawnavrona), Slievardagh. It came from Patrick and Grace Kelly, widow of David Oldis, for the rest of a 31-year lease made in 1791 by William Lannigan of Lugh. The witnesses included the Rev. Patrick Fox, parish priest of Kilvemnon (memorial 312096).

John Kickham of St Johnstown and John Kirkham of Mortlestown were both in the circle of the Jacobs, a Cromwellian-settler family of the Fethard district. They were very probably the same man, which would show the Kirkham and Kickham spellings used for one person within three years. That fits the tradition of a Kirkham settler in Middlethird, though it does not name him or connect John to the Mullinahone Kickhams.

**A Kickham in 1659.** The 1659 "census" names a **Thomas Kickham** among the gentlemen tituladoes, the principal residents, of Skinner Row, in St Nicholas's parish within the walls of Dublin. It is the earliest Kickham found so far, already spelled Kickham. Nothing links him to Tipperary, but the name is rare and he was living in Dublin when the Cromwellian land settlement was under way. No Kickham or Kirkham appears in the census returns for Co. Tipperary.

**Hearth money rolls, 1665–67.** These lists of householders, transcribed by Laffan in 1911, have **no Kirkham or Kickham** in any spelling. The search covered the whole county, including St Johnstown, Cooleagh and Mortlestown, Fethard, Cashel and Kilvemnon. (John McCarthy supplied the book; it was searched by OCR, with near-misses checked by eye.) So the settler, if he existed, was not a householder there in the 1660s: he may have been a soldier in a garrison, someone else's lodger, or a later arrival. The rolls do show who held these places at the time:
- Matthew Jacob held **Knockkelly** (4 hearths), and a Thomas Headin lived there. Knockelly Castle was later the home of James Kickham, who died in 1823, and an Edmund Headen witnessed with John Kickham in 1717.
- A Sergeant Jacob appears in Templetuohy parish.
- The St Johns held Mortlestown.

This points to a Kickham family growing up in the Jacobs' circle between the 1660s and 1717, not to a named settler.

**Later 18th-century records fit the tradition.** In 1777 **Henry Kickham of Grove, Gent.** witnessed a lease of land beside Grove to Thomas Barton of Bordeaux. He signed for William Barton, Thomas's son and agent, and swore to the deed in Dublin in February 1778. Grove was the Bartons' seat, and Heffernan says the early Kickhams worked under Barton patronage. In 1790 Charles Kickham of Mullinahone was a **blacksmith**, which fits the farrier-sergeant story of the family's start.

The tree used to carry the line back to the Kirkhams of Poulton-le-Fylde, Lancashire, through a 'Charles Kirkham Kickham' born 1694. That pedigree has been rejected. Kirkham is a common Lancashire name, and nothing connects that particular family to the settler, so those people are no longer shown here.
""", [],
 ["Unproven generation: from other members' trees; no record names Thomas and Mary Elliot as the parents of Laurence or Thomas.",
  "To identify the settler: Laffan's Hearth Money Records (1665-67) have been searched, with no Kirkham or Kickham found. Next: the Jacob family's deeds and wills (Knockelly, St Johnstown, Mobarnane); Cashel corporation records for the 1672 town clerk; the full memorial images for 1717 (vol. 26, p. 298, no. 15523; image 499 of the memorial book) and 1720 (vol. 101, p. 120, no. 70143; image 66), which may give more than the index abstracts; and the Jacob family's deeds, where John Kickham may appear again.",
  "A Lancashire link would need the settler named in an Irish record and then found in a Lancashire parish register; family tradition alone cannot choose among the many Lancashire Kirkham families."],
 [HUMI, RODI, HMR, HUM])

addk("I262557481718", """
**Blacksmith of Mullinahone, 1790.** On 24 April 1790 William Despard of Killaghy leased two holdings to "Chas. Kickham of Mullinahone ... Blacksmith":
- **A house and land on Killaghy.** The "slated house lately built by the said Chas. Kickham", with its garden, six perches beside the high road to Fethard, and 1a 1r 15p in the next field. It was let for the lives of "Chas. Kickham & Mary Kickham otherwise Coffee his wife, Edwd. Kickham his son, Mary Kickham & Elizh. Kickham his daughters", and of any children still to be born to Charles "on the body of his present wife".
- **Sixteen acres at Clashaheany,** between the Fethard–Mullinahone road and the road to Drangan, for 99 years.

Both leases were witnessed by Charles and David Oldis of Mullinahone. The first was registered in 1791 and the second in 1796. The register images were read on FamilySearch on 10 Dec 2026.

The first lease is the only record found that names his wife's maiden name, and it says **Coffee**. Mark Humphrys gives her as **Mary Clancey**, from Charles's gravestone and a daughter's baptism in 1810. The two may be one woman whose surname was garbled, or Charles may have married two Marys. The lease also shows that Edward, Mary and Elizabeth were all born by April 1790.

Charles Kickham, farmer, of Mullinahone, appears in a deed of 3 January 1795. He took over a house on 3 acres at Banacrana (Bawnavrona), Slievardagh, for the rest of a 31-year lease made in 1791 by William Lannigan of Lugh, Co. Kilkenny. The Rev. Patrick Fox, parish priest of Kilvemnon, was a witness. Mark Humphrys identifies this Charles as the grandfather of the Fenian Charles J. Kickham. He is said to have been a Protestant who married a Catholic and raised Catholic children.

His place in this tree, as a son of Thomas Kickham and Mary Elliot of Kilvemnon, comes from other members' trees and is not proven. Humphrys thinks Laurence of Kilvemnon was probably his brother.
""", [],
 ["Unproven: parents. The tree's birth year (1752) and death (30 Dec 1815) come from other members' trees.",
  "Conflict to resolve: wife Mary 'otherwise Coffee' (lease of 1790) or Mary Clancey (gravestone; 1810 baptism)? Check Mullinahone baptisms after 1809 for the mother's surname, and read the gravestone at Mullinahone.",
  "Elizabeth was alive by April 1790, so the birth year of 1800 given in the tree is wrong."],
 [HUMI, RODI, HUM])
