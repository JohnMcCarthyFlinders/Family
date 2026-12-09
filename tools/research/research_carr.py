# William Warren Carr: origins (exec'd from research.py)
FSC = "https://www.familysearch.org/ark:/61903/1:1:"
def fsr(label, ark): return {"label": label + " (FamilySearch index)", "url": FSC + ark}
PRISON = {"label": "Kilkenny prison general register, October 1911, no. 413 (Ireland, Prison Registers; FamilySearch image)", "url": "https://www.familysearch.org/ark:/61903/1:1:689B-12T4"}
GV = {"label": "Griffith's Valuation, Queen's County (1850): Henry Carr, Main Street, Ballyroan (askaboutireland.ie)", "url": "https://www.askaboutireland.ie/griffith-valuation/index.xml?action=doNameSearch&Freetext=true&familyname=Carr&firstname=Henry&baronyname=&countyname=QUEEN%27S&unionname=&parishname="}
IGM = {"label": "Civil marriage of Henry Carr and Mary Warren, Abbeyleix, 6 Dec 1855 (irishgenealogy.ie; register image)", "url": "https://www.irishgenealogy.ie/view/?record_id=cima-3248037"}
IGD = {"label": "Civil death of Henry Carr, Abbeyleix district, 1894, aged 66 (irishgenealogy.ie)", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-3997105"}
IGG = {"label": "Civil marriage of George Carr and Henrietta Johnstone, Abbeyleix, 24 Jun 1889 (irishgenealogy.ie)", "url": "https://www.irishgenealogy.ie/view/?record_id=cima-2156102"}

W = "I262552053402"
R[W]["bio"] = """
William Warren Carr came from the Protestant farming country around Abbeyleix and Ballinakill in Queen's County (Laois). He gave his own birthplace as Lisbigney, a townland just outside Ballinakill, and he was born about 1857–58.

**His parents.** When he married in 1891, William named his father as Henry Carr, farmer. On 6 December 1855 a Henry Carr, son of another Henry, married Mary Warren, daughter of William Warren, at Abbeyleix. Lisbigney lies in the Abbeyleix registration district. Three things point to this couple as William's parents:
- The date fits a first son born about 1857.
- The place is the same.
- William's unusual middle name is his mother's maiden name, and her father was a William Warren.

Civil registration of births began only in 1864, which is why William has no birth certificate. Henry and Mary's later children do appear in the Abbeyleix birth registers: John Thomas Carr, born 3 June 1865, and George Carr, born 21 February 1868. A John Thomas Carr born in Ireland in 1865 or 1866, son of Henry, married in New York in 1889. A George Carr married Henrietta Johnstone at Abbeyleix in 1889. In 1901 a George A. Carr (born 1868 in Queen's County, Church of Ireland) was living at Haywood Demesne, Ballinakill, with Henrietta, and was working as an agent. That George was very probably William's brother.

The family was probably not poor. Griffith's Valuation (1850) lists a Henry Carr renting property on Main Street, Ballyroan, three miles from Abbeyleix, from the Rev. William N. Guinness. That may have been either Henry. A Henry Carr died in the Abbeyleix district late in 1894, aged 66, so born about 1828, which fits the bridegroom of 1855.

**Kilkenny.** How William came to west Kilkenny is not known. He married Sarah Daniel in Kilmoganny Church on 9 November 1891, when he was in his early thirties, and they settled at Raheenarran in the Boolyglass district.
- The 1901 census finds William with Sarah and six children under eight, the youngest a newborn. His occupation was transcribed as "farmer servant".
- By 1911 he was a farmer. Sarah said they had had ten children in 19 years of marriage, seven of them living. The family was Church of Ireland.

**In Kilkenny gaol, 1911.** On 2 October 1911 William was convicted at Kilmoganny petty sessions, before G. J. Greene, J.P., on two charges of trespass in pursuit of game. He was sentenced to fourteen days' imprisonment on each charge, the second term to follow the first. The register also notes sums of money, apparently fines and costs that he had not paid. He was committed to Kilkenny prison on 21 October. The prison register describes him as aged 54 and 5 ft 8½ in tall, with brown hair, grey eyes and a fresh complexion. He could read and write, was married and a member of the Church of Ireland, and was a farmer of 50 acres at Raheenarran. His next of kin was his wife Sarah, and his birthplace was "Lisbigney, Ballinakill". It is this record, in his own words, that fixes where he came from.

**Later years.** His son Albert died of wounds in France in January 1918. William died at Raheenarran on 31 March 1922, aged 64, with his son James present, and is buried at Hugginstown.
"""
R[W]["checks"] = [
    "That Mary Warren was William's mother is a strong inference, from the 1855 marriage, his father's name, his middle name and his birthplace, but it has not yet been read in a record that names her as his mother. His baptism, about 1857, would be in the Church of Ireland registers of Ballinakill or Abbeyleix (check the Representative Church Body Library in Dublin, or Laois Heritage). His death certificate (1922) does not name parents.",
    "The 1855 marriage register image at irishgenealogy.ie would give Henry and Mary's addresses, the church, and the fathers' occupations. It can be opened from the link below but could not be read here.",
    "His age is 41 in 1901, 54 in the prison register of October 1911 and 53 in the 1911 census, so he was born about 1857–58.",
    "The tree had his death as September 1922 at Carrick-on-Suir, probably the registration quarter and district.",
]
R[W]["records"] = R[W].get("records", []) + [PRISON, IGM, IGD, fsr("Marriage of Henry Carr and Mary Warren, 1855", "QP3Y-9RG8"),
    fsr("Birth of George Carr, 21 Feb 1868, parents Henry Carr and Mary Warren", "F5GQ-6VC"),
    fsr("Birth of John Thomas Carr, 3 Jun 1865, parents Henry Carr and Mary Warren", "FRH5-238"),
    fsr("1901 census, George A. Carr, Haywood Demesne, Ballinakill", "QPB5-BT7C"), IGG]
R[W]["refs"] = R[W].get("refs", []) + [GV]

addk("ICARRHENRY1828", """
Henry Carr, son of another Henry Carr, married Mary Warren, daughter of William Warren, at Abbeyleix, Queen's County, on 6 December 1855. They were very probably the parents of William Warren Carr, who was born at Lisbigney near Ballinakill about 1857, and who named his father as Henry Carr, farmer, when he married in 1891. Their sons John Thomas (1865) and George (1868) were registered in the Abbeyleix district. A Henry Carr rented property on Main Street, Ballyroan, in 1850, and a Henry Carr died in the Abbeyleix district in late 1894, aged 66.
""", [IGM, fsr("Marriage, Abbeyleix, 6 Dec 1855", "QP3Y-9RG8"), IGD], ["Which of the two Henry Carrs (father or son) was the Ballyroan tenant of 1850 is not known."], [GV])
addk("ICARRMARYW", """
Mary Warren, daughter of William Warren, married Henry Carr at Abbeyleix, Queen's County, on 6 December 1855. Her sons John Thomas (1865) and George (1868) were registered with her as mother. She was very probably also the mother of William Warren Carr, who was named after her father. Warrens remained in the Abbeyleix district well into the twentieth century.
""", [IGM, fsr("Marriage, Abbeyleix, 6 Dec 1855", "QP3Y-9RG8")], ["Her birth and death have not been found."], [])
addk("ICARRJOHNT1865", """
John Thomas Carr was born on 3 June 1865 and registered in the Abbeyleix district, a son of Henry Carr and Mary Warren and a younger brother of William Warren Carr. A John Thomas Carr, born in Ireland about 1866 and son of Henry, married in New York County on 2 October 1889, which suggests that he emigrated.
""", [fsr("Birth, 3 Jun 1865", "FRH5-238"), fsr("Marriage, New York, 2 Oct 1889", "249C-MH9")], ["The New York marriage has not been checked against the Irish birth beyond the name, the father's name and the approximate year."], [])
addk("ICARRGEORGE1868", """
George Carr was born on 21 February 1868 and registered in the Abbeyleix district, a son of Henry Carr and Mary Warren. A George Carr married Henrietta Johnstone at Abbeyleix on 24 June 1889. In 1901 George A. Carr, aged 33, born in Queen's County and Church of Ireland, was an agent living at Haywood Demesne, Ballinakill, with Henrietta and their children Francis (born in Westmeath) and Mary Alice. He was very probably William Warren Carr's younger brother.
""", [fsr("Birth, 21 Feb 1868", "F5GQ-6VC"), IGG, fsr("1901 census, Haywood Demesne", "QPB5-BT7C")], ["The identification of the Haywood agent with Henry and Mary's son rests on name, age, county and religion."], [])

# ---- the children of William Warren Carr and Sarah Daniel ----
IGC = lambda rid, lab: {"label": lab + " (irishgenealogy.ie)", "url": "https://www.irishgenealogy.ie/view/?record_id=" + rid}
CWGC = {"label": "Commonwealth War Graves Commission: Private A. Carr, 25109, 7th Bn Royal Irish Regiment", "url": "https://www.cwgc.org/find-records/find-war-dead/casualty-details/516474/a-carr/"}
SDGW = {"label": "Soldiers Died in the Great War: Royal Irish Regiment, 7th Battalion (transcription)", "url": "https://eddiesextracts.com/rohsdgw/royalirishregiment/riregimentbat07.html"}

A = "I262552053397"
R[A]["bio"] = R[A]["bio"].replace(
    "His headstone reads",
    "He is buried in St Sever Cemetery Extension, Rouen (plot P. VI. E. 6A). Rouen was the base of a great many military hospitals, so he very probably died in hospital there after being brought back from the line. His headstone reads")
R[A]["checks"] = [c for c in R[A].get("checks", []) if not c.startswith("His cemetery is not named") and not c.startswith("Soldiers Died in the Great War lists")] + [
    "Soldiers Died in the Great War gives his birthplace and residence as Kilmoganny, enlistment at Carrick-on-Suir, and earlier numbers 230212 (Army Service Corps) and 2673 (South Irish Horse), so he first served with the Army Service Corps."]
R[A]["refs"] = R[A].get("refs", []) + [CWGC, SDGW]

C = "I262552053398"
R[C]["bio"] = """
Cecil Townsend Carr, a son of William Warren Carr and Sarah Daniel, was born at Raheenarran in July 1897 (his birth was registered at Carrick-on-Suir in the July–September quarter of that year). He was at home for the 1901 and 1911 censuses. His middle name, like his brother Herbert's "McWilliam", seems to honour a family connection that has not yet been traced.

He does not appear in the Irish civil records of marriages or deaths, which suggests that he left Ireland. The England and Wales death index records a Cecil Townsend Carr, born on 10 July 1896, who died at Pembroke, in Pembrokeshire, Wales, in 1974. With so unusual a name this is very probably him. Pembroke Dock was a naval dockyard and army garrison town, and the year's difference in his birth date is the kind of slip often made on later records.
"""
R[C]["checks"] = ["The Pembroke death is matched on name and birthday only. His marriage, if any, and his 1939 Register entry would confirm it."]
R[C]["records"] = R[C].get("records", []) + [fsr("Death index: Cecil Townsend Carr, Pembroke, 1974, born 10 Jul 1896", "QVCT-KJQN")]

H = "I262552053400"
R[H]["checks"] = R[H].get("checks", []) + ["The civil birth index has a Helena Carr, mother's surname Daniel, born 29 September 1900, but Herbert was born in December 1900 and the 1901 census gives Helena's age as one. So 1899 is the likelier year: her birth was probably registered late, with the year mistaken."]
R[H]["records"] = R[H].get("records", []) + [IGC("cibi-21411", "Birth index: Helena Carr, 29 Sep 1900 [sic], Carrick-on-Suir")]

WJ = "I262552053401"
R[WJ]["bio"] = """
William Warren Carr, the youngest son of William Warren Carr and Sarah Daniel, was born at Raheenarran on 25 February 1904 and registered at Carrick-on-Suir. He was at home for the 1911 census. He does not appear in the Irish civil records of marriages (to 1947) or deaths (to 1972) under this name, so he may, like his brother Cecil, have left Ireland.
"""
R[WJ]["records"] = R[WJ].get("records", []) + [IGC("cibi-4735131", "Birth: William Carr, 25 Feb 1904, mother Daniel")]

addk("ICARREVE1902", """
A daughter of William Warren Carr and Sarah Daniel was born at Raheenarran on 23 April 1902 and registered at Carrick-on-Suir. The birth index gives her name as Helena, but the family's elder Helena was still living, and an Eveline Carr died in the same registration district in 1904, aged two. She was probably baptised Eveline (Valerie Daniels' notes call both of Sarah's lost daughters "Evaline May"). Her death left Sarah and William with a second sorrow within a year of Herbert's death in 1903.
""", [IGC("cibi-7153834", "Birth index: 'Helena' Carr, 23 Apr 1902, mother Daniel"), IGC("cide-4696685", "Death index: Eveline Carr, 1904, aged 2")],
     ["The name on the birth register should be checked against the image; the link between the 1902 birth and the 1904 death rests on age, district and the family's later use of the name."], [])
addk("ICARREVE1905", """
Eveline Carr, a daughter of William Warren Carr and Sarah Daniel, was born at Raheenarran on 12 April 1905, a year after her elder sister of the same name had died. She was registered at Carrick-on-Suir. She died in 1906, aged one, registered as "Eva Carr", a few months before her sister Olivia was born.
""", [IGC("cibi-416293", "Birth: Eveline Carr, 12 Apr 1905, mother Daniel"), IGC("cide-4863343", "Death index: Eva Carr, 1906, aged 1")], [], [])

S = "I262552053123"
R[S]["records"] = R[S].get("records", []) + [IGC("cibi-416293", "Birth: Eveline Carr, 12 Apr 1905"), IGC("cide-4696685", "Death: Eveline Carr, 1904"), IGC("cide-4863343", "Death: Eva Carr, 1906")]
