"""Entries for the Westcourt Rices added on 2 January 2027: Edmond Rice of Westcourt and his wife,
Robert Rice and Margaret Tierney, Blessed Edmund Rice, John and Margaret Tearney of Maxtown, and the
placeholder for Richard of Tullamaine's father. Run once from the repo root."""
import json
F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))

WALSH = {"label": "F. R. Walsh, 'Edmund Ignatius Rice', Old Kilkenny Review (1966), 71-2",
         "url": "https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2021/03/OKR1966-71-Dr-F-R-Walsh-Edmund-Ignatius-Rice.pdf"}
KEOGH = {"label": "D. K. Keogh, Edmund Rice (1762-1844) and the genesis of a religious congregation (2007), 29-31",
         "url": "https://theses.gla.ac.uk/71877/1/10394124.pdf#page=50"}
WILL87 = {"label": "Notes from the lost will of Robert Rice of West Court, 21 September 1787: Betham, vol. 60, no. 375, pages 143-4",
          "url": "https://www.familysearch.org/ark:/61903/3:1:3QS7-99L4-FQ6M"}
WILL71 = {"label": "Notes from the lost will of Patrick Rice of Attateenoe, proved 21 February 1771: Betham, vol. 60, no. 112, pages 43-4",
          "url": "https://www.familysearch.org/ark:/61903/3:1:3QS7-99L4-FQVB"}
SHELLY = {"label": "T. Shelly, 'Transcripts from the monuments in Callan church', Transactions of the Ossory Archaeological Society 1 (1874-79), 288-9",
          "url": "https://sources.nli.ie/Record/PS_UR_090269"}
GRAVES = {"label": "St Mary's churchyard, Callan (Harte and Phelan, 1974): tomb 67, John Tearney; tomb 66, the burial place of Edmund Rice's parents",
          "url": "https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2019/03/callan-st-marys-graveyard-kas.pdf"}
L1742 = {"label": "Lease of part of Maxtown to John Tearny, farmer, 1742: Registry of Deeds book 141, page 532, memorial 98386",
         "url": "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSH3-7SSP"}
L1758 = {"label": "Lease of Maxtown and Corbally to John and Daniel Tearney, 24 October 1758: book 213, page 586, memorial 143420",
         "url": "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSN1-19PY-X"}
CB = {"label": "Christian Brothers, European Province: 'Blessed Edmund Rice'",
      "url": "https://christianbrothers.eu/blessed-edmund-rice/"}

NEW = {
 "IRICEEDMOND_WX": {
  "bio": "Edmond Rice farmed at Westcourt, just west of Callan, Co. Kilkenny. The farm was about 150 acres, "
         "held of Lord Desart at two sovereigns an acre. He was one of the men who applotted the parish tithe in "
         "1754, and in 1757 he made the farm over to his son Robert. He was still alive in 1771, when his brother "
         "Patrick Rice of Attateenoe left a will naming him.\n\nHe was the grandfather of Blessed Edmund Rice, "
         "who founded the Christian Brothers. His wife's name has not been found.\n\n**How he fits this family.** "
         "Richard Rice of Tullamaine, John's four times great-grandfather, was said by a descendant in 2013 to "
         "have been a first cousin of Blessed Edmund. If that is right, Richard's father was one of Edmond's sons, "
         "and Edmond is Richard's grandfather. No record has been found that joins the two branches, so the two "
         "links below him on this tree are marked as needing verification.",
  "records": [WALSH, KEOGH, WILL71],
  "checks": [
   "The tradition needs a record: a lease, a will or a gravestone placing a son of Edmond Rice at Tullamaine, or "
   "naming Richard of Tullamaine's father. The best candidates are the nephews Richard and Laughlin Rice in the "
   "1771 will of Patrick Rice of Attateenoe.",
   "His wife's name may be in a marriage settlement of the 1720s or 1730s in the Registry of Deeds, or in "
   "Normoyle's A Tree is Planted (1976), which has a genealogy of the family and is not online.",
   "The 1757 assignment to Robert has not been found in the Registry of Deeds. Walsh gives the year but no "
   "reference. Searched December 2026 in the grantor and land indexes without success.",
  ],
 },
 "IUNK_RICE_WX": {
  "bio": "This placeholder stands for the wife of Edmond Rice of Westcourt, and so for the paternal grandmother "
         "of Blessed Edmund Rice. Her name is not known. No published account of the family names her, and the "
         "lost wills of 1771 and 1787, which survive only as notes, do not reach back to her.",
  "records": [],
  "checks": [
   "A marriage settlement in the Registry of Deeds would name her and her family. Edmond's children were born "
   "from about the 1720s, so look in the grantor index under Rice before 1740.",
   "Normoyle's A Tree is Planted (1976) has a genealogy of the Rices and is not online. It may name her.",
  ],
 },
 "IRICEUNK_TM": {
  "bio": "This placeholder stands for the father of Richard Rice of Tullamaine. His name is not known.\n\n"
         "A descendant of the Tullamaine family wrote in 2013 that Richard was a first cousin of Blessed Edmund "
         "Rice. A first cousin would be the son of one of Edmund's father's brothers, so the man who belongs here "
         "is a son of Edmond Rice of Westcourt.\n\nTwo names fit. The will of Patrick Rice of Attateenoe, proved in "
         "1771, names his nephews Richard, Michael, Laughlin and Maurice Rice, along with Robert of Westcourt. "
         "Michael of Waterford and Mrs Croak were Robert's brother and sister, so Richard and Laughlin were "
         "probably his brothers too, and either could be the father of Richard of Tullamaine, who was born about "
         "1770. Nothing found so far names him, and the link is marked as needing verification.",
  "records": [WILL71, WILL87],
  "checks": [
   "What would settle it: a lease or a will naming a Richard or Laughlin Rice at Tullamaine between about 1760 "
   "and 1800, or a baptism for Richard of Tullamaine in the Callan Catholic registers, which begin in 1821 and so "
   "are too late. Searched December 2026: no registered lease from the Ashbrooks to a Rice at Tullamaine.",
   "DNA would test it. A descendant of Edmund's brothers Richard or Michael, compared with descendants of John "
   "Rice of Tullamaine in Queensland, would show whether the two families are related at this distance.",
   "The two AncestryDNA matches behind this line are both 10 centimorgans, at the sixth-cousin range, and they "
   "descend through men another member's tree makes sons of Robert Rice. At that size a match can arise by "
   "chance, so they are not evidence on their own.",
  ],
 },
 "IRICEROBERT_WX": {
  "bio": "Robert Rice took over the Westcourt farm near Callan from his father Edmond in 1757, about 150 acres "
         "held of Lord Desart for £300 a year. The same year he married Margaret Tierney, a widow with two "
         "daughters, Joan and Jane Murphy. They had seven sons, of whom the fourth was Edmund Ignatius Rice, "
         "who founded the Christian Brothers.\n\nHe was a market juror for Callan in 1762 and took the oath of "
         "allegiance in 1779, under the laws that were then easing the restrictions on Catholics. He made his will "
         "on 21 September 1787 and it was proved on 11 December, so he died between those dates. The will itself "
         "was destroyed in 1922; what survives is the note Sir William Betham made of it. It names his wife "
         "Margaret, his sons, his stepdaughters Jane and Joan Murphy, his brother Michael of Waterford, his uncle "
         "Patrick and his cousin Maurice Rice.\n\nHe and Margaret are buried at St Mary's, Callan, under a table "
         "tomb against the church wall, too worn to read.",
  "records": [WALSH, KEOGH, WILL87, WILL71, GRAVES, CB],
  "checks": [
   "The assignment of the farm in 1757 has not been found in the Registry of Deeds. Walsh gives the year only. "
   "It would name his father, and perhaps his intended marriage.",
   "His marriage to Margaret Tierney in 1757 is known from Walsh alone. The Callan Catholic registers begin in "
   "1821, so any record would be a marriage settlement in the deeds.",
   "His first wife, if he had one, is unrecorded. Walsh says Margaret was a widow when she married him, but says "
   "nothing about him.",
  ],
 },
 "ITIERNEYMARGARET_WX": {
  "bio": "Margaret Tierney was the mother of Blessed Edmund Rice. She was a daughter of John Tierney of Maxtown, "
         "a townland a few miles east of Callan. Her first husband was a Murphy and they lived at Minauns; their "
         "daughters were Joan and Jane. She married Robert Rice of Westcourt in 1757, and they had seven sons. "
         "Joan Murphy kept house for Edmund after his wife died.\n\nShe was still living in September 1787, when "
         "Robert named her in his will.\n\n**Her mother is uncertain.** The stone her family put up in Callan in "
         "1777 names Margaret, wife of John Tearney, and a daughter Margaret among the children buried with him. "
         "Since Robert's wife was alive ten years later, the daughter on the stone cannot be her. Either John had "
         "two daughters of the name, or the children's names were cut at different times, or the link between the "
         "stone and Edmund's family, which comes from Thomas Shelly in the 1870s, is wrong.",
  "records": [WALSH, KEOGH, WILL87, SHELLY, CB],
  "checks": [
   "Her own baptism and her marriages are both beyond the registers, which begin at Callan in 1821. A marriage "
   "settlement for either marriage would name her father and perhaps her mother.",
   "Her first husband's name is not known beyond 'Murphy'. A Thomas Murphy held part of Maxtown in 1742, beside "
   "John Tearny, which is worth testing but proves nothing on its own.",
   "To settle the two Margarets: look for a burial or a death date for the daughter Margaret named on the 1777 "
   "stone, and check whether the inscription was cut at one time or added to.",
  ],
 },
 "IRICEEDMUND1762": {
  "bio": "Edmund Rice was born at Westcourt, near Callan, in 1762, the fourth of Robert Rice and Margaret "
         "Tierney's seven sons. At seventeen he went to Waterford to be apprenticed to his uncle Michael Rice, a "
         "victualler who supplied the ships, and in time he ran the business himself. He married in about 1785; "
         "his wife died young, leaving a daughter.\n\nIn 1802 he sold up and opened a school for poor boys in New "
         "Street, Waterford, and then built Mount Sion. From that beginning came the Congregation of Christian "
         "Brothers and the Presentation Brothers, whose schools spread through Ireland and far beyond it. He died "
         "at Mount Sion on 29 August 1844 and was beatified in 1996.\n\nHe is on this tree because of a family "
         "tradition that Richard Rice of Tullamaine was his first cousin. That link has not been proved, and the "
         "two steps between them are marked as needing verification.",
  "records": [WALSH, KEOGH, CB, WILL87],
  "checks": [
   "Published lives of Edmund give his family in detail but none names the Tullamaine Rices. Normoyle's A Tree is "
   "Planted (1976) has a genealogy of the family and plans of the graveyards at Grove and Tullamaine; it is not "
   "online, and a copy should be looked at.",
  ],
 },
 "ITEARNEYJOHN_MX": {
  "bio": "John Tearney farmed at Maxtown, a townland east of Callan. In 1742 Brien O'Brien let him part of "
         "Maxtown at £41 a year, with other tenants on the rest, and the lease was registered in 1751. In 1758 "
         "O'Brien let the whole of Maxtown and Corbally, nearly 88 plantation acres, to John and Daniel Tearney "
         "together. How Daniel was related to him no record says.\n\nAn article of 1966 names him as the father "
         "of Margaret, the mother of Blessed Edmund Rice. A stone put up in St Mary's churchyard, Callan, in "
         "1777 by his widow Margaret and his son William remembers John Tearney of Westcourt, who died on 14 "
         "March aged 60, and his children Thomas, Mary and Margaret. The year of his death is not cut on it. "
         "Thomas Shelly, who copied the inscription in the 1870s, calls it the monument of Edmund Rice's "
         "grandparents, and says the slab was later moved to lie over the graves of the Rices of Westcourt.",
  "records": [WALSH, SHELLY, GRAVES, L1742, L1758, KEOGH],
  "checks": [
   "His wife's maiden name is not known, and no record names Margaret, Edmund's mother, among his children.",
   "Daniel Tearney, who held Maxtown with him in 1758 and alone from 1780, is kept off this tree until a record "
   "names the relationship.",
   "An older Tearney stone at Tullamaine remembers Daniel Tearney, who died in 1727 aged 87, and his wife "
   "Margaret, who died in 1737. It was put up by John and Mary Tearney. No record joins them to this family.",
   "Worth trying: a Maxtown or Westcourt settlement, will or assignment naming John with William or Margaret, in "
   "the Registry of Deeds land index for Kilkenny (film 008076911, Maxtown at images 113-120).",
  ],
 },
 "ITEARNEYMARGARET_MX": {
  "bio": "Margaret Tearney was the wife of John Tearney of Maxtown and Westcourt. With her son William she put up "
         "the stone in St Mary's churchyard, Callan, in 1777, after her husband's death. Her maiden name is not "
         "known.\n\nWhether she was the mother of Margaret, who married Robert Rice in 1757, is an open question: "
         "the stone names a daughter Margaret among the children buried with John, while Robert's wife Margaret "
         "was still alive in 1787. The inscription does not say that she bore all of John's children.",
  "records": [SHELLY, GRAVES, WALSH],
  "checks": [
   "Her maiden name would come from a marriage settlement in the Registry of Deeds, or from a will.",
   "Her son William Tearney, named on the stone, has not been found in any other record. Searches in December "
   "2026 and January 2027 combining William Tearney or Tierney with Callan, Westcourt, Maxtown and 1777 found "
   "nothing.",
  ],
 },
}
for k, v in NEW.items():
    R.setdefault(k, v)

# Richard's own entry: say where the line now goes, and drop the note that the Ancestry trees were rejected
r = R["IRICERICHARD1770"]
OLD = "Richard is said to have been a first cousin of Edmund Rice of Westcourt, Callan, founder of the Christian Brothers. It is a family tradition, reported by a descendant in 2013, and no record of it has been found yet."
NEWP = ("Richard is said to have been a first cousin of Edmund Rice of Westcourt, Callan, founder of the Christian "
        "Brothers. It is a family tradition, reported by a descendant in 2013, and no record of it has been found "
        "yet. The tradition is now shown on the tree: Richard's father appears as an unnamed son of Edmond Rice of "
        "Westcourt, Edmund's grandfather. Both links are orange, which on this site means they need verification.")
if OLD in r["bio"]:
    r["bio"] = r["bio"].replace(OLD, NEWP)
C = ("Two AncestryDNA matches support the Westcourt link only weakly. Both share 10 centimorgans with John, at the "
     "sixth-cousin range, and both descend through men whom another member's tree makes sons of Robert Rice: Thomas "
     "(1758-1833) and Michael (1773-1836). Segments that small turn up by chance between unrelated people, and the "
     "trees behind them are unsourced, so they are a reason to keep looking rather than evidence in themselves.")
if C not in r["checks"]:
    r["checks"].append(C)
json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
