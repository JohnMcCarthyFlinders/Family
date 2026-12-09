# Cromwellian-era Kenningtons: deep dive (exec'd from research.py after research_kickham.py)
CCED_T = {"label": "Clergy of the Church of England Database: Thomas Kenington, person 62153 (ordained Carlisle 1638–9)", "url": "https://theclergydatabase.org.uk/jsp/search/index.jsp"}
CCED_W = {"label": "Clergy of the Church of England Database: William Kennington, person 143469 (vicar of Bonby)", "url": "https://theclergydatabase.org.uk/jsp/search/index.jsp"}
VENN = {"label": "ACAD, A Cambridge Alumni Database (Venn): Kennington entries", "url": "https://venn.lib.cam.ac.uk/cgi-bin/search-2018.pl?sur=kennington&suro=w&fir=&firo=c&cit=&cito=c&c=all&z=all&tex=&sye=&eye=&col=all&maxcount=50"}
CSPD51 = {"label": "Calendar of State Papers Domestic, 1651 (ed. M.A.E. Green, 1877), pp. 120–1 (regiment of planters) and p. 522 (warrant of 20 March 1651)", "url": "https://archive.org/details/abd6186.0003.001.umich.edu/page/522/mode/1up"}
POUL = {"label": "G. Poulson, History and Antiquities of the Seigniory of Holderness, vol. 2 (1841), p. 374: Easington incumbents", "url": "https://archive.org/details/historyantiquiti02poul/page/374/mode/1up"}
LESLIE = {"label": "J.B. Leslie, Ardfert and Aghadoe Clergy and Parishes (1940) (Internet Archive, borrowable)", "url": "https://archive.org/details/ardiertaghadoecl0000jame"}
STAT95 = {"label": "Statutes at Large passed in the Parliaments held in Ireland, vol. 3 (Dublin, 1765): Co. Kerry commissioners named in an act of 1695", "url": "https://archive.org/details/bim_eighteenth-century_the-statutes-at-large-p_ireland_1765_3"}
FAG = {"label": "Find a Grave index (via FamilySearch): Thomas Smith Kennington, b. 17 Feb 1623, buried Redbourne, Lincs, 28 Apr 1670", "url": "https://www.familysearch.org/ark:/61903/1:1:6XSL-98KY"}
HANA = {"label": "Baptism of Hana Kennington, Great Ayton, 19 Apr 1640 (Yorkshire bishop's transcripts, FamilySearch index)", "url": "https://www.familysearch.org/ark:/61903/1:1:682W-ZPM8"}
ANNE29 = {"label": "Baptism of Anne Kennington, daughter of Robert, Wrawby, 13 Sep 1629 (FamilySearch index)", "url": "https://www.familysearch.org/ark:/61903/1:1:NGRV-LV5"}
WJL = {"label": "Marriage of Willm. Kennington and Jane Longe, Thornton Curtis, 1 Mar 1593 (FamilySearch index)", "url": "https://www.familysearch.org/ark:/61903/1:1:NV5J-V2H"}

def _refs(pid, *new):
    old = R[pid].get("refs", [])
    seen = {r["label"] for r in old}
    R[pid]["refs"] = old + [r for r in new if r["label"] not in seen]

def _recs(pid, *new):
    old = R[pid].get("records", [])
    seen = {r["label"] for r in old}
    R[pid]["records"] = old + [r for r in new if r["label"] not in seen]

T = "I262558356274"
R[T]["bio"] = """
Thomas Kennington was a minister and army chaplain of the 1640s and 1650s and the man who brought this family to Ireland. Canon Leslie's list of Kerry clergy says outright that he was the father of the Rev. Josias Kennington. His origins are less certain than the tree makes them (see "Who was he?" below).

**Cambridge, ordination and Great Ayton.**
- The Cambridge register (Venn) has a Thomas Kennington who matriculated as a sizar at Trinity College in 1637. It gives no age, no degree and no later career, and Trinity was his grandfather's college.
- The Clergy of the Church of England Database records "Thomas Kenington", BA, ordained deacon on 23 September 1638 and priest on 10 March 1639 by Barnabas Potter, Bishop of Carlisle.
- From 18 October 1639 he was curate of All Saints, Great Ayton, in North Yorkshire. His daughter Hana was baptised there on 19 April 1640. The bishop's transcript names only her father, "Thomae".

**Who was he?** The tree makes the minister the Thomas baptised at Thornton Curtis on 17 February 1623, eldest son of Robert Kennington. The dates make that hard to accept:
- That Thomas would have been fifteen when he was made deacon. The canons of 1604 set the minimum age at 23.
- He would have been seventeen when Hana was baptised.
- The ordination record calls him a BA, which a sizar who first matriculated in 1637 could not have been by September 1638.

So the minister was probably an older man, born around 1610–15. He may have been another member of the Bonby family, perhaps a younger son of the Rev. William, and the 1623 Thomas a different person. There is a hint of the second Thomas in an index of gravestones (Find a Grave): it has a Thomas Kennington born on 17 February 1623 and buried at Redbourne, Lincolnshire, on 28 April 1670. If that is right, the 1623 Thomas lived and died in Lincolnshire. The entry is weak evidence, though: it uses the name "Thomas Smith Kennington" that appears in online family trees, so it may have been compiled from those rather than from a stone or a burial register. The minister's own career is not in doubt: Great Ayton in 1639–40, Easington in the 1640s, army chaplain in 1649–50, Kerry by 1668, dead in 1673, father of Josias.

**Easington and the Overtons.** By the mid-1640s he was minister of Easington, at the tip of Holderness. That put him under the wing of the Overtons, Easington's leading family. John Overton named him in his will in 1648, and John's son Robert Overton was one of Parliament's most radical soldiers: a defender of Hull, an Independent in religion and later a major-general.

Thomas was driven out while the royalist Earl of Newcastle controlled the East Riding (1643–44). In April 1645 his parishioners petitioned for him to be restored at £60 a year, and he was back by 1648, when his son Josias was born at Easington. Poulson's list of Easington's incumbents shows Henry Collier instituted in December 1639 and nobody formally instituted again until 1715. So Thomas served as a minister put in by Parliament, not as an instituted vicar. The same list notes that a minister named Fox was ejected from Easington for nonconformity in 1662, so Thomas had gone by then. The 2005 report calls him "certainly a Puritan".

**Army chaplain in Ireland, 1649–50.** Anne Laurence's index of Parliament's army chaplains, drawing on the Commonwealth pay warrants (State Papers 28/73), lists Thomas as chaplain to Colonel Le Hunt's regiment and then to Colonel Slade's in 1649–50, during Cromwell's conquest of Ireland. Slade died early in 1650 and his regiment passed to Leigh. In December 1650 Thomas was travelling "on publique service for England". The same entry links him to Josias, which ties the army chaplain securely to the Easington minister.

**The 1650s: two Captain Kenningtons?** A new find changes the picture. On 20 March 1651 the Council of State issued a warrant to six captains, one of them "John Kenington". It authorised them to raise, march and transport their companies into Ireland, together with the men's wives, children and servants, "who are going as planters, as well as soldiers to guard those places". Their household goods were to go free of customs. These companies made up a "regiment of planters" proposed by the Lord Deputy, Henry Ireton. On 31 March the Council told the governors of the port towns to help the regiment's agents hire boats.

So a Captain John Kennington went to Ireland in 1651 with a company of soldier-settlers. That is a year before the Dublin courts martial below, which name only "Capt. Kennington". A John Kennington was later allotted land in Co. Antrim as an adventurer and soldier (1655–56) and signed the Antrim settlers' petition of 1662. The court-martial captain may therefore have been John. The Council's order of 1653 and the Belturbet lease of 1657, however, both say Thomas.
- 26 February 1652: "Capt. Kennington" was a defendant before a court martial at Dublin; on an affidavit, he was given three weeks.
- 18 and 19 March 1652: he sat as one of the officers of the court, alongside the governor of Dublin, Colonel John Hewson, Lieutenant-Colonel William Disney and others.
- 19 March 1652: the same day, he was tried for a false muster. The court found he had not mustered his men to draw pay, so there was no fraud, but convicted him of "an offence or disorder" and gave him a week's imprisonment. He evidently commanded a company.
- 1 February 1653: the Council commissioned "Captain Thomas Kennington" and Mr Thomas Fugill to dig for money and plate hidden by rebels. Fugill was a Drogheda justice of the peace and later one of the commissioners who settled soldiers in the barony of Ardee.
- About 1653–54, barony of Ardee, Co. Louth: the survey of the barony records 300 acres at Marshallrath held "under contract from Capt. Kennington who claims interest therein from the Commonwealth". At Killencoole in Gernonstown parish, 180 acres were held "by way of contract from Capt. Kinningstone and Lieut. Disney". Disney, a governor of Drogheda in the early Commonwealth, sat on the same court martial. Marshallrath was later granted to a Captain Henry Gilbert, another officer who sat on that court.
- 26 October 1657: "Thomas Kennington of Belturbet, Co. Cavan, merchant" leased land from Arthur Weldon of Athy for £100 a year.

**Restoration and Kerry.** Like many ministers who had served the Commonwealth, Thomas probably had no English living to return to after 1660–62. Tony Kennington suggests that the Thomas and Anne Kennington who baptised a son John at Wrawby on 29 December 1663 were this Thomas and his wife, back in the family's home village before leaving for Ireland.

By 1668 he was in Kerry: Lieutenant Arthur Carter of Kilbonane and Listry left "Mr Kennington", minister of Kilbonane, a young heifer. In 1667 Sir William Petty reported that there was only one minister in all the baronies around Kenmare, "ready to perish for want of maintenance". Petty was then founding his English Protestant settlement and ironworks at Kenmare, where Thomas served as vicar of Knockane and Kilgarvan and rector of Kenmare. Leslie records that he died in office in 1673, when Thomas Palmer succeeded him at Kilgarvan and Kenmare.
"""
for c in list(R[T]["checks"]):
    if c.startswith("Captain and chaplain: one man or two?") or c.startswith("What would decide it now: the captain's regiment"):
        R[T]["checks"].remove(c)
R[T]["checks"][1:1] = [
    "Age and identity. A man baptised in February 1623 cannot comfortably be the deacon ordained in 1638 (age 15, with a BA) or the father of a child baptised in 1640 (age 17). Either the minister was born about 1610–15 and the tree's 1623 baptism belongs to another Thomas, or one of these records is misdated. Places to check: the Carlisle ordination papers (Cumbria Archive Centre, Carlisle), which may give his age, his college and his title; the Thornton Curtis register itself for 1610–25; and the Bonby and Thornton Curtis wills (Lincolnshire Archives), especially the Rev. William Kennington's will of 1649.",
    "The captains. There were at least two: Captain John Kenington, who took a company of soldier-settlers to Ireland in 1651 (and is probably the John Kennington of the Antrim settlement), and the 'Captain Thomas Kennington' of the Council's 1653 order. The Dublin court martial names only 'Capt. Kennington'. Whether the minister was ever a captain himself now looks less likely. The likeliest picture is a family group: a minister, a captain and probably a merchant, all of the name, in Ireland in the 1650s. Officers' debentures and the Commonwealth pay accounts (Prendergast papers, King's Inns) would show which captain held which company.",
]
_refs(T, CCED_T, VENN, CSPD51, POUL, LESLIE, FAG)
_recs(T, HANA)

# Hanna
H = "I262558356276"
R[H]["bio"] = """
Hana (Hannah) Kennington, daughter of the Rev. Thomas Kennington, was baptised on 19 April 1640 at Great Ayton in North Yorkshire, where her father had been curate since the previous October. The bishop's transcript of the register names only her father ("Thomae"), not her mother. Nothing more is known of her. If she lived, she would have been in her teens when her father served as an army chaplain in Ireland.
"""
_recs(H, HANA)

# Josias: 1695 commissioner
J = "I262558356155"
R[J]["bio"] = R[J]["bio"].replace(
    "He was also a magistrate.",
    "In 1695 the Irish Parliament named him, with Thomas Palmer, his father's successor at Kenmare, among the Co. Kerry gentlemen and clergy appointed as commissioners under one of that session's acts. The Kerry list also includes Blennerhassetts, Dennys, Crosbies and Henry Petty.\n\nHe was also a magistrate.")
_refs(J, STAT95, LESLIE)

# Robert
RB = "I262558356808"
R[RB]["bio"] = R[RB]["bio"].replace(
    "His eldest son Thomas, baptised at Thornton Curtis on 17 February 1623, took the family to Ireland.",
    "The baptism of a daughter, Anne, at Wrawby on 13 September 1629 confirms the move. The tree makes his eldest son Thomas, baptised at Thornton Curtis on 17 February 1623, the minister who took the family to Ireland. That identification is now in doubt, because the minister was ordained in 1638, when this Thomas was fifteen (see Thomas's page).")
_recs(RB, ANNE29)

# William of Bonby
W = "I262558357702"
R[W]["bio"] = R[W]["bio"].replace(
    "William married Jane Longe at Thornton Curtis on 24 March 1593",
    "The Clergy of the Church of England Database adds that he was instituted vicar of Bonby on 11 August 1595 and licensed as a preacher there on 5 September 1609. It dates his ordination 14 May 1594, a year earlier than Venn. William married Jane Longe at Thornton Curtis on 1 March 1593 (FamilySearch index)")
_refs(W, CCED_W, VENN)
_recs(W, WJL)
