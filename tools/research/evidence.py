"""Screen captures of records, kept with the viewer.
Writes media/evidence/*.jpg (+ thumbs) and data/evidence.json.
Each entry: source capture file, slug, people, title, caption, url, year."""
import json, os, sys
from PIL import Image

T = "/home/claude/evid_raw/mcp-claude-in-chrome-blob-"
FS = "https://www.familysearch.org/ark:/61903/1:1:"
CPR = "FamilySearch index of the Catholic parish registers (National Library of Ireland microfilms)"
CEN = "FamilySearch index of the census of Ireland (images at the National Archives of Ireland)"
IG = "Civil records index, irishgenealogy.ie (Department of Culture)"

E = [
 ("1796702861479-bev82l-fcde95c5.png", "kickham-laurence-1816", ["I262556942324", "I262557480968", "I262557481467"],
  "Laurence Kickham: baptism, Mullinahone, 8 May 1816",
  "Parents 'Thos Kickham' and 'Ellenor Neill'. This settles Laurence's mother; the tree's alternative, Joan Cleary, was wrong.",
  FS + "X39K-PC85", 1816, CPR),
 ("1796702861479-j5itrg-688d5963.png", "kickham-john-1814", ["I262557481470", "I262557480968", "I262557481467"],
  "John Kickham: baptism, Mullinahone, 5 May 1814", "Parents Thomas Kickham and Ellen Neill; sponsors Michael Kickham and Margaret Kickham, probably Thomas's brother and sister (Kickhams of Kilvemnon).", FS + "X392-H78R", 1814, CPR),
 ("/mnt/user-data/uploads/26767de3-image.png", "kickham-john-deed-1717", ["I262557482003"],
  "John Kickham of St Johnstown, yeoman: witness to a deed, 17 Feb 1717 (Registry of Deeds index extract)", "Memorial 15523 (vol. 26, p. 298), registered 5 May 1720: Bacon mortgage of 126a at Garranquoile, Middlethird; witnesses Matthew and John Jacob, Edmund Headen and John Kickham, all yeomen of St Johnstown. The earliest Kickham found in a Tipperary record.", "https://irishdeedsindex.net/search/index.php", 1717, "Registry of Deeds Index Project"),
 ("/mnt/user-data/uploads/8d013e6e-image.png", "kirkham-john-deed-1720", ["I262557482003"],
  "John Kirkham of Mortlestown: witness to an earlier deed, recited in a lease of 30 May 1720 (Registry of Deeds index extract)", "Memorial 70143 (vol. 101, p. 120), registered 24 Nov 1740: Everard of Fethard to John Jacob of Coolmore. Probably the same man as John Kickham of St Johnstown (1717), both being in the Jacob family's circle.", "https://irishdeedsindex.net/search/index.php", 1720, "Registry of Deeds Index Project"),
 ("/mnt/user-data/uploads/d65a2829-image.png", "kickham-charles-deed-1795", ["I262557481718"],
  "Charles Kickham, farmer, of Mullinahone: assignment of a house on 3 acres at Banacrana, 3 Jan 1795 (Registry of Deeds index extract)", "Memorial 312096 (vol. 487, p. 106): Patrick and Grace Kelly (widow of David Oldis) assigned to Charles the rest of a 31-year lease of 1791 from William Lannigan of Lugh; witness the Rev. Patrick Fox, PP of Kilvemnon.", "https://irishdeedsindex.net/search/index.php", 1795, "Registry of Deeds Index Project"),
 ("/home/claude/kickham_1790_lease.png", "kickham-charles-lease-1790", ["I262557481718", "I262557482026", "I262557482033", "I262557482034", "I262557482036"],
  "Charles Kickham of Mullinahone, blacksmith: lease from William Despard of Killaghy, 24 Apr 1790 (memorial, registered 1791)", "'Chas Kickham of Mullinahone in sd Coy Blacksmith' ... the 'Slated House lately built by the sd Chas Kickham' ... for the lives of 'Chas Kickham & Mary Kickham otherwise Coffee his wife, Edwd Kickham his Son, Mary Kickham & Elizh Kickham his Daurs'. Image 591 of 599, Transcripts of memorials of deeds, 1791.", "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSJW-CRVV", 1790, "Registry of Deeds memorial books (FamilySearch)"),
 ("/home/claude/kickham_henry_grove_1778.png", "kickham-henry-grove-1777", ["I262557482003"],
  "Henry Kickham of Grove, Gent.: witness to a lease to Thomas Barton, 4 Dec 1777 (memorial, registered Feb 1778)", "'witnessed by Henry Kickham of Grove in the County of Tipperary Gent' – James Grant FitzGerald's lease of part of Burdenshill, Middlethird, to Thomas Barton of Bordeaux; Henry signed and swore for William Barton, Thomas's son and agent.", "https://www.familysearch.org/ark:/61903/3:1:3Q9M-CSH3-9WG9-R", 1777, "Registry of Deeds memorial books (FamilySearch)"),
 ("/home/claude/lynden_james_1834_ossory.png", "lynden-james-licence-1834", ["ILYNDONELLEN", "I262557480178"],
  "Eleanor James and John Lynden, 1834: Diocese of Ossory marriage licence bonds index", "'Eleanor and John Lynden, 1834', under the surname James (ditto marks). Index compiled by the Public Record Office of Ireland; the bonds were destroyed in 1922. FamilySearch, Diocese of Ossory Marriage License Indexes 1691-1845, image 373.", "https://www.familysearch.org/ark:/61903/3:1:3QS7-L94X-16GN", 1834, "Diocese of Ossory marriage licence index (FamilySearch)"),
 ("/home/claude/lyndon_articles_1811.jpg", "lyndon-articles-1811", ["ILYNDONTHOMAS1811", "ILYNDONRICHARD1811", "ITAYLORSARAH1811", "I262557480178"],
  "Lyndon–Taylor marriage articles, 15 May 1811 (Registry of Deeds memorial 439963)", "'Richd Lyndon Senr and Thos Lyndon of Gurtrush in the County of Kilkenny farmers and Richard Lyndon of the City of Waterford Cabinet maker son of the said Thomas Lyndon' and John Taylor of Silverspring: on the intended marriage of Richard junior and 'Sarah Taylor spinster sister of the said John Taylor' (portion £91), the elder Lyndons made over their interest in about 20 acres of Gurtrush held by lease from the Earl of Bessborough, with their houses, furniture, beds, stock and farming utensils. Vol. 636, p. 535; image supplied by John McCarthy.", "https://irishdeedsindex.net/mem.php?memorial=439963", 1811, "Registry of Deeds memorial books (FamilySearch)"),
 ("/home/claude/lynden_norwood_1846.png", "lynden-norwood-marriage-1846", ["ILYNDONCATHERINE1820", "INORWOODWILLIAM1820", "ILYNDONRICHARD1811"],
  "Marriage of William Norwood and Catherine Lynden, Fiddown Church, 14 Feb 1846", "Both 26, both of Gurtrush; he a farmer, son of John Norwood, farmer; she the daughter of Richard Lynden, cabinet maker. By licence; witnesses John Norwood and George Lynden. Civil register, Carrick-on-Suir district (page 293); PDF downloaded by John McCarthy.", "https://www.irishgenealogy.ie/view?record_id=cima-3169585", 1846, "Civil marriage register, irishgenealogy.ie"),
 ("/home/claude/lyndon_tibberaghny_1737.jpg", "lyndon-tibberaghny-1737", ["ILYNDONTHOMAS1811", "I262557480178"],
  "Tibberaghny (Tybroughney), lately held by Richard Furness and John Lyndon: lease of 11 Oct 1737 (Registry of Deeds memorial 62809)", "Brabazon, Lord Viscount Duncannon (later Earl of Bessborough), let to Robert Elliott of Clonmore 'the Town and Lands of Tibrid in as large and ample manner as Richard Furness and John Lyndon lately held the same', 210 acres in the barony of Iverk, the townland of Tybroughney Castle. The earliest Lyndon found on the estate; his link to the Gurtrush family is not proven. Vol. 87, p. 500; image supplied by John McCarthy.", "https://irishdeedsindex.net/mem.php?memorial=62809", 1737, "Registry of Deeds memorial books (FamilySearch)"),
 ("/home/claude/census1659_iverk_tibraghny.png", "census-1659-iverk", ["ILYNDONTHOMAS1811", "I262557480178"],
  "1659 'census', barony of Iverk, Co. Kilkenny (Pender ed., p. 419)", "Tibraghny (Tybroughney): 37 people, 0 English, 37 Irish, no titulado. Killmodaly (Kildalton, later Bessborough): Coll John Ponsonby Esq. Fiddowne: Robert Frispe gent. No Lyndon in the county, so the family came between 1659 and the 1730s.", "https://www.irishmanuscripts.ie/digital/censusofireland1659/Census%20Of%20Ireland%201659.pdf", 1659, "Pender, A Census of Ireland c.1659 (Irish Manuscripts Commission)"),
 ("/home/claude/census1659_kickham_dublin.png", "census-1659-kickham-dublin", ["I262557482003"],
  "Thomas Kickham, gent., Skinner Row, Dublin, 1659 'census' (Pender ed., p. 363)", "Among the tituladoes of Skinner Row, St Nicholas's parish within the walls: '... Thomas Kickham, John Pitts, Nicholas Wilcox ... gentlemen'. The earliest Kickham found; not yet linked to the Tipperary family.", "https://www.irishmanuscripts.ie/digital/censusofireland1659/Census%20Of%20Ireland%201659.pdf", 1659, "Pender, A Census of Ireland c.1659 (Irish Manuscripts Commission)"),
 ("/home/claude/family/tools/research/sources/jim_kennington_notes/1-marriages-1847-1888.jpg", "jim-kennington-marriages-1847-1888", ['I262553185315', 'I262557081310', 'I262557103916', 'I262557103923', 'I262557480568', 'I262557480178', 'I262553185312'],
  "Jim Kennington's notes: marriages 1847–1888",
  'Marriages at Fiddown and Piltown churches: Moses Kennington and Mary Egan (1847); Mary Kennington and John Newman (1854); Mary Kennington and Joseph Doherty (1848); Ralph Kennington and Margaret Lyndon (1860); Rosanna Kennington and Henry Taylor (1888).',
  "", 1860, "Jim Kennington's handwritten notes from the Fiddown and Piltown Church of Ireland registers (The Avenue, Piltown; scans from John McCarthy)"),
 ("/home/claude/family/tools/research/sources/jim_kennington_notes/2-marriages-1897-1906.jpg", "jim-kennington-marriages-1897-1906", ['I262553185319', 'I262557103933', 'IPOWERANNEHANNAH', 'I262557103919', 'I262557103918', 'I262567801132', 'I262552727415', 'I262552727468', 'I262557103920'],
  "Jim Kennington's notes: marriages 1897–1906",
  "Marriages at Piltown: Sarah Kennington and Robert James Cumming (1897); John Kennington and Anne Hannah Power (1897); Eliza Kennington and Richard Daniel (1904); James Kennington and Hannah Power (1904); James Kennington and Maggie Kennington (11 July 1906), Percy's parents.",
  "", 1904, "Jim Kennington's handwritten notes from the Fiddown and Piltown Church of Ireland registers (The Avenue, Piltown; scans from John McCarthy)"),
 ("/home/claude/family/tools/research/sources/jim_kennington_notes/3-marriages-1915-1954.jpg", "jim-kennington-marriages-1915-1954", ['I262557103920', 'IDANIELROBERT1919', 'I262557654412', 'IJONESDOREEN', 'IKENMARGARETNEWMAN', 'I262552727415'],
  "Jim Kennington's notes: marriages 1915–1954",
  'Marriages at Piltown: Ralph Kennington and Maria Power (1915); Ellen (Ellie) Kennington and Robert Daniel of Blackbog (1919); John Kennington and Monica Lloyd (1948); Moses Kennington and Doreen Elsie Jones (1949); Margaret Kennington and Robert Edward Newman (1954, continued overleaf).',
  "", 1930, "Jim Kennington's handwritten notes from the Fiddown and Piltown Church of Ireland registers (The Avenue, Piltown; scans from John McCarthy)"),
 ("/home/claude/family/tools/research/sources/jim_kennington_notes/4-baptisms.jpg", "jim-kennington-baptisms", ['IKENMARGARETNEWMAN', 'I262553185320', 'I262553184620', 'I262557103920', 'I262552727468', 'I262557103922', 'I262557081310', 'I262557103933', 'IKENMARGARETG1898', 'IKENRALPH1900', 'IKENHANNAH1901', 'IKENMICHAEL1902', 'IKENROSANNA1903', 'IKENJOHN1904', 'IKENROBERT1906', 'IKENRICHARD1908'],
  "Jim Kennington's notes: baptisms 1877–1927",
  'Baptisms (born / baptised): Mary Jane, daughter of Moses and Jane (1878); the twins Ellen and Margaret, born and baptised 3 March 1877, and Ralph (1878), children of Ralph and Margaret of Corlohan; the eight children of John and Anne Hannah Kennington of Ballygowan, 1898–1908; and others.',
  "", 1900, "Jim Kennington's handwritten notes from the Fiddown and Piltown Church of Ireland registers (The Avenue, Piltown; scans from John McCarthy)"),
 ("/home/claude/family/tools/research/sources/jim_kennington_notes/5-burials.jpg", "jim-kennington-burials-1878-1983", ['I262557103916', 'I262557081310', 'I262553184620', 'IKENELIZESTHER1913', 'I262557103918', 'IKENROSANNA1903', 'I262552727468', 'I262567801132', 'IPOWERANNEHANNAH', 'I262557103933', 'I262552727415', 'IKENROBERT1906', 'I262552053008', 'I262557654412'],
  "Jim Kennington's notes: Kennington burials 1878–1983",
  "Twenty-nine Kennington burials with age and residence, from Henry (7 months, The Avenue, 1878) to Richard Paul (4 months, Dundalk, 1983); includes Ralph and Margaret of Corlohan (1905), Maggie (1930), James 'the Ripper' (1961), Olivia (1970, from Blackbog) and Moses (1975).",
  "", 1940, "Jim Kennington's handwritten notes from the Fiddown and Piltown Church of Ireland registers (The Avenue, Piltown; scans from John McCarthy)"),
 ("/home/claude/kickham_1814.png", "kickham-john-1814-sponsors", ["I262557481470", "I262557480968", "I262557482012", "I262557482018"],
  "John Kickham: baptism entry with sponsors, Mullinahone, 5 May 1814 (register page)", "'John Kickham for Thos & Ellen Neill. Sprs Ml Kickham & Margt Do' – the sponsors Michael and Margaret Kickham are the evidence linking Thomas to the Kickhams of Kilvemnon.", "https://registers.nli.ie/pages/vtls000632754_035", 1814, "Catholic parish registers, National Library of Ireland"),
 ("/home/claude/kickham_1816.png", "kickham-1816-same-day", ["I262556942324", "I262557480968", "I262557481717"],
  "Two Kickham baptisms, Mullinahone, 8 May 1816 (register page)", "Thomas, son of Laurence Kickham (of Kilvemnon) and Joan Cleary, sponsors Pat Magrath and Ellen Kickham; then Laurence, son of Thomas Kickham and Ellenor Neill, sponsors James Neill and Honor Neill.", "https://registers.nli.ie/pages/vtls000632754_049", 1816, "Catholic parish registers, National Library of Ireland"),
 ("1796702861480-qc9vyh-e4012f81.png", "kickham-martin-1812", ["I262557481469", "I262557480968", "I262557481467"],
  "Martin Kickham: baptism, Mullinahone, 28 Oct 1812", "Parents Thomas Kickham and Ellen O'Neill; the earliest known child of the marriage.", FS + "X39P-RDX4", 1812, CPR),
 ("1796702861480-j5ymng-04454dbd.png", "kickham-mary-1819", ["I262557481472", "I262557480968", "I262557481467"],
  "Mary Kickham: baptism, Mullinahone, 14 Apr 1819", "Parents Thomas Kickham and Ellen Neill.", FS + "X39N-JG2L", 1819, CPR),
 ("1796702929923-65vstt-d30b0bcd.png", "kickham-laurence-rice-1835", ["I262556942324", "I262557481475"],
  "Laurence Kickham and Catherine Rice: marriage, Callan, 26 Feb 1835",
  "Indexed as 'Lane Kickham' and 'Cathe Rice', in Callan Catholic parish, Co. Kilkenny, a few miles from Mullinahone.", FS + "6KB8-K6LY", 1835, CPR),
 ("1796702929923-rgoor2-85ce1403.png", "kickham-edward-1836", ["I262556942324", "I262557481475"],
  "Edward Kickham: baptism, Callan, 6 Feb 1836",
  "Son of 'Laurc' Kickham and Catherine Rice, born within a year of the marriage. Edward is not yet in the tree.", FS + "62ZY-HNXR", 1836, CPR),
 ("1796702861480-mintp2-7e81ec8d.png", "kickham-john-1839", ["I262552579584", "I262556942324", "I262557481475"],
  "John Kickham: baptism, Ballingarry, 3 May 1839",
  "Parents 'Laurce Kickham' and 'Cath Rice'. This is John of Castlejohn, the slate maker, Catherine McCarthy's grandfather.", FS + "XSL2-981N", 1839, CPR),
 ("1796702929923-mz1s39-f0f5ede5.png", "kickham-walsh-1866", ["I262552579584", "I262552579585"],
  "John Kickham and Mary Walsh: civil marriage, Ballyneale, 24 Sep 1866",
  "John 28, Mary 25. Registered in Carrick-on-Suir district.", FS + "QGV8-JJLD", 1866,
  "FamilySearch index of Irish civil registration"),
 ("1796703146076-whsh36-6eb4983f.png", "kickham-john-1901", ["I262552579584"],
  "John Kickham: 1901 census, Castlejohn",
  "Head of household, 63, married, slate maker, Roman Catholic, born in Co. Tipperary.", FS + "QPB5-GRQX", 1901, CEN),
 ("1796703146076-r4qgo2-89d90dd9.png", "kickham-patrick-1911", ["I262552054140", "I262552054143"],
  "Patrick Kickham: 1911 census, Market Quay, Youghal",
  "Son-in-law of the head (Michael Ahern), 32, married, book keeper, Roman Catholic, born in Co. Tipperary.", FS + "QYX8-KV2M", 1911, CEN),
 ("1796703146077-znomul-d1397a44.png", "carr-william-1911", ["I262552053402", "I262552053123"],
  "William W. Carr: 1911 census, Raheenarran",
  "Head, 53, married farmer, Church of Ireland, born in Queen's County (Laois).", FS + "QYGF-ZR6Z", 1911, CEN),
 ("1796703146077-akusxy-90ca0da0.png", "kennington-james-1911", ["I262552727415", "I262552727468"],
  "James Kennington: 1911 census, Ballyglassoon",
  "Head, 37, married farmer, Church of Ireland, born in Co. Kilkenny.", FS + "QYL4-CST2", 1911, CEN),
 ("1796703146077-z4ux4i-fa8206ed.png", "kennington-ralph-1911", ["I262553185312", "I262553184620"],
  "Ralph Kennington: 1911 census, Ballyglassoon",
  "Head of household, 72, a single farmer, Church of Ireland. He is the Ralph who took out administration in 1909 for the Moses Kennington who died in 1894, and is not Ralph of Corloughan, who had married in 1860.",
  FS + "QYLJ-7JW2", 1911, CEN),
 ("1796703213978-njf327-41326a08.png", "kennington-moses-1894", ["I262553185312", "I262553184620"],
  "Moses Kennington: civil death index, Carrick-on-Suir, 6 Oct 1894",
  "Aged 82; the register names Ralph Kennington as informant, and the 1909 administration calls the dead man a farmer of Ballyglassoon. This is not Moses the shoemaker, whose death the tree once gave this date.",
  "https://www.irishgenealogy.ie/view/?record_id=cide-4003396", 1894, IG),
 ("1796703213978-nmjsca-28990470.png", "kennington-moses-gamble-1862", ["I262553184620", "I262553185316"],
  "Moses Kennington ('Kensington') and Jane Gamble: civil marriage, 1 Oct 1862",
  "Registered in Waterford district; married by licence in the parish church of Kilmeaden. The register gives Moses ('Kensington') as 30, a bachelor and farmer of Bessborough, and leaves his father's name blank. Jane Gamble, of full age, spinster, was the daughter of Richard Gamble, farmer.",
  "https://www.irishgenealogy.ie/view/?record_id=cima-3314790", 1862, "Register image captured by John McCarthy (civil records, irishgenealogy.ie)"),
]

CC = "Clergy of the Church of England Database (CCEd)"
E += [
 ("1796715586536-ddbkc9-13846fd1.png", "cced-thomas-kenington-1638", ["I262558356274"],
  "Thomas Kenington: ordained deacon 1638 and priest 1639, Carlisle",
  "CCEd person 62153. Ordained deacon on 23 September 1638 and priest on 10 March 1639 by Barnabas Potter, Bishop of Carlisle; described as BA. Search the database for surname 'Kenington'.",
  "https://theclergydatabase.org.uk/jsp/search/index.jsp", 1638, CC),
 ("1796715551909-vv2cv1-11cdb460.png", "cced-william-kennington-bonby", ["I262558357702"],
  "William Kennington: ordination and Bonby appointments",
  "CCEd person 143469. BA, Trinity College, Cambridge; ordained deacon and priest on 14 May 1594 (Peterborough); vicar of Bonby from 11 August 1595; preacher at Bonby 1609.",
  "https://theclergydatabase.org.uk/jsp/search/index.jsp", 1595, CC),
 ("1796715638724-ufaze5-039dbe50.png", "venn-thomas-kennington-1637", ["I262558356274"],
  "Thomas Kennington: matriculated sizar, Trinity College, Cambridge, 1637",
  "The whole of Venn's entry: no age, degree or later career is given.",
  "https://venn.lib.cam.ac.uk/cgi-bin/search-2018.pl?sur=kennington&suro=w&fir=&firo=c&cit=&cito=c&c=all&z=all&tex=&sye=&eye=&col=all&maxcount=50", 1637, "ACAD, A Cambridge Alumni Database (Venn)"),
 ("1796715638725-nmo6ir-fc57b0d2.png", "venn-william-kennington-1591", ["I262558357702"],
  "William Kennington: Venn's entry (Trinity c. 1591; vicar of Bonby 1595–1649)",
  "Matriculated sizar at Trinity about 1591, BA 1594/5, ordained at Peterborough, vicar of Bonby 1595–1649, will proved at Lincoln 1649.",
  "https://venn.lib.cam.ac.uk/cgi-bin/search-2018.pl?sur=kennington&suro=w&fir=&firo=c&cit=&cito=c&c=all&z=all&tex=&sye=&eye=&col=all&maxcount=50", 1591, "ACAD, A Cambridge Alumni Database (Venn)"),
 ("1796715779082-na2w08-7eba9060.png", "cspd-1651-capt-john-kenington", ["I262558356274"],
  "Captain John Kenington's company of planters: Council of State warrant, 20 March 1651",
  "Calendar of State Papers Domestic, 1651, p. 522 (the printed table is turned sideways in the book; shown here rotated). Six captains, including John Kenington, are to raise, march and transport their companies into Ireland with their wives, children and servants, as planters as well as soldiers.",
  "https://archive.org/details/abd6186.0003.001.umich.edu/page/522/mode/1up", 1651, "Calendar of State Papers Domestic, Interregnum, 1651 (1877), Internet Archive"),
 ("1796720043740-d1wyw1-6f970455.png", "poulson-easington-incumbents", ["I262558356274", "I262558356155"],
  "Easington's incumbents: no institution between 1639 and 1715",
  "Poulson's list shows Henry Collier instituted in December 1639, then 'No institution since 1639; Fox ejected for non-conformity, in 1662'. Thomas Kennington served Easington in the 1640s as a minister put in by Parliament.",
  "https://archive.org/details/historyantiquiti02poul/page/374/mode/1up", 1841, "G. Poulson, History of Holderness, vol. 2 (1841), p. 374, Internet Archive"),
 ("1796719944278-fuj655-aacb1cc3.png", "hana-kennington-1640", ["I262558356276", "I262558356274"],
  "Hana Kennington: baptism, Great Ayton, 19 April 1640",
  "From the Yorkshire bishop's transcripts (Borthwick Institute). Only the father, 'Thomae', is named.",
  "https://www.familysearch.org/ark:/61903/1:1:682W-ZPM8", 1640, "FamilySearch index of the Yorkshire bishop's transcripts"),
]

E += [
 ("1796737205659-9z4pet-fe4c5693.png", "carr-prison-1911", ["I262552053402"],
  "William Carr in the Kilkenny prison register, October 1911",
  "No. 413, William Carr, 54, 5 ft 8½ in, brown hair, grey eyes, fresh complexion; born Lisbigney, Ballinakill; of Rahanarran, Kilmoganny; next of kin his wife Sarah; farmer (50 acres). Convicted at Kilmoganny petty sessions on 2 Oct 1911 of trespass in pursuit of game (two charges).",
  "https://www.familysearch.org/ark:/61903/1:1:689B-12T4", 1911, "Ireland, Prison Registers (National Archives of Ireland), FamilySearch image"),
 ("1796737775149-x3thd8-1dcf6b67.png", "carr-warren-1855", ["I262552053402", "ICARRHENRY1828", "ICARRMARYW", "ICARRHENRYSR", "IWARRENWILL"],
  "Henry Carr and Mary Warren: civil marriage, Abbeyleix, 6 December 1855",
  "The groom's father was Henry Carr and the bride's father William Warren. These were very probably William Warren Carr's parents.",
  "https://www.familysearch.org/ark:/61903/1:1:QP3Y-9RG8", 1855, "FamilySearch index of Irish civil registration"),
 ("1796737725796-yze6ib-cabb1f6c.png", "carr-griffith-ballyroan-1850", ["ICARRHENRY1828", "I262552053402"],
  "Henry Carr in Griffith's Valuation, Ballyroan, 1850",
  "Henry Carr, tenant on Main Street, Ballyroan (Abbeyleix union), landlord the Rev. William N. Guinness.",
  "https://www.askaboutireland.ie/griffith-valuation/index.xml?action=doNameSearch&Freetext=true&familyname=Carr&firstname=Henry&baronyname=&countyname=QUEEN%27S&unionname=&parishname=", 1850, "Griffith's Valuation, askaboutireland.ie"),
]

E += [
 ("1796738607723-toyfop-eeee08a6.png", "carr-children-1900-1906", ["I262552053123", "ICARREVE1905", "ICARREVE1902", "I262552326771", "I262552053401", "I262552053008"],
  "Carr births and deaths, Carrick-on-Suir district, 1900–1906",
  "Civil index entries with mother's surname Daniel: Herbert (1900), Olivia (1906), Eveline (1905), William (1904), and the deaths of Herbert (1903, aged 2), Eveline (1904, aged 2) and Eva (1906, aged 1).",
  "https://www.irishgenealogy.ie/search/?church-or-civil=civil&firstname=&lastname=Carr&location=Carrick%20on%20Suir&yearStart=1900&yearEnd=1906&event-birth=1&event-death=1", 1906, "Civil records index, irishgenealogy.ie"),
 ("1796738611814-7p0cxs-7a58d750.png", "carr-helena-births", ["I262552053400", "ICARREVE1902"],
  "Two 'Helena Carr' births indexed to Sarah Daniel: 1900 [sic] and 1902",
  "The first is Helena Sarah (born 29 September, probably 1899); the second, born 23 April 1902, is probably the Eveline who died in 1904.",
  "https://www.irishgenealogy.ie/view/?record_id=cibi-7153834", 1902, "Civil records index, irishgenealogy.ie"),
 ("1796738676468-i5h8hw-1e8af623.png", "carr-albert-cwgc", ["I262552053397"],
  "Private A. Carr, 25109: Commonwealth War Graves record",
  "7th Bn Royal Irish Regiment; died 19 January 1918; buried St Sever Cemetery Extension, Rouen, P. VI. E. 6A.",
  "https://www.cwgc.org/find-records/find-war-dead/casualty-details/516474/a-carr/", 1918, "Commonwealth War Graves Commission"),
 ("1796738549376-lihjmt-4469f2a4.png", "carr-cecil-death-1974", ["I262552053398"],
  "Cecil Townsend Carr: death index, Pembroke, 1974",
  "England and Wales death registration index: born 10 July 1896, died 1974, Pembroke, Pembrokeshire.",
  "https://www.familysearch.org/ark:/61903/1:1:QVCT-KJQN", 1974, "FamilySearch index of England and Wales deaths"),
]


IGX = "Griffith's Valuation, askaboutireland.ie"
CIV = "FamilySearch index of Irish civil registration"
E += [
 ("daniel-boyle-1853.png", "daniel-boyle-1853", ["I262552729491", "I262553836810", "I262553837161", "I262553837179"],
  "James Daniel and Anne Boyle: civil marriage, 14 November 1853",
  "The register names the groom's father as John Daniel and the bride's father as Edward Boyle. Registered in Callan district; family notes place the ceremony in Kilmoganny church.",
  "https://www.familysearch.org/ark:/61903/1:1:QGV8-YYTL", 1853, CIV),
 ("daniel-power-1858.png", "daniel-power-1858", ["I262555174523", "IPOWERMARIA", "I262553837161"],
  "Thomas Daniel and Maria Power: civil marriage, Kilmoganny, 2 August 1858",
  "Groom's father John Daniel; bride's father George Power.",
  "https://www.familysearch.org/ark:/61903/1:1:QGVD-M41M", 1858, CIV),
 ("daniel-flynn-1863.png", "daniel-flynn-1863", ["IDANSAMUEL", "IFLYNNMARY", "I262553837161"],
  "Samuel Daniel and Mary Flynn: civil marriage, Fiddown, 21 January 1863",
  "Groom's father John Daniel; bride's father John Flynn. Fiddown was John Daniel of Raheen's parish.",
  "https://www.familysearch.org/ark:/61903/1:1:QGVD-5BDY", 1863, CIV),
 ("daniel-griffith-john-raheen.png", "daniel-griffith-raheen-1850", ["I262553837161"],
  "John Daniel in Griffith's Valuation, Raheen, Fiddown, 1850",
  "Tenant John Daniel, landlord Peter Walsh, townland of Raheen, parish of Fiddown, barony of Iverk. William Daniel held land in the same townland.",
  "https://www.askaboutireland.ie/griffith-valuation/index.xml?action=doNameSearch&Freetext=true&familyname=Daniel&countyname=KILKENNY", 1850, IGX),
 ("daniel-griffith-james-raheenarran.png", "daniel-griffith-raheenarran-1850", ["I262552729491", "I262553837161"],
  "James Daniel in Griffith's Valuation, Raheenarran, 1850",
  "Tenant James Daniel, landlord the Earl of Bessborough, townland of Raheenarran, parish of Kilmaganny. Henry Daniel held land in the same townland.",
  "https://www.askaboutireland.ie/griffith-valuation/index.xml?action=doNameSearch&Freetext=true&familyname=Daniel&countyname=KILKENNY", 1850, IGX),
 ("daniel-tithe-1828-1830.png", "daniel-tithe-1828-1830", ["I262553837161", "IDANHENRYSR", "IDANHENRYJR", "I262552729491"],
  "Daniels in the tithe books: Raheen, 1828, and Raheenarran and Blackbog, 1830",
  "Index entries: John Daniel and James Daniel at Rahan (Raheen), Fiddown, 1828; Henry Daniel at Rahinarin (Raheenarran), Kilmaganny, 1830; and a second Henry Daniel, indexed with a 'junior' suffix (shown as 'Juris Doctor'), at Blackbog, 1830.",
  "https://www.ancestry.com.au/search/collections/1270/?name=_Daniel&name_x=_1&residence=_kilkenny-ireland", 1830, "Ireland, Tithe Applotment Books (Ancestry index)"),
 ("ahern-1901.png", "ahern-1901", ["I262553312930", "IAHERNELEANOR", "I262552054143", "IAHERNMARY1883"],
  "Michael Ahern's household: 1901 census, Market Quay, Youghal",
  "Michael Ahern, 63, draper, Roman Catholic; his wife Eleanor, 56; and their daughters Bridget and Mary, both 18.",
  "https://www.familysearch.org/ark:/61903/1:1:QPB2-QTTT", 1901, CEN),
 ("warren-griffith-curraghacronacon.png", "warren-griffith-abbeyleix-1850", ["IWARRENWILL", "ICARRMARYW"],
  "William Warren in Griffith's Valuation, Curraghacronacon, Abbeyleix, 1850",
  "Tenant William Warren, landlord Viscount de Vesci, townland of Curraghacronacon, parish and union of Abbeyleix.",
  "https://www.askaboutireland.ie/griffith-valuation/index.xml?action=doNameSearch&Freetext=true&familyname=Warren&firstname=William&countyname=QUEEN%27S", 1850, IGX),
]


# ---- Register entries photographed by John McCarthy, 10 Dec 2026 ----
U = "/mnt/user-data/uploads/"
JM = "Register entry read and captured by John McCarthy"
IGV = "https://www.irishgenealogy.ie/view/?record_id="
ANC = "https://www.ancestry.com.au/search/collections/61039/records/"
E += [
 (U + "3d6f86fc-image.png", "fitzgerald-maurice-death-1878", ["I262553311972", "I262552326856"],
  "Maurice Fitzgerald: civil death register, Mortlestown, 17 May 1878",
  "Entry 289, Kilmallock district. Widower, 74, farmer; general debility three months; informant William Fitzgerald, present at death, Mortlestown, Ardpatrick. Registered 25 May 1878.",
  IGV + "cide-6235750", 1878, JM + " (civil register, irishgenealogy.ie)"),
 (U + "bf006f9e-image.png", "fitzgerald-maurice-death-1872-killacolla", ["I262553311972"],
  "Ruled out: Maurice Fitzgerald, death register, Killacolla, Rockhill, 20 Oct 1872",
  "Entry 496, Kilmallock district. Widower, 80, a labourer at Killacolla; informant a younger Maurice Fitzgerald, who made his mark. Not the Maurice of Mortlestown, who was a farmer and lived until 1878.",
  IGV + "cide-7335197", 1872, JM + " (civil register, irishgenealogy.ie)"),
 (U + "13a43890-image.png", "byrne-eugene-death-1879", ["I262553311260", "I262552326857", "IBYRNEBRIDGET"],
  "Eugene Byrne: civil death register, Kilworth, 25 Aug 1879",
  "Entry 130, Kilworth (Fermoy union). Married, 73, farmer; ulceration and glandular degeneration of the stomach, three months; informant John Byrne, present at death, Kilworth. Registered 5 Sep 1879.",
  IGV + "cide-6204801", 1879, JM + " (civil register, irishgenealogy.ie)"),
 (U + "55bf1dd0-image.png", "byrne-bridget-death-1927", ["IBYRNEBRIDGET", "I262552337659"],
  "Bridget Byrne: civil death register, Kilfinane, 2 Nov 1927",
  "Entry 260, Kilmallock district. Spinster, 76, daughter of a farmer; cerebral haemorrhage six hours; informant Thomas P. McCarthy, grand-nephew, present at death, Kilfinane. Registered 13 Feb 1928.",
  IGV + "cide-1649777", 1927, JM + " (civil register, irishgenealogy.ie)"),
 (U + "e448a37f-image.png", "gubbins-william-death-1864-dromin", ["I262553312164"],
  "Probably not ours: William Gubbins, death register, parish of Dromin, 20 Sep 1864",
  "Entry 76, Kilmallock district. Married, 50, a farmer; scrofula two years; informant his brother James Gubbins, who made his mark. The tree's William died in April 1864 and was older, so this is probably a different man.",
  IGV + "cide-8661408", 1864, JM + " (civil register, irishgenealogy.ie)"),
 (U + "e3978556-image.png", "byrne-catharine-baptism-1845", ["I262552326857", "I262553311260", "ICALLAGHANBRIDGET"],
  "Catharine Byrne: baptism, Glanworth, 12 Feb 1845",
  "Line 12: Catharine, father 'Ed.' Byrne, mother Bridget Callaghan, sponsors probably Thomas Ryan and Kate Rice, of Gortnahowne. The mother and townland fit Eugene Byrne's family; 'Ed.' is the one doubt.",
  ANC + "6126788", 1845, JM + " (Catholic parish register, NLI microfilm, via Ancestry)"),
 (U + "a8c162ab-image.png", "barry-david-birth-1866", ["IBARRYDAVID1866", "IBARRYTIMOTHY", "I262553311262"],
  "David Barry: civil birth register, Ballylegan, 23 Aug 1866",
  "Entry 436, Kilworth district, Fermoy union. Father Timothy Barry, farmer, of Ballylegan; mother Hanna Barry, formerly Byrne. Registered by the father on 31 Aug 1866. This is what ties Dr David Barry to the Byrnes.",
  "https://www.irishgenealogy.ie/search/?church-or-civil=civil&firstname=David&lastname=Barry&location=Fermoy&yearStart=1866&yearEnd=1866&event-birth=1", 1866, JM + " (civil register, irishgenealogy.ie)"),
 (U + "8e86efdc-image.png", "oneill-edmond-death-1889", ["IONEILLEDMUND", "IONEILLPHILIP"],
  "Edmond O'Neill: civil death register, Ballycarnane, Killeagh, 7 Aug 1889",
  "Entry 24, Youghal district. Died at Ballycarnane; married, 80, farmer; apoplexy four weeks; informant Philip O'Neill, son, present at death, of Mount Belle (Mountbell, the next townland). Registered 2 Sep 1889.",
  "https://www.irishgenealogy.ie/search/?church-or-civil=civil&firstname=Edmond&lastname=O%27Neill&location=Youghal&yearStart=1889&yearEnd=1889&event-death=1", 1889, JM + " (civil register, irishgenealogy.ie)"),
 (U + "2a4626b0-image.png", "oneill-philip-baptism", ["IONEILLPHILIP", "IONEILLEDMUND", "IMCCARTHYMARY_ON"],
  "Philip O'Neill: Catholic baptism, Killeagh, 8 Aug 1839",
  "Line 8: Philip, father Edmund Neile, mother Mary McCarthy, sponsors Philip Neile and Margaret McCarthy. The clerk first wrote the child as Edmund and the father as Philip, then struck both through and swapped them.",
  ANC + "6043067", 1839, JM + " (Catholic parish register, NLI microfilm, via Ancestry)"),
]

GVL = "Griffith's Valuation (printed page image, Libraries Ireland)"
E += [
 ("/home/claude/griffith_ballycarnane.png", "oneill-griffith-ballycarnane-1853", ["IONEILLEDMUND", "IONEILLPHILIP"],
  "Edward [Edmund] O'Neill: Griffith's Valuation, Ballycarnane, Killeagh, 1853",
  "Last line of the townland: Edward O'Neill held house, offices and land from John Courtney, 41a 2r 9p; land £38 5s, buildings £1 15s, total £40. Denis Ahern farmed in the same townland. Edmund died here in 1889, and his son Philip had the farm in 1901.",
  "https://griffiths.librariesireland.ie/page/54033?record=334069", 1853, GVL),
]

E += [
 (U + "d0553f4a-image.png", "oneill-james-baptism-1850", ["IONEILLJAMES1850", "IONEILLEDMUND", "IMCCARTHYMARY_ON"],
  "James O'Neill: Catholic baptism, Killeagh, December 1850",
  "Second line from the bottom: James, son of Edmund O'Neile and Mary McCarthy; sponsors Michael [surname unclear] and Julia Neile; baptised by Mr Power. The day is cut off at the page edge (the entries above run from 3 to about 10 December). Ancestry's index misreads the child as 'Geo?' and the father as 'Edward'.",
  ANC + "6045055", 1850, JM + " (Catholic parish register, NLI microfilm, via Ancestry)"),
 (U + "fccaac81-image.png", "oneill-philip-death-1911", ["IONEILLPHILIP", "IONEILLJOHN1880", "IONEILLELLEN_PH"],
  "Philip O'Neill: civil death register, Ballycarnane, 14 Aug 1911",
  "Entry 218, Youghal district. Widower, 72, farmer; morbus cordis and cardiac failure, one month, certified; informant John O'Neill, son, present at death, Ballycarnane. Registered 26 Aug 1911. 'Widower' shows that his wife Ellen had died before him.",
  "https://www.irishgenealogy.ie/search/?church-or-civil=civil&firstname=Philip&lastname=O%27Neill&location=Youghal&yearStart=1911&yearEnd=1911&event-death=1", 1911, JM + " (civil register, irishgenealogy.ie)"),
]

E += [
 ("/home/claude/griffith_gortrush.png", "lyndon-griffith-gortrush-1850", ["I262557480178", "I262557103916"],
  "John Linden and his neighbours: Griffith's Valuation, Gortrush, Fiddown, 1850",
  "Four Linden holdings, all leased from the Earl of Bessborough: William 31a 2r 38p (£31 10s), Charles 28a 2r 33p (£29), John 24a 3r 28p (£27 5s) and George 26a 2r 31p (£25 15s), each with a house and offices. Mary Norwood held the next farm.",
  "https://griffiths.librariesireland.ie/page/147023?record=716931", 1850, GVL),
]

E += [
 (U + "5fc995b1-image.png", "lyndon-john-death-1878", ["I262557480178", "ILYNDONELLEN"],
  "John Lynden: civil death register, Gortrush, 28 May 1878",
  "Entry 430, Piltown registrar's district (Carrick-on-Suir union). Married, 64, farmer; pneumonia seven days, certified; informant Ellen Lynden, her mark, present at death, Gortrush. Registered 10 June 1878.",
  IGV + "cide-6757992", 1878, JM + " (civil register, irishgenealogy.ie)"),
 (U + "746b66e8-image.png", "lyndon-sarah-williams-1877", ["ILYNDONSARAH", "IWILLIAMSJOHNHENRY", "I262557480178", "ILYNDONANN"],
  "Sarah Lyndon and John Henry Williams: marriage, Piltown Church, 19 Dec 1877",
  "Entry 86, Carrick-on-Suir district; Church of Ireland, by licence. He a bachelor and gardener of Knocktopher, son of John Williams, farmer; she a spinster of Gortrush, daughter of John Lyndon, farmer. Witnesses Alexander McKinley and Anne Lyndon.",
  IGV + "cima-2914185", 1877, JM + " (civil register, irishgenealogy.ie)"),
 (U + "cc5fb045-image.png", "linden-ellen-norwood-1847", ["I262557480178"],
  "Ellen Linden and William Norwood: marriage, Fiddown Church, 16 Feb 1847",
  "Entry 6. William Norwood, 26, bachelor, farmer, of Gurtrush, son of William Norwood, farmer; Ellen Linden, 29, spinster, of Gurtrush, daughter of Robert Linden, farmer. By licence. Witnesses John Lynden and Charles Lynden, probably her brothers or cousins.",
  IGV + "cima-3177028", 1847, JM + " (civil register, irishgenealogy.ie)"),
 (U + "acab2669-image.png", "lyndon-mary-death-1876-ruled-out", ["I262557480178"],
  "Ruled out: Mary Lyndon, death register, Piltown, March 1876",
  "Entry 177. Married, 60, farmer's wife; cancer one year; informant Mary Conners, present at death, Piltown. Not John Lyndon's wife: his wife Ellen was alive when he died in 1878.",
  IGV + "cide-7701388", 1876, JM + " (civil register, irishgenealogy.ie)"),
]

E += [
 ("/home/claude/pdfin/page-1.png", "lynde-ellen-death-1879-ruled-out", ["ILYNDONELLEN"],
  "Possibly Ellen Lyndon: Ellen Lynde, death register, Waterford District Lunatic Asylum, 21 Sep 1879",
  "Register page 544, Waterford No. 1. Entries 156 and 162 both record Ellen Lynde, spinster, 61, no occupation, erysipelas, certified; informants Ringrose Atkins MD, resident medical superintendent of the asylum (registered 1 Nov), and W. Connolly, medical attendant, Lady Lane (12 Nov). Her age (61) and the date, sixteen months after John Lyndon died, fit his widow Ellen; 'spinster' may be an official's error. Unproven.",
  IGV + "cide-6395447", 1879, JM + " (civil register, irishgenealogy.ie)"),
]


def main(repo):
    out = os.path.join(repo, "media/evidence"); os.makedirs(out + "/thumb", exist_ok=True)
    js = []
    for src, slug, people, title, desc, url, year, via in E:
        p = src if src.startswith("/") else T + src
        f, th = f"media/evidence/{slug}.jpg", f"media/evidence/thumb/{slug}.jpg"
        if os.path.exists(p):
            im = Image.open(p).convert("RGB")
            if im.width > 2200: im.thumbnail((2200, 2200))
            im.save(os.path.join(repo, f), quality=82, optimize=True)
            W, H = im.size
            box = (int(W * .25), int(H * .28), int(W * .75), int(H * .82)) if "familysearch" in url and 2 <= W / H <= 3 else (0, 0, W, H) if H < W * .45 else (0, 0, W, int(H * .75))
            t = im.crop(box); t.thumbnail((420, 300)); t.save(os.path.join(repo, th), quality=80)
        if not os.path.exists(os.path.join(repo, f)):
            print("missing", slug); continue
        w, h = Image.open(os.path.join(repo, f)).size
        js.append({"id": "ev-" + slug, "file": f, "thumb": th, "title": title, "cat": "record", "date": "", "place": "",
                   "desc": desc, "year": year, "people": people, "prim": [], "w": w, "h": h, "url": url, "via": via})
    # Keep captures added straight to data/evidence.json (e.g. by another session) that this list doesn't build.
    path = os.path.join(repo, "data/evidence.json")
    ours = {x["id"] for x in js}
    try:
        kept = [x for x in json.load(open(path)) if x["id"] not in ours]
    except (OSError, ValueError):
        kept = []
    js += kept
    json.dump(js, open(path, "w"), ensure_ascii=False, indent=1)
    print(len(js), "evidence captures,", len(kept), "kept from data/evidence.json")


if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else ".")
