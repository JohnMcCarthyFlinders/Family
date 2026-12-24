"""The Cromwellian essay: how the Kenningtons came to Ireland, and where they may have fought (25 Dec 2026).
Run from the repo root: python3 tools/essays/with_cromwells_army.py
Same markup and rules as kenningtons_in_ireland.py. John asked for speculation here: every guess must be called a guess.
It is put first in data/essays.json, because it comes first in time.
"""
import json, os
E = []
def h(t, id): E.append({"t": "h", "x": t, "id": id})
def p(*t):
    for x in t: E.append({"t": "p", "x": x})
def fig(file, cap, credit, url="", wide=False, small=False): E.append({"t": "fig", "file": file, "cap": cap, "credit": credit, "url": url, "wide": wide, "small": small, "marks": [], "w": None, "h": None})
def ev(id, cap, small=False): E.append({"t": "ev", "ev": id, "cap": cap, "small": small})
def pair(n=2): E.append({"t": "row", "n": n})
M = "media/essays/"
C = "https://commons.wikimedia.org/wiki/File:"

p("Oliver Cromwell landed at Dublin on 15 August 1649 and sailed home from Youghal at the end of May 1650. In those nine months, and the three years of war that followed, the Kenningtons came to Ireland. At least two men of the name came with the army, and probably three. The longer story of the family is told in [The Kenningtons in Ireland](#/essays/kenningtons-in-ireland).",
  "This essay sets out what the records say about them, then asks which sieges they might have seen, above all around Kilkenny. The first part is evidence. The second is informed guesswork, and is marked as such. One of the guesses may matter: it would put a Kennington beside the family's later home in south Kilkenny sixty years before Ralph.")

h("Why the army came", "why")
p("Ireland had been at war since the rising of October 1641. From 1642 the Catholic Confederates governed much of the country from Kilkenny, which was in effect their capital. In January 1649 they made peace with the King's lieutenant, the Marquess of Ormond. A fortnight later Charles I was beheaded, and Ireland became the likeliest place for his son to begin winning back the throne.{1}",
  "Parliament also wanted Irish land. Since 1642 it had been borrowing from investors, the 'Adventurers', against estates it had not yet conquered. The soldiers' back pay was to come from the same source. Cromwell's army was sent to finish a war, and also to collect a debt.{2}")
fig(M+"cromwell-walker.jpg", "Oliver Cromwell, painted by Robert Walker about 1649, the year he went to Ireland.", "Robert Walker, about 1649. National Portrait Gallery, London, public domain", C+"Oliver_Cromwell_by_Robert_Walker.jpg", small=True)

h("Three Kenningtons", "three")
p("**The chaplain.** [[I262558356274|Thomas Kennington]] was the Puritan minister of Easington in Yorkshire. The army's pay warrants show him in Ireland in 1649 and 1650, first as chaplain to Colonel Le Hunt's regiment and then to Colonel Slade's. By December 1650 he was on his way back to England on public business.{3} He later settled in Kerry, and he is the only one of the three with known descendants.",
  "**Captain John.** On 20 March 1651 the Council of State in London told six captains to raise their companies and take them to Ireland. One was John Kenington. The men were to bring wives, children and servants, since they were 'going as planters, as well as soldiers to guard those places'.{4}",
  "**Captain Thomas.** In 1657 a Captain Thomas Kennington sold 400 acres in Co. Monaghan, part of which was his own reward for service in Colonel John Foulkes's regiment.{5} He may have been the chaplain under another hat, but was more likely a relation.",
  "In the minutes of the Dublin courts martial for 1652 there is also a 'Capt. Kennington', with no first name. He sat as a judge on 18 and 19 March. On the second of those days he was himself tried for a false muster, cleared of fraud, and given a week in prison for disorder.{6} He could be John or Thomas.")
ev("ev-cspd-1651-capt-john-kenington", "The order of 20 March 1651 to six captains, John Kenington among them.")

h("Following the chaplain", "chaplain")
p("Regiments took their colonel's name, so one can be followed through its commanders. Slade's had been Colonel James Castle's. It was one of three regiments that Cromwell singled out for heavy losses at the storming of Drogheda on 11 September 1649, where Castle was shot in the head. Henry Slade, his second in command, took over.{7} So Thomas cannot have been chaplain to 'Colonel Slade's regiment' before that day. If he was at Drogheda, it was with Le Hunt.",
  "After Drogheda the regiment is said to have gone north with Colonel Venables: Carlingford, Newry and Belfast in September, Carrickfergus in November, and a battle near Lisburn in December. By the following spring it was in the south, at the siege of Clonmel. Slade died early in 1650, and William Leigh had the regiment by the end of that siege.{8}",
  "So the first answer is Clonmel. Of all the actions in the south, it is the only one where a regiment Thomas served is recorded. Ireton called it the heaviest repulse the army had met. Hugh Dubh O'Neill held the town with about 1,500 men from Ulster. When the walls were breached in May 1650 he had built a second line behind them, and the attackers were packed into a lane under fire. Cromwell's losses are put at 1,500 to 2,500. O'Neill's men slipped away that night, and the town surrendered on terms.{9} If the chaplain was with his men, he had a great many burials.",
  "Le Hunt is harder to follow. Richard Le Hunt had been a captain of horse in England. He settled at Cashel, Co. Tipperary, and his descendants were later at Artramont, near Wexford.{10} No account found so far says where his regiment fought.")

h("The war around Kilkenny", "kilkenny")
fig(M+"cromwell-map.png", "The war in the south-east. Each place is given the date it was taken. Three of them were set aside for soldier-planters the next year.", "Drawn for this site. Coastline: Natural Earth, public domain", "", wide=True)
p("The war reached south Kilkenny from Wexford, which was sacked on 11 October 1649. New Ross gave up on 19 October. Cromwell's engineers then bridged the Barrow there with boats, and in mid-November the army crossed into Co. Kilkenny. The garrison of Inistioge fled. The bridge at Thomastown had been broken down, so the troops turned back, taking Knocktopher castle on the way. On 19 November a mounted column surprised Carrick-on-Suir, and five days later its garrison of about 700 beat off a counter-attack that cost the Irish some 500 dead.{11}",
  "The main army passed through Carrick to besiege Waterford. That march must have skirted the later Kennington country, between Knocktopher and the Suir. Rain and sickness beat the besiegers, and they gave up on 2 December. More than 1,000 of them are said to have died of disease.{12}",
  "The second campaign began at the end of January 1650. Callan fell in February. In March two forces closed on Kilkenny: Cromwell's own, and one under Colonel Hewson, governor of Dublin, who had gathered 3,000 men from the garrisons around the capital. Hewson took Leighlinbridge on 19 March and met Cromwell at Gowran. The castle there surrendered on 21 March, after its walls were breached. The ordinary soldiers were spared. All but one of the officers were shot, and a priest was hanged.{13}",
  "Kilkenny was summoned the next day. Plague had cut the 1,200 men sent to defend it to about 300 fit to fight. The first assaults on the breach, near Talbot's Tower, were thrown back. Other parties took Irishtown and St John's, and Sir Walter Butler gave up the city on terms on 27 March. The townspeople paid £2,000 to be spared plunder.{14} Soldiers were quartered in St Canice's Cathedral, and the Ormond tomb was destroyed.{15}")
pair()
fig(M+"talbots-tower.jpg", "Talbot's Tower, Kilkenny, at the corner of the town wall near which the breach was made.", "A.-K. D., CC BY-SA 4.0 (cropped)", C+"Talbot's_Tower_2018.png")
fig(M+"granny-castle-1830.jpg", "Granny Castle on the Suir, in the barony of Iverk, with Waterford in the distance. The army sent for heavy guns to take it in the spring of 1650.", "Drawn on stone by J.D. Harding from a sketch by R. O'C. Newenham, 1830. British Library, public domain", C+"NEWENHAM(1830)_p157_KILKENNY_-_GRANNY_CASTLE.jpg")
p("Granny Castle, a few miles from Rathkieran, was taken the same year. One history credits Colonel Sadleir and local accounts credit Colonel Axtell, the new governor of Kilkenny.{16} Waterford itself surrendered on 10 August 1650, with plague inside the walls.")

h("Which of these could a Kennington have seen?", "where")
p("No record places a Kennington by name at any battle or siege. What follows weighs the regiments and the dates.")
E.append({"t": "table", "cap": "How likely is each action?", "rows": [
  ["September 1649", "Storming of Drogheda", "Possible for the chaplain, but only with Le Hunt, whose movements are unknown."],
  ["Autumn 1649", "Newry, Belfast, Carrickfergus", "Fairly likely for the chaplain, if he had joined Slade's by then."],
  ["Oct–Dec 1649", "Wexford, New Ross, Carrick, first siege of Waterford", "Possible for the chaplain, but only with Le Hunt. Slade's was in Ulster."],
  ["March 1650", "Leighlinbridge, Gowran, Kilkenny", "A guess for the chaplain. Slade's had to get from Ulster to Clonmel, and Hewson's column was the obvious one to join."],
  ["April–May 1650", "Siege of Clonmel", "The likeliest for the chaplain. Slade's regiment is recorded there."],
  ["August 1650", "Surrender of Waterford", "Possible for the chaplain. He was in Ireland until about December."],
  ["1649–50", "Every action above", "Very unlikely for Captain John. He was still raising his company in March 1651."],
  ["From 1651", "Garrison at Waterford, New Ross or Carrick", "Probable for Captain John. See below."]]})
p("The Kilkenny guess deserves explaining. An army moving from Ulster to Clonmel would come through Dublin and down the Barrow, and that is the road Hewson took from Dublin in late February. His force was made up from whatever troops were within reach. If Slade's men went with him, the chaplain saw Gowran and Kilkenny. If they followed later, he passed through a plague-stricken city a few weeks after it fell. Either way he probably crossed the county.",
  "Captain Thomas points elsewhere. A Colonel Foulkes held Drogheda for Parliament from 1647 to the summer of 1649, and the land dealings of 'Capt. Kennington' in the early 1650s were nearby, in Co. Louth.{17} His war was probably in north Leinster.")

h("Captain John's planters", "planters")
p("The best lead to Kilkenny comes after the fighting. In December 1650 Henry Ireton, Cromwell's deputy, wrote to Parliament from Waterford with a plan. Colonel Richard Lawrence would raise a regiment of 1,200 foot in England, 'for the planting and guarding' of **Waterford, New Ross and Carrick-on-Suir**, 'with other places adjacent'. They would be given houses inside the walls, at half the old rent or less, and land within two miles. Their household goods would come in free of customs, and port officials would help them find boats. Parliament agreed on 25 February 1651.{18}",
  "John Kenington's order came 23 days later. His men too were planters who would guard the places they were sent to. Their goods too were to go free of customs. On 31 March the Council asked the port towns to help this 'regiment of planters' hire boats, saying that the Lord Deputy had proposed it. One of its agents was Thomas Noone, another of the six captains.{19}",
  "The orders to the six captains, as printed, do not name their towns. But the Council's minutes join the two ends. On 20 February its Irish Committee reported on 'sending a regiment of planters over to Ireland'. The next day the Council told Major Salwey to take to Parliament the Lord Deputy's propositions 'concerning the planting of sea ports in Ireland'. What Salwey read to the House four days later was the plan for Lawrence's regiment.{26} The regiment of planters and Lawrence's regiment were very probably one and the same. There is one more sign. In the 'census' of about 1659, a **Samuel Wade**, esquire, is living in Waterford city. Captain Samuel Wade was one of the six.{20}")
ev("ev-census-1659-waterford-wade", "Waterford's west ward, about 1659, with Samuel Wade in the third line of names.")
p("So Captain John Kenington very probably brought his company, with their families, to Waterford, New Ross or Carrick in 1651. The barony of Iverk lies along the Suir between Carrick and Waterford. Rathkieran, where [[I262558352597|Ralph Kennington]] lived in the 1720s, is about six miles from Waterford and nine from Carrick.",
  "The scheme was only partly a success. Catholics were ordered out of Waterford to make room, but by 1659 the newcomers were only a narrow majority inside the walls: 538 English to 412 Irish in the three city wards.{21} No Kennington is among the leading citizens named there, and a search of the New Ross corporation minutes from 1658 onwards found none. If John's company settled, he did not stay to become a notable. A John Kennington had land in Co. Antrim by 1656, and may be the same man.")

h("John 'Keneslon' of Bennettsbridge", "keneslon")
p("The same census has one more puzzle. At Bennettsbridge, on the Nore below Kilkenny, it lists 22 people, two of them English, and names two gentlemen: Henry Fogg and John 'Keneslon'.{22}",
  "It is not a surname found anywhere else in the census. The printed book was made from old handwritten copies, and an uncrossed t is easily read as an l, which would give 'Keneston'. The Kennington captain was once written 'Kinningstone' in Louth. So this could be John Kenington, eight years on, living as a gentleman a day's walk north of Iverk. It could as well be a Keniston or a Kynaston, which are separate families. It cannot be settled from the printed page.",
  "The place itself suggests what he was. Bennettsbridge had been confiscated in 1653 from the Blanchvilles, who had been prominent Confederates. Colonel Axtell, the governor of Kilkenny, had built 'one good stone house' there.{27} So in 1659 Fogg and Keneslon were newcomers on a Catholic family's land. In April 1663 the Blanchvilles won it back. Fogg can be followed a little further, as one of the county's poll-tax commissioners in March 1661. Keneslon cannot. He is not on that list, nor in the hearth tax roll for Kilkenny city in 1665.{28} If he was a tenant at Bennettsbridge, he may have had to leave when the Blanchvilles returned.",
  "The 1661 list holds one more name to follow: Henry Slade, esquire, a few names before Fogg.{29} Thomas Kennington's colonel was a Henry Slade. He had been dead for eleven years, so this was another man, perhaps a son. If so, the chaplain's old regiment had left a family in Co. Kilkenny too.")
ev("ev-census-1659-bennettsbridge", "Bennettsbridge, about 1659: 'Henry Fogg gent John Keneslon gent'.")

h("What they left behind them", "after")
p("The land settlement followed the war. An Act of 1652 took the estates of most Catholic landowners, who were to be given smaller ones in Connacht. Across Ireland, Catholics had about half the land in 1641 and a fifth by 1670.{23} In Co. Kilkenny, land was set out for Colonel Stubbers's regiment.{24} In Iverk the Daltons lost Kildalton to Colonel John Ponsonby, whose descendants would be the Kenningtons' landlords. The Strongs lost Belline, and Tibberaghny castle passed to another Cromwellian officer.{25}",
  "The people mostly stayed. In 1659 Iverk had 1,358 Irish and 99 English. The new owners needed tenants, and many soldiers sold their allotments and went home, as Captain Thomas sold his. The country that Ralph Kennington came to was one of English landlords and Irish neighbours, with a thin scatter of Protestant farmers and tradesmen between them. It had been made by the army his family came with.")

h("Does this change Ralph's story?", "ralph")
p("It adds a rival. Until now the best guess has been that Ralph, born about 1690, came from the Kerry clergy: the chaplain Thomas and his son [[I262558356155|Josias]]. That is still a good guess. But Ralph first appears in Waterford, where he married in 1713, and Waterford was the chief town of the 1651 plantation. A grandson of someone in Captain John's company would be the right age and in the right place.",
  "There is no record of a Kennington in Waterford between 1651 and 1713 to join the two, and until one turns up this remains a theory. Five things could test it: the hearth tax of 1664 for the barony of Gowran, printed in the Irish Genealogist, for whoever was then at Bennettsbridge; the manuscript of the 1659 census, for the Bennettsbridge name; the Council of State's order book for March 1651, for the towns; the pay and muster papers of Lawrence's regiment; and Waterford's surviving parish registers and corporation books from the 1650s on.")

SOURCES = [
 ["Denis Murphy, Cromwell in Ireland (1883; 1902 edition), chapter 1", "https://archive.org/details/cromwellinirelan1902murp"],
 ["The Down Survey of Ireland project (History Ireland), on debts to Adventurers and soldiers paid in land", "https://historyireland.com/the-down-survey-of-ireland-project/"],
 ["Anne Laurence, Parliamentary Army Chaplains 1642-51 (Oxford thesis, 1981), Table X and the index entry for Kennington, citing TNA SP 28/73", "https://ora.ox.ac.uk/objects/uuid:136e619f-e86b-4184-a247-1bc6c6a81b64"],
 ["Calendar of State Papers Domestic, 1651, p. 522", "https://archive.org/details/abd6186.0003.001.umich.edu/page/522/mode/1up"],
 ["Sale of 13 June 1657, recited in a deed of 1662 (FamilySearch)", "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSL4-2QJH-W"],
 ["H. MacLean, I. Gentles and M. Ó Siochrú (eds), 'Minutes of courts martial held in Dublin in the years 1651-3', Archivium Hibernicum 64 (2011)", "#/person/I262558356274"],
 ["Cromwell to Speaker Lenthall, 17 September 1649", "http://www.olivercromwell.org/Letters_and_speeches/letters/Letter_106.pdf"],
 ["Colonel James Castle's Regiment of Foot, BCW Regimental Wiki, citing Firth and Davies, The Regimental History of Cromwell's Army. The month of the Lisburn battle is from the same page", "http://wiki.bcw-project.org/commonwealth/foot-regiments/james-castle"],
 ["Murphy, pp. 327-43; Richard Bagwell, Ireland under the Stuarts, vol. 2, chapter 32. They date the assault to 9 May; the articles of surrender are dated 18 May", "https://www.gutenberg.org/files/53916/53916-h/53916-h.htm"],
 ["Cromwell's army officers (British History Online), Le Hunt; Le Hunte estate (Landed Estates database)", "https://landedestates.ie/estate/3704"],
 ["The Waterford campaign, 1649 (BCW Project); Murphy, pp. 219-23", "https://bcw-project.org.uk/military/third-civil-war/cromwell-in-ireland/waterford"],
 ["Murphy, p. 228; the BCW Project's account agrees on the scale", "https://archive.org/details/cromwellinirelan1902murp"],
 ["The siege of Kilkenny, 1650 (BCW Project); Hewson's march, Murphy, pp. 281-92", "https://bcw-project.org.uk/military/third-civil-war/cromwell-in-ireland/kilkenny"],
 ["John E. Kerry Keane, 'The Cromwellian Siege of Kilkenny', Old Kilkenny Review (1964)", "https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2021/05/OKR1964-75-John-E-Kerry-Keane-The-Cromwellian-Siege-of-Kilkenny.pdf"],
 ["Murphy, pp. 313-17", "https://archive.org/details/cromwellinirelan1902murp"],
 ["Murphy, pp. 291 and 320-1, for the guns and Sadleir; the Axtell account is widely repeated, for instance at Geograph Ireland", "https://www.geograph.ie/photo/6525971"],
 ["On Foulkes at Drogheda: a Maynooth thesis on the seventeenth-century town. On the Louth lands: H. O'Sullivan, Journal of the County Louth Archaeological Society 21:4 (1988), cited on Thomas's page", "https://mural.maynoothuniversity.ie/id/eprint/5242/1/Kevin_McKenny_20140718104429.pdf"],
 ["House of Commons Journal, vol. 6, 25 February 1651: propositions granted to Colonel Richard Lawrence", "https://www.british-history.ac.uk/commons-jrnl/vol6/pp540-542"],
 ["Calendar of State Papers Domestic, 1651, p. 120", "https://archive.org/details/abd6186.0003.001.umich.edu/page/120/mode/1up"],
 ["S. Pender (ed.), A Census of Ireland, circa 1659, p. 349", "https://www.irishmanuscripts.ie/digital/censusofireland1659/Census%20Of%20Ireland%201659.pdf"],
 ["Richard Lawrence, Dictionary of Irish Biography; Pender, p. 349 (373, 246 and 331 people in the three wards)", "https://www.dib.ie/biography/lawrence-richard-a4723"],
 ["Pender, p. 416, and the index, which has the same spelling. Iverk's totals are on p. 419", "https://www.irishmanuscripts.ie/digital/censusofireland1659/Census%20Of%20Ireland%201659.pdf"],
 ["'To Hell or to Connacht': Expropriation, Inequality, and Local Legacies of Settler Colonialism, International Organization (2026)", "https://www.cambridge.org/core/journals/international-organization/article/to-hell-or-to-connacht-expropriation-inequality-and-local-legacies-of-settler-colonialism/805564D91100463C60FFA47F603F93DC"],
 ["J.P. Prendergast, The Cromwellian Settlement of Ireland, tables at about pp. 216-19", "https://archive.org/stream/cromwelliansettl00prenuoft/cromwelliansettl00prenuoft_djvu.txt"],
 ["Templeorum parish history", "http://homepage.eircom.net/~templeorum/historyone.htm"],
 ["Calendar of State Papers Domestic, 1651, pp. 55-6 (20 and 21 February); House of Commons Journal, 25 February 1651, as note 18", "https://archive.org/details/abd6186.0003.001.umich.edu/page/56/mode/1up"],
 ["Mary Breen, The Civil Parish of Treadingstown (In the Shadow of the Steeple, vol. 1)", "http://homepage.tinet.ie/~duchas/steeples/SteepleVol1/treadingstown.htm"],
 ["T.G. Fewer, 'The hearth money roll of 1665 for the City of Kilkenny', Old Kilkenny Review (2001)", "https://kilkennyarchaeologicalsociety.ie/wp-content/uploads/2025/06/OKR2001-89-T-G-Fewer-The-hearth-money-roll-of-1665-for-the-City-of-Kilkenny-extracted-from-the-Kilkenny-Moderator-1892.pdf"],
 ["Poll-money ordinance of 1 March 1660/1, printed in Pender, p. 640", "https://www.irishmanuscripts.ie/digital/censusofireland1659/Census%20Of%20Ireland%201659.pdf"],
]
ESSAY = {"id": "with-cromwells-army", "title": "With Cromwell's Army", "sub": "How the Kenningtons came to Ireland, 1649 to 1659",
         "side": "maternal", "date": "25 December 2026", "hero": M+"granny-castle-1830.jpg",
         "intro": "A chaplain, two captains and a conquest: what the records say, which sieges they may have seen, and a new lead to south Kilkenny.",
         "blocks": E, "sources": SOURCES}

if __name__ == "__main__":
    f = "data/essays.json"
    old = json.load(open(f, encoding="utf-8")) if os.path.exists(f) else []
    out = [ESSAY] + [x for x in old if x["id"] != ESSAY["id"]]
    json.dump(out, open(f, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print("essays:", [x["id"] for x in out], "| words:", sum(len(b["x"].split()) for b in E if b["t"] == "p"))
