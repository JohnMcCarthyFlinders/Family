"""Captain John Kenington and Lawrence's regiment of planters, 1651; 'Keneslon' of Bennettsbridge, 1659 (25 Dec 2026).
Run from the repo root: python3 tools/research/research_planters.py . Runs once: it skips what is already there.
"""
import json
F = "data/research.json"; R = json.load(open(F, encoding="utf-8")); T, L = "I262558356274", "I262558352597"
B = {T: """**Where were the planters going?** Very probably to Waterford, New Ross and Carrick-on-Suir. On 25 February 1651 Parliament approved Colonel Richard Lawrence's regiment of 1,200 foot "for the planting and guarding" of those three towns. Captain John Kenington's warrant came 23 days later, on matching terms: planters who would also be guards, goods free of customs, and help with boats. The orders as printed do not name the towns for his six captains. But the Council's minutes of 20 and 21 February 1651 show a "regiment of planters" and the Lord Deputy's plan for "the planting of sea ports" going to Parliament through Major Salwey, and what Salwey presented on 25 February was Lawrence's regiment. So the two were very probably the same. But one of the six, Samuel Wade, appears to be the Samuell Wade Esq living in Waterford city in about 1659. The same census has a "John Keneslon gent" at Bennettsbridge, Co. Kilkenny. That may be a misreading of Kenneston or Kennington, or another surname altogether.

**Where was the chaplain?** Slade's regiment had been James Castle's until Castle was killed at Drogheda on 11 September 1649. It went north with Venables that autumn and was at the siege of Clonmel in April and May 1650. That is the only action in the south where a regiment Thomas served is recorded. No account found so far follows Le Hunt's.""",
     L: """**Another possible origin.** In 1651 a Captain John Kenington brought a company of soldier-settlers to Ireland, probably to Waterford, New Ross or Carrick-on-Suir (see the essay "With Cromwell's Army"). Ralph married in Waterford in 1713, so he could descend from that company rather than from the Kerry clergy. No record between 1651 and 1713 has been found to join them. It is a theory."""}
for k, v in B.items():
    if v[:40] not in R[k]["bio"]: R[k]["bio"] += "\n\n" + v
REF = [{"label": "House of Commons Journal, vol. 6, 25 February 1651: propositions granted to Colonel Richard Lawrence", "url": "https://www.british-history.ac.uk/commons-jrnl/vol6/pp540-542"},
       {"label": "Colonel James Castle's (later Slade's, then Leigh's) Regiment of Foot: BCW Regimental Wiki, citing Firth and Davies", "url": "http://wiki.bcw-project.org/commonwealth/foot-regiments/james-castle"},
       {"label": "Pender, A Census of Ireland c.1659, pp. 349 (Wade, Waterford) and 416 ('Keneslon', Bennettsbridge)", "url": "https://www.irishmanuscripts.ie/digital/censusofireland1659/Census%20Of%20Ireland%201659.pdf"}]
o = R[T]["refs"]; R[T]["refs"] = o + [r for r in REF if r["label"] not in {x["label"] for x in o}]
C = "Captain John's destination. Three things would settle it: the Council of State's order book for 20 March 1651 (The National Archives, Kew, SP 25/65, pp. 135-9); pay or muster papers of Lawrence's regiment; and the manuscripts of the 1659 census (Royal Irish Academy), for the name at Bennettsbridge."
if C not in R[T]["checks"]: R[T]["checks"].append(C)
json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
