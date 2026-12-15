# ---- Archive suggestions for a future visit (Dec 2026) ----
# John asked for suggestions to be left in each person's entry for later. These are leads, not findings.
# Exec'd by research.py after research_album.py (uses chk() from there).

V = "To revisit: "
GV = "Griffith's Valuation (askaboutireland.ie) and the Valuation Office revision ('cancelled') books, which track a holding year by year and often give the year of death by a change of occupier"
TAB = "the Tithe Applotment Books (1823–37, National Archives of Ireland, titheapplotmentbooks.nationalarchives.ie)"
WILLS = "the National Archives will calendars (from 1858; also on FamilySearch)"
ML = "the diocesan marriage licence bond indexes (FamilySearch, 'Ireland, Diocesan and Prerogative Marriage License Bonds Indexes', 1623–1866)"
RCB = "Church of Ireland registers (Representative Church Body Library, Dublin; check the RCB list of surviving registers first)"

REVISIT = {
 "I262552053082": [  # Robert Gerald McCarthy
  "his civil marriage entry on irishgenealogy.ie (marriages are online to about 1950), which would give both fathers' names and occupations",
  "death notices in the Limerick Leader or the Irish Independent (Irish Newspaper Archives, NLI reading room free access)"],
 "I262552053966": [  # Thomas Patrick McCarthy
  "his civil marriage to Norah Fitzgerald (Kilmallock district, about 1890s) on irishgenealogy.ie, for both fathers and the witnesses",
  GV + ", for the Kilfinane house or holding",
  "his civil death entry on irishgenealogy.ie, and " + WILLS],
 "I262552335782": [  # Norah Fitzgerald
  "her civil birth registration (Kilmallock district, Oct–Dec 1872) on irishgenealogy.ie, to set beside the January 1873 baptism",
  "her civil death entry and any headstone at Kilfinane or Ardpatrick (historicgraves.com, findagrave)"],
 "I262552727468": [  # Maggie Kennington
  "the Piltown/Fiddown " + RCB + " for her children's baptisms and her 1930 burial",
  "her headstone (Piltown or Graigavine) for names and dates of the children who died young"],
 "I262552326856": [  # Maurice Fitzgerald
  GV + ", for Ardpatrick (Limerick was valued in 1851–52)",
  WILLS + ", 1895–96",
  "his marriage in the Ardpatrick/Kilfinane Catholic registers (NLI, registers.nli.ie)"],
 "I262552579584": [  # John Kickham 1839–1907
  WILLS + ", 1907–08",
  GV + ", for Coolgeric and Newtown",
  "the Land Commission or Encumbered Estates rentals (findlandireland.com) if the family holding was sold to them"],
 "I262553185316": [  # Jane Gamble
  "the Kilmeaden " + RCB + " for her baptism (1845) and burial (1884)",
  "a headstone at Kilmeaden"],
 "I262553836810": [  # Anne Boyle
  "her civil death entry (Roscrea district, Sept 1904) on irishgenealogy.ie, for the informant and why she died at Mount Oliver",
  "the Fiddown " + RCB + " for her burial on 14 Sep 1904"],
 "I262557081310": [  # Ralph Kennington
  WILLS + ", 1905–06",
  GV + ", for Corloughan; the revision books should show the farm passing from his father's generation to him",
  "the Bessborough estate rentals at the NLI (MS 29,791 (1)–(17), 1826–42), if Corloughan was on that estate as Gurtrush was"],
 "I262552510714": [  # Patrick McCarthy c.1780–c.1856
  TAB + ", Kilfinane parish",
  GV + ", Kilfinane, about 1852: was he still the occupier?",
  "the source of the '1821' residence: almost none of the 1821 census survives for Limerick, so check where the tree got it"],
 "I262552667961": [  # Mary Frazer
  "Frazer is unusual in Kilfinane and may point to a Protestant family: check the Kilfinane " + RCB,
  ML + ", Limerick diocese, for a McCarthy–Frazer licence about 1800–15",
  "the source for her death on 20 March 1851"],
 "I262553185316": [  # Jane Gamble
  "her 1884 death register page (Waterford district, irishgenealogy.ie cide-6298106), for the informant and the cause",
  RCB + ": the Kilmeaden Church of Ireland register, for her baptism in 1845 and her father's in 1812"],
 "I262557103200": [  # Richard Gamble
  "the calendar page itself for his 1907 probate at willcalendars.nationalarchives.ie (Ancestry's index gives only the date, the place and 'primary beneficiary Richard Gamble'; the page would give the value of the effects and how the executor is described)",
  GV + ", Cullinagh, Kilmeaden, where the 1850 occupier was a Mrs Margaret Gamble and not Richard himself",
  "the Registry of Deeds name index (irishdeedsindex.net) for Gambles in the barony of Middlethird, and for the 1695 Otterington lease of Cullinagh, which is the one way to test the pedigree in his 1889 bible entry"],
 "I262557103201": [  # Catherine Gamble (Acheson)
  "her 1896 death register page (Waterford district, irishgenealogy.ie cide-4110857), to see who reported the death",
  WILLS + ", 1896", "her marriage to Richard Gamble in " + ML + " (Waterford and Lismore) or the Kilrossanty/Kilmeaden church registers"],
 "I262553183735": [  # Henry Patrick McCarthy c.1740
  "the Registry of Deeds name index (irishdeedsindex.net) for McCarthys in Kilfinane and the barony of Coshlea, 1740–1800; the dates in the tree are estimates"],
 "I262558570915": [  # Robert Acheson
  "his 1864 death register page (Kilmacthomas district, irishgenealogy.ie cide-8534824; the index entry was found on 15 Dec 2026 and gives his age as 75)",
  GV + ", Briska, Kilrossanty (Waterford, 1848–51)", WILLS + ", 1864–65",
  "a record for any of his sons, who are the gap in this family: no Acheson marriage at all is indexed in the Kilmacthomas district between 1845 and 1885"],
 "I262558570917": [  # Sarah Gaines
  "her 1871 death register page (Kilmacthomas district, irishgenealogy.ie cide-7226839; the index entry was found on 15 Dec 2026 and gives her age as 76)",
  ML + ", Cashel and Emly as well as Waterford and Lismore, for an Acheson–Gaines licence about 1814–15; this is the record that would prove her maiden name and her own father"],
 "I262558740398": [  # George Gamble
  "the indexes of Waterford and Lismore diocesan wills (FamilySearch collection 3498611, Phillimore indexes) for a Gamble will about 1813–14",
  ML + ", for a Gamble–Power licence about 1810"],
 "I262558740401": [  # Ann Power
  "her civil death entry (Dublin South, 1868) on irishgenealogy.ie, which may give her age and address"],
 "I262557482005": [  # Mary Elliot
  "the source of her death date (15 May 1819)",
  "the Registry of Deeds index for Elliots in Slievardagh and Mullinahone"],
 "I262558571991": [  # John Acheson
  TAB + ", Shanrahan parish, Co. Tipperary (he died in 1827, so he may be listed); the site was still unreachable on 15 Dec 2026",
  "anything at all that names Robert Acheson of Briska as his son: DNA was checked on 15 Dec 2026 and cannot help, because every match runs down through Robert himself"],
 "I262558571998": [  # Mary Rainsberry
  ML + " (Cashel or Lismore) for an Acheson–Rainsberry licence about 1775–85"],
 "I262557481467": [  # Ellenor Neill
  "the marriage of Thomas Kickham and Ellen Neill in the Mullinahone Catholic registers (NLI, from 1809), about 1810–11, for witnesses and townland"],
}

for pid, items in REVISIT.items():
    chk(pid, V + "; ".join(items) + ".")

# ---- Leads from Jim Kennington's notes that don't yet fit the tree (Dec 2026) ----
chk("I262557289516", "Jim Kennington's notes have Mary Kennington of Ballynametagh, 'daughter of John Kennington, blacksmith', marrying Joseph Doherty, widower and wood ranger of Ballyglassoon, at Fiddown Church on 24 December 1848 (witnesses Henry Kennington and John Corjacques). Is this John (born 1785) the blacksmith? A Richard Kennington, blacksmith of Ballyglassoon, was father of the Ralph who married Maria Power in 1915, so there was a blacksmith line at Ballyglassoon.")
chk("I262553184620", "Burials at The Avenue in Jim Kennington's notes that are not yet placed: Henry (7 months, June 1878), Mary Anne (July 1885), Jane (18, January 1894), Kate (1902), Ralph (7 months, 1908) and George (8 months, 1912). The first four are probably his and Jane Gamble's children; the 1908 and 1912 infants are of the next generation. Also a baptism of Susan, 29 Mar 1880, The Avenue, to 'Richard ? and Eliza ?' (Jim's queries).")
chk("I262557654412", "The 1957 burial of 'Baby Kennington (infant)' from Ballyglassoon in Jim Kennington's notes is probably a child of Moses and Dodie, who were farming there.")
chk("I262557103918", "Jim Kennington's notes list a baptism in 1927 for a child of Eileen Kennington of Corlohan, and the burial of Eleanor Violet Kennington (19) in 1939: both probably of James and Hannah's family at Corlohan. Not added; check with the family.")
chk("I262557103933", "Ballyglassoon also had the blacksmith branch: Ralph Kennington, farmer and blacksmith, son of Richard Kennington, blacksmith, married Maria Power of Tobernabrone in 1915; their son John, engineer, married Monica Mary Phoebe Lloyd in 1948. Burials: Ralph (78) in 1947, Maria (82) in 1974, William (58) in 1975, all at The Avenue. How Richard the blacksmith fits is still open.")
chk("IKENHANNAH1901", "Jim Kennington's notes list a baptism on 17 Feb 1923 (born 1 Feb) for a child of Hannah Kennington of Ballygowan, probably this Hannah. Not added; check with the family.")
