"""John McCarthy's 3x great-grandparent row (generation 5), from 12 Dec 2026.

Biographies, records, open questions and a log of searches already made ("searched") for the people in
that row, including the placeholders for unknown mothers (ids IUNK_*, made in corrections.py).
Each "searched" entry: {"date", "where", "what", "found", "url"?}. Add to it every time a search is made,
including ones that find nothing, so that later sessions do not repeat them.

Run by research.py after research_mysteries.py (exec, with R in scope), or standalone:
    python3 tools/research/research_gen5.py      (updates data/research.json in place)
"""

ANC = "https://www.ancestry.com.au/search/collections/61039/"   # Ireland, Catholic Parish Registers (index + NLI images)
IGS = "https://www.irishgenealogy.ie/search/?church-or-civil=civil"
D = "12 Dec 2026"


def _anc_img(n):
    return "https://www.ancestry.com.au/imageviewer/collections/61039/images/02429_03_%04d" % n


GEN5 = {
    # ---- Kate Dillon (Mrs John McCarthy) and her probable parents ----
    "I262552335905": {
        "bio_add": "\n\n**Her family: probably the Dillons of Kilfinane.** A Catherine, daughter of John Dillane [Dillon] and Ellen [Quaid] of Kilfinane, was baptised there on 18 March 1836, with William Brien and Johanna Dillon as sponsors. She is the only Catherine Dillon in the Kilfinane registers of the 1830s, and the same John Dillon and Ellen Quaid had Ellen baptised in 1834, John in 1837 and Patrick in 1840. Kate later named a daughter Ellen. If this is Kate, she was about 20 when she married in 1856 and about 65 in 1901, not 55 as the census says.",
        "records": [
            {"label": "Kilfinane Catholic register: marriage of John McCarthy and Catherine Dillon, 26 Jan 1856, no. 121 (register image; witnesses William Fitzgerald and [?])", "url": _anc_img(138)},
            {"label": "Kilfinane Catholic register: baptism of Catherine, daughter of John Dillane and Ellen [Quaid], 18 Mar 1836 (register image)", "url": _anc_img(32)},
        ],
        "checks": [
            "The link to John Dillon and Ellen Quaid is probable, not proven: no record names Kate's parents. Her death register (it gives her age; the informant may be a relative) would test the 1836 birth. Candidates in Kilmallock district: Kate McCarthy, 1920, aged 83 (irishgenealogy cide-5771080); Kate McCarthy, 1922, aged 80 (cide-3343910); Catherine McCarthy, 1911, aged 90 (cide-5166019). She was a widow living with Thomas's family in Kilfinane in 1901 and is not in the household in 1911.",
            "Ancestry's index dates the 1856 marriage 'Feb. 1855'; the register image shows it under January 1856 (entry 121, same day as entry 120, the 26th).",
        ],
        "searched": [
            {"date": D, "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "Catherine Dillon, born 1829-39, Kilfinane and all Ireland", "found": "Catherine Dillane bapt. 18 Mar 1836 Kilfinane (John & Ellen); Catherine Dillon bapt. 8 Oct 1834 Bulgaden (Maurice & Catherine); the 1856 marriage, indexed as Feb 1855", "url": ANC + "?name=Catherine_Dillon&event=_kilfinane-limerick-ireland&birth=1834-5"},
            {"date": D, "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "every Dillon and Dillane event in Kilfinane parish, exact spelling", "found": "John & Ellen Dillon: Ellen 1834, Catherine 1836 (as Dillane), John 1837, Patrick 1840. Edmund & Johanna Dillon: Honora 1847, Bridget 1849. James & Honoria: James 1869. No other Catherine.", "url": ANC + "?name=_Dillon&name_x=_1&event=_kilfinane-limerick-ireland_&eventx=1"},
            {"date": D, "where": "Kilfinane register images (NLI, via Ancestry)", "what": "1856 marriage entry; baptisms of Catherine 1836, Ellen 1834, Patrick 1840", "found": "Marriage witnesses William Fitzgerald and [?]; mother's surname Quaid (clear in 1834 and 1840, blotted in 1836)"},
            {"date": D, "where": "irishgenealogy.ie, civil deaths", "what": "Catherine/Kate McCarthy, Kilmallock district, 1901-1924", "found": "9 entries; plausible ages: 83 in 1920, 80 in 1922, 90 in 1911. Register images not yet read.", "url": IGS + "&firstname=Catherine&lastname=McCarthy&yearStart=1901&yearEnd=1924&event-death=on&location=Kilmallock"},
            {"date": D, "where": "FamilySearch (not signed in)", "what": "Catherine Dillon, born 1822-42, Kilfinane", "found": "No results shown without signing in: John to repeat when signed in."},
        ],
    },
    "IDILLONJOHN1834": {
        "bio": "John Dillon (the register also spells it Dillane) lived in Kilfinane, Co. Limerick, in the 1830s. With his wife Ellen Quaid he had children baptised in the Catholic church there: Ellen on 18 September 1834, Catherine on 18 March 1836, John in November 1837 and Patrick on 20 April 1840. The Catherine of 1836 is very probably Kate Dillon, who married John McCarthy of Kilfinane in 1856.\n\nA John Dillon was a witness when William Riordan married Maria Dillon in Kilfinane on 11 November 1854. Maria may have been an elder daughter, born before the parish registers begin in 1832.",
        "records": [
            {"label": "Kilfinane Catholic register: baptism of Ellen, daughter of John Dillon and Ellen Quaid, 18 Sep 1834 (register image)", "url": _anc_img(19)},
            {"label": "Kilfinane Catholic register: baptism of Catherine, 18 Mar 1836 (register image)", "url": _anc_img(32)},
            {"label": "Kilfinane Catholic register: baptism of Patrick, son of John Dillon and Ellen Quaid, 20 Apr 1840 (register image)", "url": _anc_img(53)},
            {"label": "Kilfinane Catholic register: marriage of William Riordan and Maria Dillon, 11 Nov 1854; witnesses John Dillon and David Riordan (register image)", "url": _anc_img(138)},
        ],
        "checks": [
            "His occupation, townland and death are unknown. Griffith's Valuation (Kilfinane and Particles parishes, 1852) may list a John Dillon.",
            "Children born before 1832 (the start of the Kilfinane baptism register) can only come from marriages: Maria Dillon, who married William Riordan in 1854, is a candidate.",
            "An Ellen Dillon married a Henry [?] at Kilfinane in July 1848 (Ancestry index): too early for the daughter born in 1834; could it be the mother, widowed? Not yet looked at.",
            "His marriage to Ellen Quaid (about 1830-34) is not found; it may be in a neighbouring parish (Ardpatrick, Ballylanders, Glenroe, Kilbehenny).",
        ],
        "searched": [
            {"date": D, "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "Dillon/Dillane events in Kilfinane, all years", "found": "Four children 1834-1840 (see Kate Dillon's page); a Maria Dillon married 1854; an Ellen Dillon married 1848"},
            {"date": D, "where": "Ancestry tree hints", "what": "hints on John Dillon after adding him (Ancestry person 262821483902)", "found": "One hint: Ellen's 1834 baptism, accepted as a source. Check again later for new hints."},
        ],
    },
    "IQUAIDELLEN": {
        "bio": "Ellen Quaid was the wife of John Dillon of Kilfinane and very probably the mother of Kate Dillon (Mrs John McCarthy). Her maiden name is given in the baptisms of her children Ellen (1834; 'Quaid' written above a struck-out word) and Patrick (1840), and partly hidden by an ink blot in Catherine's (1836). Quaid is an old Co. Limerick name.",
        "records": [
            {"label": "Kilfinane Catholic register: baptism of Ellen, daughter of John Dillon and Ellen Quaid, 18 Sep 1834 (register image)", "url": _anc_img(19)},
        ],
        "checks": ["Her parents and her own baptism are unknown; her marriage to John Dillon (about 1830-34) would name the parish she came from."],
        "searched": [],
    },
    "IDILLONELLEN1834": {"bio": "Ellen Dillon was baptised at Kilfinane on 18 September 1834, the daughter of John Dillon and Ellen Quaid, with Edmund Wal[sh?] and Ellen Carroll as sponsors. She was very probably an elder sister of Kate Dillon (Mrs John McCarthy).", "records": [{"label": "Kilfinane Catholic register: baptism, 18 Sep 1834 (register image)", "url": _anc_img(19)}], "checks": ["Her later life is not traced."], "searched": []},
    "IDILLONJOHN1837": {"bio": "John Dillon was baptised at Kilfinane in November 1837, a son of John and Ellen Dillon (Ancestry index of the Catholic register).", "records": [], "checks": ["Read the register image for the exact date and sponsors.", "His later life is not traced."], "searched": []},
    "IDILLONPATRICK1840": {"bio": "Patrick Dillon was baptised at Kilfinane on 20 April 1840, a son of John Dillon and Elena Quaid, with Michael Carroll and Ellen F[?] as sponsors.", "records": [{"label": "Kilfinane Catholic register: baptism, 20 Apr 1840 (register image)", "url": _anc_img(53)}], "checks": ["His later life is not traced."], "searched": []},

    # ---- Placeholders for unknown mothers ----
    "IUNK_AHERN_M": {
        "bio_force": True,
        "bio": "Mary Flyn is named here, TENTATIVELY, as the mother of Michael Ahern (about 1836-1914), shipwright and later draper of Youghal, whose father was Michael Ahern, farmer. The identification rests on one record: a Michael, son of Michael Ahern and Mary Flyn, baptised at Killeagh on 9 November 1836 (sponsors Patrick Murray and Bridget Tracy; no townland). It fits his ages (63 in 1901, 74 in 1911, 77 at death in 1914), and Killeagh is the Catholic parish for Ballykilty, where a Michael Ahern was listed as a farmer in 1831 (Clonpriest tithe defaulters, 'Bally Kitty', with John and Thomas Ahern). Nothing yet joins the baptised child to the Youghal shipwright, no marriage of Michael Ahern and Mary Flyn has been found, and other families were weighed and set aside (see the searches below): the boat builder of Monatrea (d. 1867), the Ahern farmers of Ring, Ballymacoda, and the Killeagh family of Michael Ahern and Mary Long. Accepted 14 Dec 2026 so the research can move on; revise if a sponsor, headstone or other record says otherwise.",
        "records": [
            {"label": "Candidate: Killeagh Catholic baptism, 9 Nov 1836: Michael, son of Michl Ahern and Mary Flyn; sponsors Patrick Murray and Bridget Tracy (surnames uncertain). NLI microfilm 04992/05, image 47 (via Ancestry)", "url": "https://www.ancestry.com.au/search/collections/61039/records/6042531"},
        ],
        "checks": [
            "Daniel Ahern, carpenter, 13 Strand Street (69 in 1901, born about 1832): a possible brother. His marriage or death record, or his household's 1911 return, might name a shared parent or place.",
            "'Michael Ahern and Son', boat builders, Strand Street (Slater 1881, 1895), and 'Michael Ahern sr' (1871): check whether our Michael had a son (civil births 1880 no. 8809673; 1881 'Aher' no. 10721430; death 1885 aged 7), or whether the firm was his father and himself.",
            "What would decide it: Michael's own baptism with a named sponsor or townland; a link between the Youghal shipwright and Andrew Ahern of Monatrea (for example, Andrew or his children as sponsors or witnesses, or Michael working as a boat builder at Ferrypoint); a burial or headstone for Michael (1914) or for the boat builder (1867) naming family; or a Flynn or Long connection in Killeagh.",
            "Mary Ahern, who reported the boat builder's death in 1867, could be a daughter or daughter-in-law: look for her in Kinsalebeg or Youghal.",
            "His death record (Youghal, after 1911) would give one more age; his burial place might link him to Killeagh (Aherns are buried at Killeagh and Clonpriest).",
            "The other Killeagh couple with a son Michael, Michael Ahern and Mary Long (Michael bapt. 29 Sep 1833), fits his census ages less well (he would have been 67 in 1901 and 77 in 1911, not 63 and 74).",
            "His age varies in the records (shipwright of full age in 1868; 63 in 1901; 74 in 1911, so born about 1837).",
        ],
        "searched": [
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "Michael Ahern, son of Michael, born 1834-1840, around Youghal, all spellings", "found": "No Youghal baptism. Nearest: Killeagh 9 Nov 1836 (Michl and Mary Flyn). Others far off: Ballincollig, Mallow, Castletownroche, Cork city."},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "Youghal Ahern baptisms 1832-1842 (to check for a gap in the register)", "found": "Entries in every year 1832-1842 except none found for 1835 in the first 300 results; Michael Ahern fathers in Youghal had children John 1837 (with Peg), Johanna 1834 (with Bridget), Thomas 1841 (with Margaret), but no son Michael"},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (record pages)", "what": "mothers of every child of a Michael Ahern baptised at Killeagh, 1825-1845", "found": "Mary Neville (Maurice 1833, Thomas 1836, and another); Mary Long (Michael 1833, Margaret 1836, Thomas 1839, Mary 1843, and another); Mary Flyn (Michael 1836 only); Margaret Ahern (Ellen 1842 and another); Anne Linehan; Eliza Coleman; Catherine Cleary (John 1833)"},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "Michael Ahern, son of Michael, born 1834-1840, Co. Waterford (Clashmore, Ardmore, Kinsalebeg, across the Blackwater)", "found": "Nothing"},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "marriage of Michael Ahern and Mary Flynn/Flyn, any parish", "found": "Nothing near Youghal or Killeagh (only Cork city, Limerick and elsewhere)"},
            {"date": "14 Dec 2026", "where": "FamilySearch, Ireland Census Search Forms 1841 and 1851 (signed in)", "what": "Michael Ahern and variants", "found": "Four forms, none ours: Michael Ahearn (Temple Etney, Tipperary), Michael Aherne (attached in FamilySearch tree to a Michael Ahern 1834-1881), Michael Hearns and a Hearns of Kilmoremoy, Mayo. No pension age claim by our Michael", "url": "https://www.familysearch.org/en/search/record/results?q.givenName=Michael&q.surname=Ahern&f.collectionId=2346275"},
            {"date": "14 Dec 2026", "where": "Civil birth register images, Youghal (downloaded by John McCarthy)", "what": "Michael Ahern 1880 (8809673) and Michael Aher 1881 (10721430)", "found": "Neither is our Michael's son: 1880 is son of William Ahern, sailor, and Bridget Griffin, Windmill Lane; 1881 (Michael Patrick) is son of Thomas Aher, sailor, and Alice Dunne, Quay. So the 'Son' of 'Michael Ahern and Son' is still unidentified"},
            {"date": "14 Dec 2026", "where": "1901 census Form A, 13 Strand Street, Youghal (image downloaded by John McCarthy)", "what": "Daniel Ahern's household", "found": "Daniel 69, carpenter, and Mary 67, both born Co. Cork, Irish and English; sons John 21 and Daniel 25, carpenters; daughters Margaret 30, Norah 28, Bridget 26, Ellie 23; granddaughter Mary Bridget 11. No link to our Michael stated", "url": "https://nationalarchives.ie/collections/search-the-census/view-pdf/?doc=nai000599975"},
            {"date": "13 Dec 2026", "where": "Irish Historic Towns Atlas no. 27, Youghal (RIA 2015), text checked directly", "what": "Ahern entries (lead from ChatGPT research shared by John)", "found": "Confirmed: boat builders Stephen Ahern, Cross Lane 1881; Maurice Ahern 1881, 1895 (location unknown); Michael Ahern and Son, Strand St 1881, 1895; Daniel Ahern 1895 (all Slater). Corn stores Strand St E: Michael Ahern sr 1871. Forges: Michael Ahern, Strand St W 1889; Patrick Ahern, Water St 1876. Also Maurice Ahern store and coal yard, North Main St 1853-64, Widow Ahern 1869; Daniel Ahern Turkish baths, Strand St W 1886. No Ahern among Youghal ship or boat builders 1846-1870", "url": "https://s3.eu-west-1.amazonaws.com/assets.ria.ie/ihta/ihta-digital/anglo-norman-towns/youghal/IHTA_27_Youghal_Text.pdf"},
            {"date": "13 Dec 2026", "where": "National Archives of Ireland, 1901 and 1911 census index (Youghal DEDs)", "what": "all Ahern/Aherne aged 50+", "found": "1911: only Michael 74 (ours), Edward 71 and Mary 72 (Haymans Hill). Maurice of Cork Lane (ship carpenter) was 46 and Maurice of Williamstown 53, so neither is the Clashmore Maurice of 1834. 1901: Daniel Ahern, 69, carpenter, 13 Strand Street, born Co. Cork, Irish and English, married (wife Mary 67): same street and trade as our Michael, kinship unproven; William 70, Strand Street Mall; two John Aherns, Tallow Street (one born Co. Waterford)", "url": "https://nationalarchives.ie/collections/search-the-census/"},
            {"date": "13 Dec 2026", "where": "irishgenealogy.ie, civil births, Youghal district", "what": "Michael Ahern born 1868-1882 (a son for 'Michael Ahern and Son')", "found": "Two: 1880 (8809673) and 1881 (Aher, 10721430); parents not in the index. A Michael Ahern died in the district in 1885 aged 7. Not yet linked to our Michael"},
            {"date": "12 Dec 2026", "where": "Civil death register images (irishgenealogy.ie, downloaded by John McCarthy)", "what": "Michael Ahern deaths: 1867 aged 86; 1866 aged 32; 1914 aged 77", "found": "1867: Monatrea, widower, 86, boat builder, informant Mary Ahern. 1866: Ballydahin (Killeagh district), bachelor farmer, 32, informant Denis Doyle. 1914: Market Place, Youghal, widower, 77, shopkeeper (our Michael)"},
            {"date": "12 Dec 2026", "where": "Griffith's Valuation (Libraries Ireland), Kinsalebeg", "what": "occupiers of Monatray East, Middle and West", "found": "Andrew Hearne and Michael Hearne share a house and garden at Monatray East (lessor Maurice Connolly); no other Aherns", "url": "https://griffiths.librariesireland.ie/place/1323828"},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index and image)", "what": "Clashmore and Kinsalebeg baptisms with father Michael Ahern, 1815-1845; children of Michael Ahern and Catherine Roche anywhere", "found": "Only Maurice, 18 Jun 1834, son of Michael Ahern and Catherine Roche (sponsors Thomas Keefe and Jenny Walsh; no townland). Andrew Ahern married there in 1840 (Alicia) and 1843 (Margaret)"},
            {"date": "12 Dec 2026", "where": "Griffith's Valuation (Libraries Ireland), Youghal union", "what": "Michael Ahern occupiers; all Aherns in Killeagh and Kilmacdonogh parishes; Flynns in Killeagh", "found": "No Michael Ahern in Killeagh parish (13 Ahern entries there; Flynns at Knocknaskagh). Michael Ahern farmers only at Ring (with Patrick Ahern, 32 acres; Mary Ahern a house from them) and Ballykinealy, both Kilmacdonogh (Ballymacoda), which has 43 Ahern entries", "url": "https://griffiths.librariesireland.ie/search/name/results?surname=Ahern&firstname=Michael&union=Youghal&similar=1"},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "Ballymacoda and Ladysbridge: any Michael, son of Michael, 1834-1838; Ahern/Hearn baptisms 1829-1839", "found": "None (only Michael Savage, 1836). The register starts Nov 1835 and covers 1836-37 (Walsh entries every few months), but Ahern baptisms there are almost absent until 1838"},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index and image)", "what": "Aghada, Aug 1836: Michael, son of [?] Ahern and Mary Murray, of Saleen (father's first name lost under a stain on the film)", "found": "Ruled out: the same couple's other children (Jenny 1832, Pat 1839, Bess 1841) name the father Patrick"},
            {"date": "12 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "Youghal baptisms of children of Michael Ahern and Catherine O'Neill, 1868-1881", "found": "None (the register runs through the 1870s); the 1882 twins appear to be their only children"},
            {"date": "12 Dec 2026", "where": "irishgenealogy.ie, civil deaths, Youghal district", "what": "Michael Ahern 1864-1893 (a father dead by 1893) and 1911-1935 (Michael himself)", "found": "Only one old enough to be his father: 1867, aged 86 (cide-8192182). Michael himself: 1914, aged 77 (cide-5345804). Also 1866 aged 32 (cide-8120041), possibly the Killeagh Michael of 1833 (Long). Images are PDFs John must download", "url": "https://www.irishgenealogy.ie/search/?firstname=Michael&lastname=Ahern&yearStart=1864&yearEnd=1893&event-death=on&location=Youghal"},
            {"date": "12 Dec 2026", "where": "Find a Grave, The Hill Cemetery, Ballymacoda", "what": "Ahern memorials (Kate O'Neill Ahern is there, d. 1891)", "found": "29 Ahern entries, none with inscriptions or family links; a Michael Aherne d. 21 Jun 1844 (too early to be the father)"},
            {"date": "12 Dec 2026", "where": "Killeagh register image (NLI, via Ancestry)", "what": "the 9 Nov 1836 entry", "found": "Parents Michl Ahern and Mary Flyn; sponsors Patrick Murray and Bridget Tracy (surnames uncertain); no townland given in this register"},
        ],
    },
    "I262553312930": {
        "records": [{"label": "Civil death, Youghal 1914 no. 474: died 2 Jan 1914, Market Place, widower, 77, shopkeeper; informant Margaret Keeffe, Chapel Lane (register image downloaded by John McCarthy)", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-5345804"}],
        "checks": ["His baptism and parents are not settled: the candidates (Killeagh 1836, Michael Ahern and Mary Flyn; the boat builder Michael Ahern of Monatrea, d. 1867; the Ahern farmers of Ring, Ballymacoda) are set out on the page for his unknown mother."],
    },
    "IUNK_CARR_M": {
        "bio": "This placeholder stands for the unknown mother of Henry Carr (born about 1828), who married Mary Warren at Abbeyleix in 1855 and was the father of William Warren Carr. Henry's father was Henry Carr; the family was Protestant and lived around Ballinakill and Abbeyleix, Queen's County (Co. Laois).",
        "records": [],
        "checks": [
            "The Church of Ireland registers of Ballinakill and Abbeyleix would hold Henry's baptism (about 1828), naming his mother. They are not online: check the RCB Library list of surviving registers, and RootsIreland (Laois).",
            "A Henry Carr held a house on Main Street, Ballyroan, in Griffith's Valuation (1850).",
        ],
        "searched": [],
    },
    "IUNK_WARREN_M": {
        "bio": "This placeholder stands for the unknown mother of Mary Warren, who married Henry Carr at Abbeyleix, Queen's County, on 6 December 1855. Mary's father was William Warren, very probably the tenant of Viscount de Vesci at Curraghacronacon, Abbeyleix, in 1850. Mary's son William Warren Carr carried his grandfather's full name.",
        "records": [],
        "checks": [
            "Mary's baptism (about 1830-1835) would be in the Abbeyleix Church of Ireland register, if it survives; check the RCB Library list and RootsIreland (Laois).",
            "A William Warren marriage of about 1825-1835 in the Ossory or Leighlin marriage licence indexes (FamilySearch full text) would give the bride's name.",
            "Ruled out: Catherine Warren, d. 1 Mar 1879 aged 82 at Derreen (Aghmacart), farmer's widow, informant William Warren (his mark). Derreen was the home of a Catholic Warren family, not William of Curraghacronacon's.",
            "The NAI will calendars (John Ralph Warren 1862) were not loading on 14 Dec 2026, and the Abbeyleix Church of Ireland register is not online (RCB Library, Dublin: a search request by post or email, or a visit, is the only way).",
            "William Warren's family was probably the Warrens of Lisbigny and Stewart's Grove (see his page). If so, her marriage to William would be a gentry-farmer marriage, likely by licence: search the Ossory and Leighlin licence bonds and the Registry of Deeds (marriage settlements) for William Warren, about 1820-1835.",
        ],
        "searched": [
            {"date": "14 Dec 2026", "where": "irishgenealogy.ie, civil deaths, Abbeyleix district, 1864-1900", "what": "Warren women old enough to be Mary's mother (born before about 1815)", "found": "One: Catherine Warren, 1879, aged 82 (cide-6499192). Register read 14 Dec 2026: died 1 March 1879 at Derreen, farmer's widow; informant William Warren, his mark. Ruled out (Catholic Warrens of Derreen, Aghmacart)", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-6499192"},
            {"date": "14 Dec 2026", "where": "Rev. Thomas Warren, The Warren Family (1902), pp. 315-316", "what": "wife of William of Lisbigny", "found": "None named: the book says William of Lisbigny died unmarried"},
        ],
    },
    "IUNK_DANIEL_M": {
        "bio": "Named tentatively as Mary on 14 Dec 2026 (maiden name unknown). This entry stands for the wife of John Daniel of Raheen, Fiddown, Co. Kilkenny, and mother of James Daniel (born about 1824) and his brothers. The family was Church of Ireland. John's sons married at Kilmoganny and Fiddown; the Fiddown Church of Ireland baptisms before 1877 were destroyed in 1922.",
        "records": [],
        "checks": [
            "To test Mary Daniel of Ballycahane (d. 1864): find where John Daniel junior (married Mary Anne Welwood, Kilmanagh, 1855) lived in the 1860s - his children's births (1864+) in the Carrick-on-Suir or Callan districts, or his own death - and whether he was ever at Ballycahane.",
            "Kilmoganny Church of Ireland baptisms are transcribed on RootsIreland (Kilkenny, Rothe House): the sons' baptisms there would name their mother.",
            "The Ossory marriage licence index (FamilySearch full text, collection M9VM-9DP) may have John Daniel's marriage, about 1815-1823.",
            "John's own death (1860s) and the informant are leads on his page.",
        ],
        "bio_force": True,
        "bio": "This placeholder stands for the unknown wife of John Daniel of Raheen, Fiddown, Co. Kilkenny, and mother of James Daniel (born about 1824) and his brothers Thomas, Samuel, Abraham and probably John. The family was Church of Ireland. John's sons married at Kilmoganny and Fiddown; the Fiddown Church of Ireland baptisms before 1877 were destroyed in 1922.\n\nShe was alive in February 1864: John's death register (Raheen, 14 February 1864, aged 82) calls him 'married'. If she was much younger than John, she was probably born about 1790-1805 and died after 1864, so her own death should be in the civil registers of the Carrick-on-Suir district. Of the Daniel women who died there between 1864 and 1900, the only candidate so far is **Rebecca Danniel**, who died at Dowling, in Fiddown parish, on 12 March 1874, aged 75, a 'farmer's wife'. She is the right age and Rebecca is a typically Protestant name; but the register calls her married, not widowed, ten years after John's death, and there was no Daniel holding at Dowling in 1850. She is a candidate, not a finding.\n\n**The leading candidate (found 14 Dec 2026): Mary Daniel, died at Ballycahane on 13 August 1864, aged 72, a widow, 'wife of John Daniel, farmer'; her son John Daniel, of Ballycahane, reported the death.** Six months earlier John Daniel of Raheen had died 'married', so his wife was then a new widow; John had a son John (married 1855); and Mary's birth about 1792 fits sons born between 1824 and 1832. Against it: Ballycahane is across the Suir in Guilcagh parish, Co. Waterford, near Portlaw (the register is from Portlaw registrar's district), about ten miles from Raheen, and John was called a labourer, not a farmer, in his own death register. She may have gone to live with her son John after her husband died; whether that John lived at Ballycahane is not yet shown (Griffith's has no surviving entries for that townland).",
        "searched": [
            {"date": "14 Dec 2026", "where": "Civil death registers, Carrick-on-Suir union (images downloaded by John McCarthy)", "what": "Catherine Daniel 1867 (76), Mary Daniel 1864 (72), Margaret Daniel 1869 (67), Mary Daniel 1867 (65)", "found": "Mary 1864: Ballycahane (Guilcagh, Co. Waterford), widow, 'wife of John Daniel farmer', informant her son John: LEADING CANDIDATE. Mary 1867: Avenue, widow, servant, informant Moses Kennington, occupier: possible. Catherine 1867: Castletown, horse breaker's wife, husband living: ruled out. Margaret 1869: workhouse widow: unlikely", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-8321943"},
            {"date": "14 Dec 2026", "where": "Griffith's Valuation (place search) and NAI census 1901 (Waterford)", "what": "Daniels at Ballycahane, Guilcagh", "found": "Griffith's lists the townland but no occupier entries survive; no Daniel in Co. Waterford in 1901 near Portlaw (all Catholic Daniels in the Comeragh and Waterford city areas)", "url": "https://griffiths.librariesireland.ie/search/place/results?q=Ballycahane"},
            {"date": "14 Dec 2026", "where": "Civil death registers, Carrick-on-Suir union (images downloaded by John McCarthy)", "what": "John Daniel 1864 (82) and 1866 (70); Rebecca Danniel 1874 (75); Mary Daniel 1872 (73); Bridget Daniel 1873 (70)", "found": "John of Raheen died 14 Feb 1864, MARRIED (wife living), informant son Samuel. 1866 John: workhouse widower, not him. Rebecca: Dowling, married, farmer's wife, no informant: candidate. Mary 1872: Cregg Road, Carrick, labourer's wife with husband living: ruled out. Bridget 1873: workhouse widow, no link: unlikely", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-8652359"},
            {"date": "14 Dec 2026", "where": "Griffith's Valuation, Dowling (Fiddown)", "what": "a Daniel holding where Rebecca died", "found": "None: 29 occupiers under the Earl of Bessborough, no Daniel (John Linden is there)", "url": "https://griffiths.librariesireland.ie/place/716791"},
            {"date": "14 Dec 2026", "where": "RootsIreland (Kilmoganny CoI baptisms)", "what": "John Daniel's sons' baptisms", "found": "Not searched: needs a paid login, which John doesn't have"},
            {"date": "14 Dec 2026", "where": "FamilySearch, Ireland Diocesan and Prerogative Marriage Licence Bonds Indexes (Ossory index page with all Daniels, film 007246537 image 180)", "what": "John Daniel, about 1805-1832", "found": "No John Daniel. Daniels in the Ossory index: Henry Daniell & Sarah Mitchel 1816; Mary Anne Daniel & Frederick Browne Sandwith 1820; Pierce Hughes Daniel & Louisa Sandwith 1820; Maria Daniel & Richard Barry 1831; Elizabeth Daniel & John Sloan 1831; Henry Daniel & Eliza Deacon 1832; William Daniel & Margaret Morris 1838; Sarah Daniel & John Lyndon 1838. So John probably married by banns, in a register now lost", "url": "https://www.familysearch.org/ark:/61903/3:1:3QS7-L94X-1DTB"},
            {"date": "14 Dec 2026", "where": "irishgenealogy.ie, civil deaths, Carrick-on-Suir district, 1864-1900 (159 Daniel entries, Catholic and Protestant together)", "what": "Daniel women born about 1785-1812 (old enough to be the mother of James, b. 1824, and Abraham, b. 1832)", "found": "Candidates to read: Rebecca Danniel 1874 aged 75 (cide-7501383; Rebecca is a typically Protestant name); Mary 1864 aged 72 (b. ~1792); Catherine 1867 aged 76; Mary 1867 aged 65; Margaret 1869 aged 67; Mary 1872 aged 73 (cide-7326081); Bridget 1873 aged 70 (cide-7414094); Catherine 1876 aged 69; Catherine 1881 aged 78; Margaret 1882 aged 85; Catherine 1887 aged 98; Catherine 1890 aged 92; Catherine 1891 aged 96. Eliza 1895 aged 85 is probably Henry's wife Eliza Deacon. Images are PDFs that only John can download", "url": "https://www.irishgenealogy.ie/search/?church-or-civil=civil&lastname=Daniel&yearStart=1864&yearEnd=1900&event-death=on&location=Carrick-on-Suir"},
            {"date": "14 Dec 2026", "where": "FamilySearch, all collections", "what": "marriage of a John Daniel in Ireland, 1805-1832", "found": "Only Catholic marriages (Killenaule, Fethard, Bansha, Skull): none fits a Church of Ireland farmer of Raheen", "url": "https://www.familysearch.org/search/record/results?q.givenName=John&q.surname=Daniel&q.marriageLikeDate.from=1805&q.marriageLikeDate.to=1832&q.anyPlace=Ireland"},
        ],
    },
    "IUNK_BOYLE_M": {
        "bio": "This placeholder stands for the unknown mother of Anne Boyle (born about 1827), who married James Daniel at Kilmoganny in 1853. Anne's father was Edward Boyle, a policeman, very probably the sub-constable killed at Carrickshock on 14 December 1831, so her mother was probably left a widow with young children.",
        "records": [],
        "checks": [
            "Widows of the constables killed at Carrickshock were reported in the newspapers and may have received compensation or a pension: the Kilkenny Moderator and Kilkenny Journal (Dec 1831-1832) and the parliamentary papers on the Carrickshock affair may name 'the widow Boyle'.",
            "Edward Boyle's constabulary register entry (HO 184, Findmypast) gives his age and county of birth, and sometimes when he married.",
            "Anne's sister Mary Boyle (Mrs Jaques) may lead to their mother in later records.",
        ],
        "searched": [],
    },

    # ---- Ancestry hint sweep, 3x great-grandparents (14 Dec 2026) ----
    "IONEILLEDMUND": {
        "checks": ["Lead from another member's Ancestry tree (no source shown): born 30 Sep 1810 at Ferry, Aghada, Co. Cork, son of Philip O'Neill and Catherine Henebry. Ancestry also offers these two as 'potential parents' from shared DNA origins. Unverified: look for the baptism in the Aghada (Cloyne) Catholic registers on registers.nli.ie, about 1809-1811. The naming fits (his son was Philip). AncestryDNA ThruLines (checked 14 Dec 2026) lists Philip O'Neill and Catherine Henebry O'Neill as John's potential 4x great-grandparents, i.e. DNA matches descend from people others have placed as their children; ThruLines rests on members' trees, so it supports but does not prove the link. Note also an Edmund Neill at Ightermurragh (Imokilly, near Ballymacoda) in the 1847 Valuation Office books (FamilySearch QVML-35T2)."],
        "searched": [{"date": "14 Dec 2026", "where": "Ancestry hints (4) and FamilySearch", "what": "Edmund O'Neill's parents", "found": "Hints: his 1889 death index, Find a Grave, the baptism of his son Philip (already held), and a member tree giving parents Philip O'Neill and Catherine Henebry, birth 30 Sep 1810 Ferry, Aghada (unsourced). FamilySearch: no indexed baptism of an Edmund, son of Philip Neill, in Co. Cork 1805-1815"}],
    },
    "I262557481475": {
        "checks": ["Lead from another member's Ancestry tree (no source shown): parents Richard Rice and Bridget Healy, of Tullamaine, Callan. Unverified: look for her baptism, about 1806, in the Callan Catholic registers (registers.nli.ie)."],
        "searched": [{"date": "14 Dec 2026", "where": "Ancestry hints (4)", "what": "Catherine Rice's parents", "found": "Hints: her marriage to Laurence Kickham, Callan, Feb 1835 (already held; register gives residence Tullamaine, no parents); a 1916 Callan marriage (another Catherine Kickham, not her); a member tree naming parents Richard Rice and Bridget Healy (unsourced)"}],
    },

    # ---- Boyle line: ChatGPT first pass, checked 14 Dec 2026 ----
    "I262553837179": {
        "records": [
            {"label": "Police Roll of Honour: Sub-Constable Edward Boyle, Leinster Constabulary, killed on duty at Carrickshock, 14 Dec 1831", "url": "https://policememorial.org.uk/roll-of-honour/edward-boyle/"},
            {"label": "Kilmoganny Church of Ireland graveyard survey (names Edward Boyle among the 11 sub-constables killed; constables thought buried in an unmarked plot)", "url": "https://kilkennygraveyards.blogspot.com/2016/10/kilmoganny-church-of-ireland-graveyard.html"},
            {"label": "NAI Chief Secretary's Office papers, CSO/RP/OR/1831/1328: Sub-Inspector Tuckey's report from Kilmaganny, 15 Dec 1831 (Gibbons and eleven sub-constables dead; names not in the catalogue)", "url": "https://csorp.nationalarchives.ie/search/index.php?browse=true&browseresults=true&category=27&offset=1320&subcategory=202"},
        ],
        "checks": [
            "His service record (HO 184; the registers include county constabulary from the 1820s) would give his age, native county, date of joining and whether he was married, and his wife's native county. The PSNI Police Museum searches the microfilms for a fee (about GBP 25): https://www.psni.police.uk/about-us/our-history/genealogy",
            "Contemporary newspapers name the dead and sometimes their families: Kilkenny Journal 17 Dec 1831; Kilkenny Moderator 17 and 21 Dec 1831; Dublin Evening Post 22 Dec 1831; Waterford Chronicle 17 Dec 1831 and 24 Mar 1832 (cited by Richard Lahert, Decies 49, 1994). Irish Newspaper Archives or the British Newspaper Archive.",
            "Widows of murdered police petitioned the Chief Secretary for compensation (for example CSO/RP/1832/6218, Honora Farrel, widow of Edward Farrel of Durrow; CSO/RP/1833/546, the father of John McGlennon, killed at Carrickshock). Search the CSO registered papers 1832-1835 for 'Boyle' and 'Carrickshock'.",
        ],
    },
    "IUNK_BOYLE_M": {
        "checks": [
            "Kilmoganny Church of Ireland combined register (RCB Library P.0391.01), reported by ChatGPT to survive with baptisms 1819-1845, marriages 1826-1873, burials 1828-1845 and censuses of Protestant inhabitants for 1840 and 1843: Anne's baptism (about 1827), Mary's (about 1830), Edward's burial (Dec 1831), and the widow in the 1840/1843 parish censuses. The RCB handlist PDF did not open for checking on 14 Dec 2026.",
            "Mary Boyle's marriage to Daniel Jaques, Fiddown, 20 Apr 1858: the FamilySearch index (QGVD-BW8F) confirms her father as Edward Boyle. The register image on irishgenealogy.ie would give his occupation (policeman? deceased?), her residence and the witnesses (an Anne Daniel would tie the sisters together).",
            "The 1821 census fragment for Fiddown survives (Kilkenny County Library local studies, surname-indexed): a young Edward Boyle there might be the later constable.",
        ],
        "searched": [
            {"date": "14 Dec 2026", "where": "ChatGPT first pass (dossier pasted by John), checked by Claude", "what": "Edward Boyle's wife; Edward as the Carrickshock victim", "found": "No wife's name found. Confirmed online: the Police Roll of Honour lists Sub-Constable Edward Boyle, Leinster Constabulary, killed at Carrickshock 14 Dec 1831; the Kilmoganny graveyard survey names him among the 11 sub-constables. No Boyle stone at Kilmoganny. Identification of Anne's father with him stays PROBABLE (name, occupation, place, date), with no record joining them yet", "url": "https://policememorial.org.uk/roll-of-honour/edward-boyle/"},
        ],
    },

    # ---- Daniel line: John Daniel's death (14 Dec 2026) ----
    "I262553837161": {
        "checks": [
            "His age at death (82 in February 1864, so born about 1782) clashes with Henry Daniel of Raheenarran as his father, if Henry was born about 1775 as other researchers' trees say (a date with no source). Either Henry was born about 1750-1760, or Henry was a brother or cousin, not the father. Ages of the very old were often overstated, but not usually by twenty years.",
            "Born about 1782 but with sons born 1824-1832, John may have had an earlier family by a first wife. Henry Daniel junior (born about 1810, married Eliza Deacon 1832) could then be his son rather than his brother: the DNA matches through Henry junior would fit either way.",
        ],
        "searched": [
            {"date": "14 Dec 2026", "where": "Civil death registers, Carrick-on-Suir union (images downloaded by John McCarthy)", "what": "John Daniel, 1864 (82) and 1866 (70)", "found": "1864: died 14 Feb at Raheen, married, 82, labourer, informant Samuel Daniel (his son), present: this is John of Raheen. 1866: widower in Carrick workhouse, 70: someone else", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-8652359"},
            {"date": "19 Dec 2026", "where": "irishgenealogy.ie civil death index", "what": "Patrick Daniel, death 1893-95", "found": "One fit: Patrick Daniel, died 1895 (registered), aged 84, Carrick-on-Suir district (cide-4018025). Age 84 gives birth about 1810-11, matching ThruLines (which says 1894). The register image would give townland, informant and occupation; it needs John to read it.", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-4018025"},
            {"date": "19 Dec 2026", "where": "irishgenealogy.ie civil marriage index", "what": "Daniel marriages in Carrick-on-Suir district, 1845-1900", "found": "49 indexed; the index gives no fathers, so none can be tied to Patrick without the images. One candidate for ThruLines' Rebecca Daniel (1845-1920): Rebecca Daniel married John Power on 29 Apr 1893 (cima-2583222), unconfirmed. Richard Daniel (1841-1908) not yet looked for.", "url": "https://www.irishgenealogy.ie/view/?record_id=cima-2583222"},
            {"date": "20 Dec 2026", "where": "Death register image, Carrick-on-Suir, no. 294 (cide-4018025; sent by John McCarthy; copy in tools/research/sources/daniel_dowling/)", "what": "Patrick Daniel, died aged 84", "found": "Read from the image (some words uncertain): Patrick Daniel, male, widower, 84 years, farmer, died the 19th (apparently December 1894) at Dowling, Piltown, Fiddown; old age/debility, about six months, no medical attendant (uncertain); informant Margaret Daniel, granddaughter, present at death, Dowling; registered 8 January 1895 (so ThruLines' 1894 is the death and the index's 1895 the registration). No father, wife or children named. So he lived at Dowling, Fiddown parish, not Raheen or Raheenarran.", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-4018025"},
            {"date": "20 Dec 2026", "where": "Marriage register image, Piltown Church of Ireland (cima-2583222; sent by John McCarthy)", "what": "Rebecca Daniel, married 29 Apr 1893", "found": "John William Power, 25, bachelor, farmer, of Coolfin, Portlaw, Co. Waterford, son of John Gamble Power, farmer, married Rebecca Elizabeth Daniel, 16, spinster, of Dowling, Piltown, daughter of Richard Daniel, farmer; witnesses Geo. J. Smith and Richard Daniel; by licence. She was born about 1876-77, not 1845, so she is a daughter of Richard Daniel of Dowling (and probably a granddaughter of Patrick), and the 'Rebecca 1845-1920' of the member trees is a generation too early or a different woman. Margaret Daniel, Patrick's granddaughter and informant, is presumably her sister.", "url": "https://www.irishgenealogy.ie/view/?record_id=cima-2583222"},
            {"date": "20 Dec 2026", "where": "Reasoning from the two registers and the tree", "what": "whether the Patrick Daniel DNA matches really point to a third Daniel brother", "found": "Weakened. Richard Daniel of Dowling's son Richard married Lizzie Kennington, a daughter of Ralph Kennington and Margaret Lyndon (John's own 2x great-grandparents), on 6 Oct 1904; matches descending from that couple would be John's Kennington/Lyndon cousins whatever the Daniels were. Rebecca's husband was a son of John Gamble Power, and Gamble-Power families are also in John's tree (George Gamble m. Ann Power, Kilmeaden). Both of the ThruLines routes through Patrick's 'children' have a second explanation in John's known ancestry. Not disproved: the matches' actual lines have not been seen, and no match names are recorded.", "url": ""},
            {"date": "20 Dec 2026", "where": "irishgenealogy.ie civil death index, 1906-10", "what": "Richard Daniel of Dowling (father of Rebecca; ThruLines' Richard 1841-1908)", "found": "One fit: Richard Daniel, died 1908, aged 68, Carrick-on-Suir district (cide-5008078; image not read). Age 68 gives birth about 1840, so he could be Patrick's son (Patrick b. about 1810) and is consistent with the Dowling Richard of 1893. The image should give his townland and informant. The other 1908 Richard Daniel is a 6-year-old in Dublin South.", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-5008078"},
            {"date": "20 Dec 2026", "where": "census.nationalarchives.ie (1901 and 1911, townland Dowling, Kilkenny)", "what": "the Daniel households at Dowling", "found": "Not searched: the site would not load in John's Chrome (error page on three attempts, 20 Dec 2026). Retry later or use another browser; look for Richard Daniel, his wife and children (Rebecca, Margaret, Richard), and any older Daniel in 1901.", "url": "https://www.census.nationalarchives.ie/"},
            {"date": "20 Dec 2026", "where": "Death register image, Piltown registrar's district, 1908, p. 316 (sent by John McCarthy; copies in tools/research/sources/daniel_dowling/)", "what": "Richard Daniel of Dowling, died 1908 (no. 345)", "found": "Read from the image: Richard Daniel, widower, 68, farmer, died 24 Feb 1908 at Dowling; hemiplegia (about 20 years) and senile decay, certified; informant Lizzie Daniel, daughter-in-law, present at death, Dowling; registered 24 Nov 1908 (J. Quirke). Lizzie is Lizzie Kennington, who married his son Richard on 6 Oct 1904, so this is the Richard Daniel of Dowling whose son married into John's Kennington family, and the Richard Daniel who gave Rebecca away in 1893 (a widower by then, so Rebecca's mother was dead). Still no record naming his father; Patrick (d. 1894, Dowling, whose informant was a granddaughter Margaret) is very probably that father, but only by place and ages.", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-5008078"},
            {"date": "20 Dec 2026", "where": "Same register page (no. 337)", "what": "an unexpected second Daniel on the page: John Daniel of Raheen, died 1908", "found": "John Daniel, married, 67, farmer, died 2 June 1908 at Raheen; mitral and aortic regurgitation 18 months, dropsy 3 months, certified; informant (name read as Joseph Brown, uncertain), cousin, Raheen; registered 5 Nov 1908. Born about 1841, the same cohort as Richard of Dowling (about 1840), and at Raheen, where John Daniel d. 1864 farmed. Not in the tree. Possibly a grandson of John of Raheen or a son of Henry junior; his relationship to the Dowling Daniels is untested. A cousin as informant fits a wider Daniel family. Leads: his birth/baptism about 1841 (Fiddown or Kilmoganny, CoI, not online), 1901/1911 census at Raheen, wife and children.", "url": ""},
            {"date": "20 Dec 2026", "where": "irishgenealogy.ie civil birth index, Carrick-on-Suir, 1864-85, surname Daniel", "what": "children of John Daniel of Raheen (b. about 1841) and of Richard Daniel of Dowling", "found": "Cannot be done from the index: birth entries give only the child's name, year and district, with the mother's surname null for this period, and no father or townland, so a Daniel birth cannot be assigned to a family without opening each register image. About 10+ Daniel births a year in the district. Searched Rebecca Daniel, births 1875-79, any district: no results (she may be indexed under another spelling, or as Elizabeth). Approach if wanted: read the images for a few named children (Margaret, Rebecca, Richard b. about 1880) to get Richard's wife's maiden name.", "url": "https://www.irishgenealogy.ie/search/"},
            {"date": "20 Dec 2026", "where": "census.nationalarchives.ie (searched by John McCarthy)", "what": "Daniel, townland Dowling, Kilkenny, 1901 and 1911", "found": "No result. The CSV John also sent is one results page (offset 180) of the surname search 'Daniels' (with an s): 22 rows, none in Kilkenny, so it says nothing about Dowling. 'Daniels' does not match 'Daniel'. Not yet tried: townland only (no surname); spellings Daniell, Danniel, Daniells, Deniel; the townland as Dowlin/Dowling with DED Piltown or Fiddown; and Raheen (Fiddown/Kilmoganny) for John Daniel b. about 1841.", "url": "https://www.census.nationalarchives.ie/"},
            {"date": "20 Dec 2026", "where": "1911 census, Kilkenny, surnames Daniel/Daniell (CSV exported by John McCarthy; tools/research/sources/census1911_daniel_kilkenny.csv; 1901 not in the file)", "what": "Daniel households at Dowling and around Raheen", "found": "Dowling, Fiddown (house 2, NAI image group 563771): Richard Daniel, 38, farmer, Church of Ireland, married; Lizzie, 37, wife (married 6 years, 3 children born and living); Margaret, 4, daughter. This is Richard junior and Lizzie Kennington (m. 1904). He was b. about 1873, which matches the 1873 Carrick-on-Suir birth index entry for a Richard Daniel (cibi-10721001, image not read); the earlier guess of b. about 1880 was wrong. His own Margaret (b. about 1907) is not the granddaughter Margaret who was informant in 1894, who was older and is probably his sister. Nearby Church of Ireland Daniels, 1911: Raheenarran, Boolyglass: George, 59, farmer (wife Annie b. Tipperary; 8 children), and William, 44, farmer (wife Hannah b. Waterford; 3 children). CORRECTION: they were thought to be James Daniel's own sons, but the 1901 census (below) gives William Prior Daniel a brother Michael aged 63, which makes that unlikely. Raheilty, Ballinamara: John Daniell, 47, and sister Louis, 37 (probably Abraham's children). Blackbog: Elizabeth, 70, widow, with Robert, Alice, John (Thomas's family). John Daniel d. 1908 at Raheen aged 67 has no widow in these results; he may be an older brother or cousin of George (b. about 1852).", "url": "https://www.census.nationalarchives.ie/"},
            {"date": "20 Dec 2026", "where": "1901 and 1911 census, townland Raheenarran, Boolyglass DED (CSV exported by John McCarthy; tools/research/sources/census_raheenarran_1901_1911.csv)", "what": "All households at Raheenarran", "found": "1911 has three households. (1) William W. Carr, 53, farmer, b. Queen's Co, with wife Sarah, 44 (b. Co. Kilkenny; married 19 years, 10 children born, 7 living) and children Albert 14, Cecil 13, Arthur 12, Helena 11, William 7, Olivia 4. (2) George Daniel, 59, farmer, b. Co. Kilkenny, Irish and English speaking, with wife Annie, 41 (b. Co. Tipperary, married 19 years, 8 children all living: Henry 18, John 15, Elizabeth 14, George 12, Michael 11, Joseph 8, Annie 6), a visitor Jane Switzer, 79, widow, b. Tipperary (probably Annie's mother or aunt), and a Catholic farm servant. So George married about 1892 at about 40. (3) William Daniel, 44, farmer, with wife Hannah, 36 (b. Co. Waterford, married 3 years or more), children Elizabeth 11 and Harry 12 (so Hannah may be a second wife) and her brother William Quigley, 34, b. Waterford (so Hannah was probably a Quigley). 1901 shows ONLY the Carr household (William 41, Sarah 34, James 7, Albert 4, Cecil 3). No Daniels appear at Raheenarran in 1901 under this spelling, although James Daniel died here in 1893 and George and William were adults; they are probably indexed under another townland spelling, or the 1901 return is missing. The Carrs are already in the tree: William Warren Carr m. Sarah Daniel (b. 1865, dau. of James Daniel and Anne Boyle, d. Raheenarran). So George (b. about 1852) and William (b. about 1867) Daniel next door are very probably Sarah's brothers, i.e. missing sons of James and Anne: George would be the eldest, before John (1854), and William falls between Sarah (1865) and James (1869). Unproven; needs baptisms or James's 1893 death informant.", "url": "https://www.census.nationalarchives.ie/"},
            {"date": "20 Dec 2026", "where": "1901 census, Kilkenny, surname Daniel (CSV exported by John McCarthy; sources/census/Daniel_1901_Kilkenny.csv)", "what": "1901 Daniel households, Boolyglass and Fiddown", "found": "Dowling: Richard 60, Margaret 50 (b. Tipperary), Richard 23, Charlotte 20, Margaret 19; added to the tree as Richard Daniel of Dowling's family. Raheenarran: George 45, Annie 31 (b. Tipperary), six children; William Prior Daniel 43, Dora 29 (b. Carlow), Henry R 2, Elizabeth P 1, and his BROTHER Michael 63, retired farmer. A brother b. about 1838 makes William unlikely to be a son of James (b. 1824). Blackbog (indexed Blackboy): Thomas 61 and Eliza 57 with John 34, Robert 27, Alice 25 (Robert married Ellie Kennington 1919); and John 45, widower (son of James).", "url": "https://www.census.nationalarchives.ie/"},
        ],
    },
    "IDANHENRYSR": {
        "checks": [
            "Conflict found 14 Dec 2026: John Daniel of Raheen died in 1864 aged 82 (born about 1782). If Henry was born about 1775 (other researchers' trees, no source), he cannot be John's father. Look for Henry's real age: his burial or headstone (Fiddown or Kilmoganny), or a Registry of Deeds lease naming him with his sons.",
        ],
    },

    # ---- Warren line: the Warrens of Lisbigny and Stewart's Grove (14 Dec 2026) ----
    "IWARRENWILL": {
        "bio_force": True,
        "bio": "William Warren is named as the father of the bride when his daughter Mary married Henry Carr at Abbeyleix on 6 December 1855. His grandson William Warren Carr carried his full name.\n\n**His land.** He was a substantial Protestant farmer. In Griffith's Valuation (printed 1850) he held the whole townland of Curraghacronacon, 131 acres with house and offices, from Viscount de Vesci (valued at £80), and let three cottages there to Finton Keegan, Jeremiah Corrigan and John Fitzpatrick. The same valuation lists a 'William Waring' with 93 acres, house and offices at Stewartsgrove, about two miles to the west, held from Robert U. P. Fitzgerald. The Valuation Office books of 1842 index a William Warren in both townlands, so 'Waring' is very probably a misprint and both farms were his. Curraghacronacon borders Lisbigney, where Mary's son William Warren Carr was born about 1857.\n\n**His family: probably the Warrens of Lisbigny and Stewart's Grove.** Rev. Thomas Warren's *History and Genealogy of the Warren Family* (1902) has a short section on 'the Warrens of Lisbigny and Stewart's Grove'. Thomas Warren, the first known, was of Lisbigny; his son John is commemorated by a flat tombstone, now mostly illegible, in Clonking (Clonkeen) graveyard on the lands of Lisbigny, the family's burial place. John married twice, and by his second wife, Elizabeth Power (Le Poer), had Thomas and Eliza, who died before him, 'William of Lisbigny, who died unmarried', other daughters, and John Ralph Warren of Upper Baggot Street, Dublin, who died in 1862.\n\nWilliam is attached to John and Elizabeth here **tentatively**. For it: the name, the generation (John Ralph's wife was born about 1790), and William's land at both of the family's places, Stewart's Grove and the townland next to Lisbigny. Against it: the book says William of Lisbigny died unmarried. The book was compiled in 1902 from the Dublin branch, half a century after these events, and its compiler admits gaps; but a record naming Mary's grandparents, or giving William's age and burial, is needed before this can be called probable.",
        "records": [
            {"label": "Griffith's Valuation, Curraghacronacon, Abbeyleix (printed 1850): William Warren, 131a 1r 33p from Viscount de Vesci (record 1066606)", "url": "https://griffiths.librariesireland.ie/record/1066606"},
            {"label": "Griffith's Valuation, Stewartsgrove, Abbeyleix (printed 1850): 'William Waring', 93a 1r 28p from Robt. U. P. Fitzgerald (record 1062907)", "url": "https://griffiths.librariesireland.ie/record/1062907"},
            {"label": "Valuation Office books, 1842: William Warren, Curraghacronacon, Abbeyleix (FamilySearch index)", "url": "https://www.familysearch.org/ark:/61903/1:1:QVMG-RQM2"},
            {"label": "Valuation Office books, 1842: William Warren, Stewartsgrove, Abbeyleix (FamilySearch index)", "url": "https://www.familysearch.org/ark:/61903/1:1:QVMG-RW98"},
            {"label": "Rev. Thomas Warren, A History and Genealogy of the Warren Family (1902), pp. 315-316: the Warrens of Lisbigny and Stewart's Grove (FamilySearch Books, images 330-331)", "url": "https://www.familysearch.org/library/books/viewer/104809/?offset=0#page=330&viewer=picture&o=search&n=0&q=Lisbigny"},
        ],
        "checks": [
            "The decisive record would be William's burial or headstone (Clonkeen/Clonking graveyard, Lisbigney, or Abbeyleix), or Mary Carr's death register (it gives her age) and burial. No William Warren of the right age died in or near the Abbeyleix district between 1864 and 1890, so he probably died before civil registration began in 1864.",
            "The 1902 genealogy says William of Lisbigny 'died unmarried'. If Mary's father was a different William (for example a son of John's elder son Thomas, who died before his father), the Lisbigny family would still be hers, one generation further back.",
            "The Abbeyleix Church of Ireland combined register 1781-1842 (RCB Library P.0450.01) should have William's marriage (about 1825-1835) and Mary's baptism; it is not online.",
            "De Vesci estate rentals (NLI MS 39,239/1-7, summary rentals 1815-1875) and the Curraghacronacon lease bundle (NLI MS 38,759/2, leases of about 1820 and 1831) would show when William took Curraghacronacon and who held it after him.",
            "Ruled out (registers read 14 Dec 2026): Catherine Warren, d. 1879 aged 82, was a farmer's widow at Derreen (Aghmacart), home of a Catholic Warren family, with an informant who signed by mark; William Warren, d. 1887 aged 60 at Ballyboodan, was a bachelor whose sister was Catherine Ryan (probably Catherine Warren, daughter of James, m. Patt Ryan 1867). Neither belongs to Curraghacronacon.",
        ],
        "searched": [
            {"date": "14 Dec 2026", "where": "Rev. Thomas Warren, A History and Genealogy of the Warren Family (1902), FamilySearch Books (full text and page images)", "what": "every mention of Lisbigny (5 hits: contents, pp. 315, 316, addenda)", "found": "The Warrens of Lisbigny and Stewart's Grove: Thomas; his son John (tombstone at Clonking) m. 2ndly Elizabeth Power; their children Thomas, Eliza, William of Lisbigny (d. unmarried), daughters, John Ralph (d. 1862). The addenda add nothing for this family", "url": "https://www.familysearch.org/library/books/records/item/104809-history-of-the-warren-family"},
            {"date": "14 Dec 2026", "where": "FamilySearch, all collections", "what": "Warren in Queen's County, 1790-1845", "found": "Valuation Office books 1842: William Warren at Curraghacronacon AND at Stewartsgrove, Abbeyleix; John Ralph Warren at Curraclone 1844. The tithe index has no Warren in Abbeyleix parish (only Killabban, Rosconnell, Lea, Rosenallis). The rest are Catholic Warren families (Durrow, Arles, Ballyroan) or the Mountmellick family", "url": "https://www.familysearch.org/search/record/results?q.surname=Warren&q.surname.exact=on&q.anyPlace=Queen%27s%20County%2C%20Ireland&q.anyDate.from=1790&q.anyDate.to=1845"},
            {"date": "14 Dec 2026", "where": "Griffith's Valuation (Libraries Ireland), place search", "what": "Curraghacronacon, Stewartsgrove, Lisbigney", "found": "Curraghacronacon: William Warren, 131a from Viscount de Vesci, and his three cottiers. Stewartsgrove (Abbeyleix parish): 'William Waring', 93a from Robt. U. P. Fitzgerald. Lisbigney: 27 entries, no Warren or Carr", "url": "https://griffiths.librariesireland.ie/place/1066604"},
            {"date": "14 Dec 2026", "where": "irishgenealogy.ie, civil deaths", "what": "Warren, Abbeyleix district, 1864-1900; William Warren, all Ireland, 1864-1890", "found": "Abbeyleix: James 1873 (75), Catherine 1879 (82), Margaret 1885 (50), William 1887 (60), John 1896 (80), and children. No William old enough to be Mary's father in Abbeyleix or any neighbouring district", "url": "https://www.irishgenealogy.ie/search/?church-or-civil=civil&lastname=Warren&yearStart=1864&yearEnd=1900&event-death=on&location=Abbeyleix"},
            {"date": "14 Dec 2026", "where": "irishgenealogy.ie, civil marriages", "what": "Warren, Abbeyleix district, 1845-1890", "found": "Richard Warren & Catherine Proctor 1871, Catherine Warren & Patt Ryan 1867 (father James), Patrick Doyle & Mary Warren 1883, John Phelan & Norah Warren 1883, Richard Warren & Catherine Dunne 1884, James Warren & Mary Larkin 1887. None yet shown to be Mary's siblings (images not read)", "url": "https://www.irishgenealogy.ie/search/?church-or-civil=civil&lastname=Warren&yearStart=1845&yearEnd=1890&event-marriage=on&location=Abbeyleix"},
            {"date": "14 Dec 2026", "where": "NAI census 1901, Queen's County", "what": "all Warrens", "found": "No Church of Ireland Warren near Abbeyleix or Ballinakill in 1901 (Protestant Warrens only at Jamestown and Garrendenny): the family had left the district", "url": "https://nationalarchives.ie/collections/search-the-census/"},
            {"date": "14 Dec 2026", "where": "FamilySearch full text (Registry of Deeds memorials)", "what": "Curraghacronacon; Warren with Lisbigny", "found": "20 hits for Curraghacronacon, mostly later de Vesci estate deeds (1848 land-improvement loan; 1865-1871; 1906-1914), not yet read for Warren. 1717-1723 deeds: George Stringer of Lisbigny, 'the Towns & Lands of Lisbigny, Clonkeen and Curragh...' (worth reading: Curraghacronacon may once have gone with Lisbigny)", "url": "https://www.familysearch.org/search/full-text/results?count=100&q.text=Curraghacronacon"},
            {"date": "14 Dec 2026", "where": "NAI calendars of wills; Tithe Applotment Books site", "what": "William Warren", "found": "Neither NAI site loaded; to retry"},
            {"date": "14 Dec 2026", "where": "Civil death registers, Abbeyleix district (images downloaded by John McCarthy)", "what": "Catherine Warren 1879 (82) and William Warren 1887 (60)", "found": "Catherine: Derreen, farmer's widow, informant William Warren (mark). William: Ballyboodan, bachelor farmer, informant his sister Catherine Ryan (mark). Both belong to the Catholic Warrens of the Durrow/Aghmacart side, not to Curraghacronacon", "url": "https://www.irishgenealogy.ie/view/?record_id=cide-6992863"},
        ],
    },
    "IWARRENJOHN_LIS": {
        "bio": "John Warren of Lisbigny, near Ballinakill in Queen's County, is known from Rev. Thomas Warren's family history of 1902. He was the only surviving child of Thomas Warren of Lisbigny. He married twice; his first wife, whose name is not known, had no children. By his second wife, Elizabeth Power (Le Poer), he had Thomas and Eliza, who died before him, William 'of Lisbigny', other daughters who married, and John Ralph Warren, who lived in Upper Baggot Street, Dublin, and died in 1862. The family's burial place was Clonking (Clonkeen) graveyard, on the lands of Lisbigny, where a flat tombstone 'to the memory of Mr. John Warren' was mostly illegible by 1902.\n\nHe is shown here as the **tentative** father of William Warren of Curraghacronacon, Mary Warren's father (see William's page for the reasons and the one conflict).",
        "records": [{"label": "Rev. Thomas Warren, A History and Genealogy of the Warren Family (1902), p. 315 (FamilySearch Books, image 330)", "url": "https://www.familysearch.org/library/books/viewer/104809/?offset=0#page=330&viewer=picture&o=search&n=0&q=Lisbigny"}],
        "checks": ["His tombstone at Clonkeen (Clonking), Lisbigney: Historic Graves lists the graveyard but has no burial register; a photograph of the flat stone might give his dates.", "His dates are not known. His son John Ralph's wife was born about 1790, so John was probably born about 1740-1760."],
        "searched": [],
    },
    "IWARRENTHOMAS_LIS": {
        "bio": "Thomas Warren is 'the first of the family known' in Rev. Thomas Warren's account (1902) of the Warrens of Lisbigny and Stewart's Grove, Queen's County. He was of Lisbigny, was an only surviving child, married, and had a son John. The compiler guessed that a Rev. Ralph Warren, clerk, of Castlejordan in 1619 might have been an ancestor, because the name Ralph recurs in the family. Nothing else is known of him.",
        "records": [{"label": "Rev. Thomas Warren, A History and Genealogy of the Warren Family (1902), p. 315 (FamilySearch Books, image 330)", "url": "https://www.familysearch.org/library/books/viewer/104809/?offset=0#page=330&viewer=picture&o=search&n=0&q=Lisbigny"}],
        "checks": ["The Registry of Deeds (from 1708) may hold a lease of Lisbigny to a Thomas Warren; the 1717-1723 memorials show George Stringer of Lisbigny, so the Warrens probably came later."],
        "searched": [],
    },
    "IPOWERELIZ_LIS": {
        "bio": "Elizabeth Power (or Le Poer) was the second wife of John Warren of Lisbigny, according to Rev. Thomas Warren's family history (1902). Her children were Thomas and Eliza, who died young, William 'of Lisbigny', several daughters, and John Ralph Warren (died 1862). If William of Lisbigny was Mary Warren's father, she was Mary's grandmother; that link is tentative.",
        "records": [{"label": "Rev. Thomas Warren, A History and Genealogy of the Warren Family (1902), p. 315 (FamilySearch Books, image 330)", "url": "https://www.familysearch.org/library/books/viewer/104809/?offset=0#page=330&viewer=picture&o=search&n=0&q=Lisbigny"}],
        "checks": ["Her marriage (about 1780-1790) may be in the Ossory or Leighlin marriage licence bonds (FamilySearch full text) as Warren and Power."],
        "searched": [],
    },
    "IWARRENJOHNRALPH": {
        "bio": "John Ralph Warren continued the Warrens of Lisbigny, according to Rev. Thomas Warren's family history (1902). He lived in Upper Baggot Street, Dublin, and died in 1862. He married Caroline Turpin, who died in 1846 aged 56. Of their children only Rev. John Thomas Warren (1820-1897), rector of Ballymascanlon, Co. Louth, for 45 years, grew up; the compiler's information on the family probably came through his line. A John Ralph Warren still held land at Curraclone, Queen's County, in 1844 (Valuation Office books).\n\nHe is shown as a brother of William Warren of Curraghacronacon; that depends on the tentative link between William and this family.",
        "records": [
            {"label": "Rev. Thomas Warren, A History and Genealogy of the Warren Family (1902), p. 316 (FamilySearch Books, image 331)", "url": "https://www.familysearch.org/library/books/viewer/104809/?offset=0#page=331&viewer=picture&o=search&n=0&q=Lisbigny"},
            {"label": "Valuation Office books, 1844: John Ralph Warren, Curraclone, Queen's County (FamilySearch index)", "url": "https://www.familysearch.org/ark:/61903/1:1:QVMG-JN53"},
        ],
        "checks": ["His will or administration (1862) in the NAI calendars may name his brother William or his nieces, which would settle the link to Mary Warren."],
        "searched": [],
    },
    "ICARRMARYW": {
        "bio_add": "\n\nHer son William Warren Carr was born about 1857 at Lisbigney, the old home and burial place of the Warrens of Lisbigny and Stewart's Grove, next to her father's farm at Curraghacronacon. She very probably belonged to that family (see her father's page).",
    },
}


# ---- AncestryDNA ThruLines check (15 Dec 2026) ----
# ThruLines "potential ancestors" come from other members' trees. They are worth something only when
# DNA matches descend through a child OTHER than John's own ancestor; where the only path runs through
# John's own line, the suggestion is a tree guess with no DNA behind it at all.
TL = {
    "ILYNDONTHOMAS1811": {
        "bio_add": "\n\n**Can the Tybroughney Lyndon be joined to Thomas? (15 December 2026)** Not on the records found so far. No record names John Lyndon of Tibrid again after 1737, and none names both him and the Gurtrush Lyndons. The case for kinship is circumstantial: the same landlord (the Ponsonbys), the same barony (Iverk), and a rare surname. Up to 1860 the Registry of Deeds index has only two Lyndon families in Co. Kilkenny: John of Tibrid in 1737, and Thomas and Richard of Gurtrush in 1811. The nearest others were in Waterford city (Richard Lyndon, a Broad Street lease, 1722) and Dungarvan (George Lyndon, 1716; the Rev. Edward Lyndon, curate, 1747 to the 1770s). Thomas's son Richard was himself a cabinet maker in Waterford city in 1811, which may point to a Waterford connection as much as to Tybroughney. So the link stays a possibility and is not entered in the tree.\n\n**What happened at Tybroughney.** Robert Elliott of Clonmore took the townland from Lord Duncannon in 1737. The Briscoes were also of Tibraghny: Henry Briscoe in 1722-23 and John Briscoe Esq in 1763. The Furness family, John Lyndon's co-tenants, stayed nearby: in 1779 Richard and Joseph Furness were farmers at Corlahan, Co. Kilkenny, when Richard's youngest son William married Grace Hayden (born Vass), a widow of Carrick-on-Suir (memorial 234165). No Lyndon appears in that deed.\n\n**A Lyndon who married a Gamble (found 15 December 2026).** Richard Gamble of Cullenagh, parish of Kilmeadan, Co. Waterford, gent, made his will on 31 December 1764 (registered 17 November 1778, memorial 217717). He left his daughter Mary Lyndon a copper pan and a shilling, and her husband John Lyndon a shilling. One of the witnesses was Benjamin Lyndon of Co. Waterford, gent. So a John Lyndon had married Mary Gamble of Cullinagh by 1764. He could be Thomas's father: the dates fit for a son born in the 1750s or 1760s; Thomas's son and the Richard Lyndon senior of the 1811 deed both carry Richard Gamble's first name; and Thomas's son worked in Waterford city. Nothing yet names Thomas as John and Mary's son, so this is a tentative lead, not a link. If it holds, and Jane Gamble's Gambles of Cullinagh Cottage are the same family, the tree reaches the Cullinagh Gambles twice, through the Lyndons and through Jane.",
        "checks": [
            "Lead from Richard Gamble's 1764 will (memorial 217717): John Lyndon, husband of Mary Gamble of Cullinagh, and Benjamin Lyndon of Co. Waterford. To test whether John and Mary were Thomas's parents, look for a Lyndon-Gamble marriage licence or bond in the Waterford and Lismore diocesan index (about 1750-1764), for Lyndon baptisms in Kilmeadan and Waterford city registers, and for any later deed or will naming John, Benjamin or Mary Lyndon.",
            "The two unabstracted Duncannon leases of the 1720s were read on 15 Dec 2026 and neither concerns the Lyndons (see the search log). The earlier Furness and Lyndon lease of Tibrid was probably never registered, or was a sub-letting, so the Registry of Deeds is unlikely to give more; what is left is offline (below).",
            "Lead for the family's origin: the only Lyndons near Iverk in the deeds before 1800 are in Waterford city and Dungarvan, and Thomas's son Richard worked in Waterford city. Waterford Church of Ireland registers (St Olave's, Holy Trinity, St Patrick's) and the Rev. Edward Lyndon of Dungarvan (died by 1778) are worth a look.",
            "Still open for the earlier Tybroughney tenancy (Eustace's will abstracts are now done, see the search log): eighteenth-century Bessborough estate papers, privately held (enquiries via West Sussex Record Office); the Tithe Applotment Books for Tibberaghny and Fiddown (site down 14-15 Dec 2026). The 1659 census has no Lyndon, and the NLI's Bessborough papers start in 1826, so both are done.",
            "To prove Thomas > Richard > John: the Bessborough estate rentals 1826-1842 at the National Library of Ireland (MS 29,791 (1)-(17)); the National Archives will calendars after 1858 for Richard (died 1864?) and John (died 1878). The 1831 census extracts for Iverk (FamilySearch film 100158 item 63) cover Tibberaghny, Rathkieran, Kilmacow, Aglish, Pollrone and Clonmore but not Fiddown, so they could show Lyndons at Tybroughney in 1831 but not at Gurtrush.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "Registry of Deeds Index Project, main search", "what": "residence containing 'Tib', 1700-1800", "found": "70 entries. In Co. Kilkenny: Henry Briscoe of Tibraghny, 1722-23 (memorials 21728, 23365, 25313, 27428); John Briscoe Esq and Mary Whitely alias Briscoe of Tibranghny, 1763 (149424); and 62809 (Furness and Lyndon, 1737). No other Lyndon or Furness.", "url": "https://irishdeedsindex.net/search/index.php"},
            {"date": "15 Dec 2026", "where": "Registry of Deeds Index Project, main search", "what": "family name containing 'Furn', to 1800", "found": "64 entries, two in Co. Kilkenny: 62809 (1737) and 234165, marriage articles of 3 Apr 1779 for William Furness, son of Richard Furness, farmer of Corlahan, and Grace Hayden alias Vass of Carrick-on-Suir. No Lyndon.", "url": "https://irishdeedsindex.net/search/index.php"},
            {"date": "15 Dec 2026", "where": "Registry of Deeds Index Project, main search", "what": "wildcard L?nd*n, to 1860", "found": "176 entries. In the south-east only: George Lyndon, Dungarvan, 1716 (8643); Richard Lyndon, Broad Street lease, Waterford, 1722 (20574); John Lyndon of Tibrid, 1737 (62809); Rev Edward Lyndon, curate of Dungarvan, 1747, 1754, dead by 1778 (86861, 114293, 217828); Enoch Lindon, Cashel, 1749 (93456); Thomas and Richard of Gurtrush, 1811 (439963). The rest are Dublin, Cork and Ulster. Memorial 1498 (1710, a John Lyndon witness) is a Dublin deed.", "url": "https://irishdeedsindex.net/search/index.php"},
            {"date": "15 Dec 2026", "where": "Registry of Deeds Index Project, Grantors index", "what": "grantee L?nd?n", "found": "13 entries, 1708-1729, none from a Kilkenny grantor or a Ponsonby.", "url": "https://irishdeedsindex.net/grantors/index.php"},
            {"date": "15 Dec 2026", "where": "Registry of Deeds Index Project, Grantors index", "what": "grantor Ponsonby", "found": "23 entries. Lord Viscount Duncannon, 1708-1729: his will (27684) and leases to Lawden (30009), Aylward (31584), Elliott (32136), Bowers (32432), Murphy (36029), Colvill (38356), Haydon (38445), Nevill (38560) and Hunt (39017). None abstracted; 'Lawden' could be a misreading of Lyndon, and the Elliott lease could be Tibrid. Images need a FamilySearch sign-in.", "url": "https://irishdeedsindex.net/grantors/index.php"},
            {"date": "15 Dec 2026", "where": "National Library of Ireland, Bessborough papers collection list", "what": "anything before 1826, and Lyndon, Furness or Tibberaghny", "found": "The papers run 1826-1864 only (rentals MS 29,791 (1)-(17), 1826-1842). Nothing earlier, and none of the three names in the list."},
            {"date": "15 Dec 2026", "where": "FamilySearch catalogue, 1831 census extracts for Iverk (film 100158 item 63)", "what": "which parishes it covers", "found": "Tibberaghny, Rathkieran, Kilmacow, Aglish, Pollrone and Clonmore; not Fiddown, so not Gurtrush."},
            {"date": "15 Dec 2026", "where": "Vicars, Index to the Prerogative Wills of Ireland 1536-1810 (archive.org text)", "what": "Lyndon, Lindon, Furness", "found": "Lyndon wills are all Dublin, plus Jane Lindon 1736 (no place) and Thomas Lindon, revenue officer of Youghal, 1797. No Kilkenny or Waterford Lyndon, and no Furness. A James Roche of Tibraghney, Co. Kilkenny, is there."},
            {"date": "15 Dec 2026", "where": "Eustace, Registry of Deeds Abstracts of Wills, vol I (1708-1745), online copy", "what": "Lyndon, Furness, Tibrid", "found": "Nothing in the first hundred or so abstracts; the online copy breaks off there, so the rest of vol I and vols II-III are unread."},
            {"date": "15 Dec 2026", "where": "Kilkenny hearth money roll, 1664 (online)", "what": "Iverk", "found": "Only the barony of Ida is online; nothing for Iverk."},
            {"date": "15 Dec 2026", "where": "web search", "what": "Lyndon with Tybroughney, Tibberaghny, Fiddown or Piltown", "found": "Nothing relevant."},
            {"date": "15 Dec 2026", "where": "Registry of Deeds memorial books on FamilySearch (vol 45 p 456, film 008088375, image 235)", "what": "memorial 30009, Lord Duncannon to 'Lawden', in case it was Lyndon", "found": "Not Lyndon. A lease of 14 Oct 1725 from Brabazon, Lord Viscount Duncannon, to James Lowder (or Louder) of Kilmore, Co. Roscommon, of Drumshanbo and other townlands in Kiltoghert parish, Co. Leitrim."},
            {"date": "15 Dec 2026", "where": "Registry of Deeds memorial books on FamilySearch (vol 48 p 432, film 008093165, image 264)", "what": "memorial 32136, Lord Duncannon to Elliott, in case it was Tibrid", "found": "Not Tibrid. A lease of 4 Feb 1723[/4] to Robert Elliot of Clonmore, gent, of part of the lands of Fiddown, between the River Suir, Clonmore, Curlanough [Corlahan?] and the road to the street before the Great House of Fiddown; lives of Robert, his brother Edward Elliot and John Bowers junior; rent 80 pounds; registered 20 Jun 1726. No Lyndon or Furness."},
            {"date": "15 Dec 2026", "where": "Eustace, Registry of Deeds Abstracts of Wills, vols I-III, name indexes (read by John)", "what": "Lyndon and similar, Furness", "found": "No Furness in any volume, only a Furnell (of Castleroberts, a witness, in vol I). Vol I: only Edward Lyndon Esq, Master in Chancery, Dublin, executor of Roth Jones, 1725 (abstract 326). Vol II: Richard Gamble of Cullenagh, Co. Waterford, 1764 (abstract 595), naming his daughter Mary Lyndon and her husband John Lyndon, with Benjamin Lyndon as a witness. Vol III: Roger Lyndon of Tomduff, Co. Wexford, 1803 (abstract 299), not ours. Nothing for Tibrid."},
            {"date": "15 Dec 2026", "where": "Registry of Deeds memorial books on FamilySearch (vol 321 p 554, film 008093387, image 296)", "what": "memorial 217717, the will of Richard Gamble of Cullenagh", "found": "Will dated 31 Dec 1764, memorial registered 17 Nov 1778 by his son Richard. Lands of Cullenagh held from Lord Doneraile, split among sons Thomas, Richard, Robert and George; to his daughter Mary Lyndon a copper pan and a shilling, and to her husband John Lyndon a shilling; to his daughter Susanna Gamble and her husband Thomas Gamble a shilling each. Witnesses Andrew Kearney, Benjamin Lyndon and John Gunston, all of Co. Waterford, gents. No residence given for John Lyndon.", "url": "https://www.familysearch.org/en/search/film/008093387?cat=185720&i=295"},
        ],
    },
    "IONEILLEDMUND": {
        "checks": [
            "ThruLines, looked at again on 15 December 2026, still offers Philip O'Neill and Catherine Henebry as his parents, and this time there is some DNA behind it: five of John's matches, sharing 10 to 18 centimorgans, descend through two women whom other members' trees make Edmund's sisters, Honora O'Neill (married a Terry) and Mary O'Neill (married an O'Connell). Two separate sibling lines is better than one, but segments that small at fifth-cousin range prove nothing on their own, and every step of each path comes from a member's tree. The parents stay a lead.",
            "The birth claimed in that tree, 30 September 1810 at Ferry, Aghada, cannot be checked against the parish register, because none survives for the date: the National Library's Aghada (Cloyne) baptisms begin on 1 January 1815, and Killeagh, where Edmund later farmed and had his own children baptised, begins on 29 March 1829. So the 1810 date rests on something other than a Catholic register. Treat it as unsourced.",
            "A caution on that tree, found 15 December 2026: at the generation above, it offers Catherine Henebry's father as a man called 'Linking Jniberry', with no dates, no other children and no DNA path of any kind. That is somebody's working placeholder left in a public tree, and 'Jniberry' looks like a mangling of Henebry itself. It does not disprove the O'Neill suggestion, which rests on the matches and not on this tree's tidiness, but it is a reason to lean on the Killeagh register rather than on the tree.",
            "Worth doing: read the Killeagh marriage register image by image (National Library microfilm 04992/04, 11 November 1822 to 1 March 1881, 62 images) for Edmund's marriage to Mary McCarthy, about 1835 to 1845. Ancestry's index does not have it. The witnesses could name a brother or a brother-in-law and so test the Honora and Mary connection.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "registers.nli.ie (parish register date ranges)", "what": "how far back the Aghada and Killeagh Catholic registers go", "found": "Aghada baptisms from 1 Jan 1815 (marriages from 1838); Killeagh baptisms from 29 Mar 1829, marriages from 1 Nov 1822. Neither covers a birth about 1810.", "url": "https://registers.nli.ie/parishes/0003"},
            {"date": "15 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "baptism of an Edmund O'Neill, 1805-1815, Co. Cork", "found": "Nothing in or near Aghada or Killeagh. The ten indexed Edmund O'Neill baptisms of those years are in Tipperary, Kilkenny and Dublin.", "url": ANC},
            {"date": "15 Dec 2026", "where": "Ancestry, Ireland Catholic Parish Registers (index)", "what": "marriage of an Edmund O'Neill to a Mary McCarthy, about 1830-1850", "found": "Not in the index; the Killeagh register would have to be read image by image"},
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "whether the Philip O'Neill suggestion has DNA behind it", "found": "Yes, weakly: five matches of 10 to 18 cM through two putative sisters of Edmund (a Terry line and an O'Connell line). No match names recorded."},
            {"date": "19 Dec 2026", "where": "registers.nli.ie, Killeagh marriages (microfilm 04992/04, images 39-40)", "what": "marriage of Edmund O'Neill and Mary McCarthy: the 1837 marriages and the 1838-39 spread", "found": "Not found. Read by zoom from the NLI viewer; the 1837 entries show no O'Neill or Neill, and the 1838-39 spread shows only a James Neile and Mary Evans. Handwriting is faint and some lines are illegible, so this is not a clean negative. Years 1822-36 and 1840-45 remain unread. Use the viewer's Filter Events/Dates (Select Year, then Apply) to jump to a year.", "url": "https://registers.nli.ie/registers/vtls000634263?locale=en#page/39/mode/1up"},
        ],
    },
    "I262557481475": {
        "checks": [
            "ThruLines still offers Richard Rice and Bridget Healy as her parents. The DNA behind it is a single match sharing 12 centimorgans, descending through a woman another member's tree makes her sister (married a Murray). One small segment is not evidence, so this stays a lead.",
            "Her baptism, about 1806, cannot be found at all: the National Library's Callan (Ossory) registers begin on 27 January 1821, for baptisms and marriages alike, and nothing earlier survives for the parish. Her parents will have to come from another kind of record, such as her 1835 marriage entry, a will or the Tullamaine land records.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "registers.nli.ie (parish register date ranges)", "what": "how far back the Callan Catholic registers go", "found": "Baptisms and marriages both begin in January 1821, so a baptism about 1806 cannot be there", "url": "https://registers.nli.ie/parishes/0973"},
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "whether the Richard Rice suggestion has DNA behind it", "found": "One match of 12 cM, through a putative sister. No match name recorded."},
        ],
    },
    "I262552667961": {
        "checks": [
            "ThruLines offers Michael O'Brien (1775-1830) and Johanna 'Mammy Jug' Purcell (1777-1841) as her parents. Rejected on 15 December 2026 on the dates alone: they are only eleven and nine years older than Mary, and a daughter of theirs would not be surnamed Frazer. The DNA drawn on that path (three matches, 8 to 24 cM, every step a half-relationship) belongs to some other connection, if it means anything at all.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "the parents suggested for Mary Frazer", "found": "Michael O'Brien and Johanna Purcell, both born after 1774 and so far too young; rejected. No match names recorded."},
        ],
    },
    "I262553311972": {
        "checks": [
            "ThruLines offers Thomas Fitzgerald (1789-1845) and Ellen Drake (1793-1872) as his parents. Rejected on 15 December 2026: Thomas would have been fifteen when Maurice was born and Ellen eleven, and no DNA supports the pair either, because the only path ThruLines draws runs through Maurice himself, with no match descending from any other child of theirs. An Ellen Drake had already been turned down on 10 December 2026 as a suggested mother for Edmund O'Neill, from a Clonakilty tree.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "the parents suggested for Maurice Fitzgerald of Mortlestown, and whether any DNA match supports them", "found": "Thomas Fitzgerald and Ellen Drake, both too young; no match descends through any other child, so the suggestion rests on one member's tree. No match names recorded."},
        ],
    },
    "I262553837161": {
        "checks": [
            "ThruLines, on 15 December 2026, offers ALICE DANIEL (Deacon), 1778-1873, as his mother, with Henry Daniel (1810-1896) and a Patrick Daniel (1810-1894) as her other sons. Rejected as his mother on the dates: she would have been four years old when he was born about 1782. She is the Alice that the elder Henry's page already warns about, a tree's muddle of Eliza Deacon, who married the younger Henry in 1832. What the suggestion does show is that other members' trees squash this family by a generation, putting John, born 1782, in the same sibship as men born about 1810.",
            "New lead from the same page: Patrick Daniel, 1810-1894, whom those trees make a brother of John. Three of John McCarthy's matches, sharing 9, 23 and 26 centimorgans, descend from him through two of his own children, Richard Daniel (1841-1908) and Rebecca Daniel (1845-1920). That is the strongest DNA anywhere in this ThruLines set, and it is independent of the nine matches already recorded through Henry Daniel junior. Patrick belongs to the 1810 cohort, so he is more likely another son of the elder Henry, and so a brother of Henry junior, than a brother of John; he could also be one of John's own seven sons. Worth doing: his death in 1894 and the marriages of Richard and Rebecca should be in the civil registers of the Carrick-on-Suir or Callan districts, and would give his townland and his father's name.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "the parents suggested for John Daniel of Raheen, and whether any DNA supports them", "found": "Alice (Deacon) Daniel, born 1778, four years before him; rejected, and nothing descends from her except through John himself. The same page adds a Patrick Daniel (1810-1894) as a putative brother, with three matches of 9, 23 and 26 cM through two of his children. No match names recorded."},
        ],
    },
    "IDANHENRYSR": {
        "checks": [
            "The Alice Deacon warning on this page is borne out. ThruLines, on 15 December 2026, offers ALICE DANIEL (Deacon), 1778-1873, as the mother of John Daniel of Raheen, which the dates rule out, and both the name and the generation point to a tree confusing her with Eliza Deacon, who married the younger Henry in 1832. No DNA stands behind Alice herself.",
            "ThruLines also offers James Daniel, 1750-1805, as this Henry's father. That is the same unsourced claim this page already records from other researchers' trees, and nothing new stands behind it: no other child, and no DNA path except straight down John's own line. Leave it as a tree claim.",
            "A third man for this generation: the same ThruLines page puts a Patrick Daniel, 1810-1894, beside Henry junior, with three matches of 9 to 26 centimorgans descending through two of Patrick's children. If Henry senior is right as the father of the 1810 cohort, Patrick is probably another of his sons, which would make three brothers at Raheenarran and Blackbog rather than two. Patrick's death in 1894 and his children's marriages in the civil registers would place him.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "whether the Alice Deacon of other trees is this Henry's wife", "found": "No: she is offered as the mother of John Daniel of Raheen, born four years after her, so the suggestion fails on dates. No match names recorded."},
        ],
    },
    "I262553311260": {
        "checks": [
            "ThruLines, on 15 December 2026, offers Patrick Byrne (1783-1870) and Catherine 'Kate' Hughes (Kelly) (1786-1870) as parents, but hangs them on Eugene's wife, Bridget Callaghan, rather than on Eugene himself. That cannot be right: a daughter of Patrick Byrne would have been a Byrne, and Bridget was a Byrne only by marriage. Turned round, a Patrick Byrne of that age is a fair candidate for Eugene's own father, which is the first parent lead this line has had. There is no DNA behind it: ThruLines draws no path except straight down through John's own line, with no match descending from any other child, so the suggestion is one member's tree and nothing more. The 'Hughes (Kelly)' double surname suggests the same tree is unsure of its women's names.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "parents suggested for Eugene Byrne of Graigue, Kilworth", "found": "Patrick Byrne (1783-1870) and Catherine Hughes (Kelly), offered as parents of his wife Bridget Callaghan rather than of him; no match descends through any other child, so there is no DNA behind the pair. No match names recorded."},
        ],
    },
    "ICALLAGHANBRIDGET": {
        "bio": "Bridget Callaghan married Eugene Byrne, a farmer at Gortnahown and later at Graigue, just outside Kilworth, Co. Cork. She is named as the mother in her children's baptisms at Glanworth, among them Catharina (Kate), baptised 12 February 1845, who married Maurice Fitzgerald of Mortlestown, and Bridget, baptised 14 September 1850. Nothing is yet known of her own parents or of her dates.",
        "checks": [
            "ThruLines, on 15 December 2026, offers Patrick Byrne (1783-1870) and Catherine 'Kate' Hughes (Kelly) as her parents. Rejected: a daughter of Patrick Byrne would have been a Byrne, and Bridget was a Byrne only by her marriage to Eugene. The likelier reading is that the tree behind the suggestion attached Eugene's father to Eugene's wife; that note is on Eugene's page. No DNA supports the pair in any case.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "parents suggested for Bridget Callaghan", "found": "Patrick Byrne and Catherine Hughes (Kelly), which the surname rules out; no match descends through any other child of theirs. No match names recorded."},
        ],
    },
    "IMCCARTHYMARY_ON": {
        "checks": [
            "ThruLines, on 15 December 2026, offers John McCarthy (1790-1847) and Mary O'Connor as her parents, with one other child, Ellen McCarthy (1816-1889), who married a Curtin. One match descends that way, sharing 29 centimorgans, the largest single figure anywhere in this ThruLines set. One match is still one match, and McCarthy is the commonest surname in Cork, so this is a lead rather than a finding; but it is the only lead her parents have. Worth doing: look for Ellen McCarthy's baptism and her Curtin marriage in the Killeagh and Youghal registers, which would at least show whether an Ellen of that family existed.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "parents suggested for Mary McCarthy, wife of Edmund O'Neill, and whether any DNA supports them", "found": "John McCarthy (1790-1847) and Mary O'Connor, with one match of 29 cM through a putative sister who married a Curtin. No match names recorded."},
        ],
    },
    "I262553837179": {
        "searched": [
            {"date": "14 Dec 2026", "where": "Police Roll of Honour, Kilmoganny graveyard survey, FamilySearch, Ancestry hints", "what": "whether Edward Boyle was the sub-constable killed at Carrickshock, and who his wife was", "found": "The Carrickshock identification stays probable. Mary Boyle, who married Daniel Jaques at Fiddown in 1858, is his daughter and very probably Anne's sister. His wife was not found, and the line was worked to a dead end: what is left is offline, and is listed in TODO_later.md (the PSNI service-record search, the Kilmoganny combined register, the 1821 Fiddown census and the December 1831 newspapers)."},
            {"date": "15 Dec 2026", "where": "the repository's own notes", "what": "whether this line had been worked", "found": "Yes, to a dead end on 14 December 2026. That work was written up in HANDOVER_gen5_Carr.md and in the README, but not in this list, so the page read as untouched. Logged here so it does not look open again."},
        ],
    },
    "I262557480178": {
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "whether any DNA match sits on the Lyndon line and could help past the dead end", "found": "None. John had at least five children with descendants, and ThruLines shows no tested descendant of any of them: the line runs straight down to John McCarthy with no match anywhere on it. The same at Richard Lynden's level, and no Lyndon appears among the 36 potential ancestors. So the Lyndon line cannot be moved by DNA as things stand; it needs the Bessborough rentals and the Registry of Deeds."},
        ],
    },
    "I262558740398": {
        "checks": [
            "ThruLines, on 15 December 2026, offers Richard (or Robert) Gamble, 1744-1797, and Jane Cronyn, 1765-1818, as his parents, and gives him a brother, Dr T C Gamble, 1788-1872. One of John's matches, sharing 13 centimorgans, descends that way, through the doctor's son Thomas W Gamble (1822-1868) and grandson John F Gamble (1864-1939). Thirteen centimorgans at that distance is slight, but the path runs through another child and not through George himself, which is more than almost any other suggestion in this set manages, and it is the only parent lead George has. A doctor is also the kind of man who leaves records: finding Dr T C Gamble, and whether he was a brother of the George who died in 1813 aged twenty-six, would test the whole thing.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "parents suggested for George Gamble, and whether any DNA supports them", "found": "Richard (Robert) Gamble and Jane Cronyn, with one match of 13 cM descending through a putative brother, Dr T C Gamble (1788-1872). No match names recorded."},
        ],
    },
    "I262553312164": {
        "checks": [
            "ThruLines, on 15 December 2026, offers Thomas B Gubbins, 1772-1855, and an 'Annsville Mother', 1770-1813, as his parents, with a half-brother, Patrick H Gubbins, 1795-1866. Only one match supports it, sharing 9 centimorgans, and it is the same single match that is also offered as evidence for the Madden suggestion on Margaret Madden's page: the same woman, Mary M G Dooley (1824-1883), is made a daughter of Patrick Gubbins in the one tree and a daughter of a Bridget Maddin in the other. She cannot be both, so the one small segment proves neither, and no weight should be put on either suggestion. 'Annsville Mother' is a placeholder rather than a name.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "parents suggested for William Gubbins, and whether any DNA supports them", "found": "Thomas B Gubbins and an unnamed 'Annsville Mother'; a single 9 cM match, and the same match is recycled under the Madden suggestion with a different parentage for the woman it runs through. No match names recorded."},
        ],
    },
    "I262553312166": {
        "checks": [
            "ThruLines, on 15 December 2026, offers Thomas (Thomae) Madden, 1777-1800, and Maria 'Mary Ann' Gallerger, 1765-1800, as her parents. Rejected on the dates: Thomas would have been eight years old when Margaret was born about 1785, and the sister the suggestion gives her, Bridget Maddin, is dated 1795, five years before his own death date. The single 9 centimorgan match drawn on that path is the same match used for the Gubbins suggestion on William Gubbins's page, routed through the same woman under a different mother, so it supports neither.",
        ],
        "searched": [
            {"date": "15 Dec 2026", "where": "AncestryDNA ThruLines", "what": "parents suggested for Margaret Madden, and whether any DNA supports them", "found": "Thomas Madden (1777-1800) and Maria Gallerger; impossible on dates, and the one 9 cM match is shared with the Gubbins suggestion and contradicts it. No match names recorded."},
        ],
    },
}


DROP_CHECKS = {"IWARRENWILL": ("Catherine Warren, who died in the Abbeyleix district in 1879",),   # registers read 14 Dec 2026
               "IUNK_WARREN_M": ("Candidate: Catherine Warren, who died",),
               "I262552335905": ("Her parents are not yet known.",),   # answered by this work
               "ILYNDONTHOMAS1811": ("To find the earlier Lyndon tenancy of Tybroughney", "To prove Thomas > Richard > John", "Decisive next check, on FamilySearch"),   # replaced 15 Dec 2026
               "IUNK_AHERN_M": ("His baptism, about 1835-1839, should be in the Youghal", "His age varies in the records (shipwright of full age in 1868; 74")}   # superseded 12 Dec 2026


# ---- The Gambles of Cullinagh and the Achesons of Comeragh (15 Dec 2026) ----
# The block opened up when the Cullinagh Cottage bible, already sitting unread in Richard Gamble's
# Ancestry gallery, turned out to be his own signed account of the family, written in 1889.
G = "15 Dec 2026"
BIB = "Ancestry gallery of Richard Gamble (I262557103200)"

GAMBLE15 = {
    "I262558740398": {   # George Gamble, 1787-1813
        "bio_add": "\n\n**What the bible adds.** His son Richard, writing in 1889, calls himself 'the only son of my father George and his wife Anne Power', and says George 'was the oldest son of his father Richard'. George died in December 1813 at Cullinagh, aged twenty-six, when Richard was eighteen months old, so the farm must have been carried by others until Richard came of age. The forename of George's own father, Richard, agrees with what AncestryDNA's ThruLines proposes from other people's trees, which were put together without the bible.",
        "checks": [
            "George's parents are tentative, not probable. Two independent things point the same way (a family statement of 1889 and a 13 cM match descending through a supposed brother), but 13 centimorgans at that distance is slight, and the bible gives no dates or wife for the elder Richard. The test is Dr T C Gamble (1788-1872): a doctor leaves records, and a record making him a son of Richard Gamble of Cullinagh, or a brother of the George who died in 1813, would settle the step.",
            "No will has been found for him. He died in December 1813, before the civil calendars begin, so it would be a Waterford and Lismore diocesan will; the Phillimore indexes (FamilySearch collection 3498611) have not been searched.",
        ],
        "searched": [
            {"date": G, "where": BIB, "what": "the two pages of the 1936 transcription of the Cullinagh Cottage bible", "found": "Richard Gamble's statements of May and November 1889 and of 1896, naming George Gamble and Anne Power as his parents and carrying the male line back five further generations to Thomas of Cullinagh, who leased the place from John Otterington in 1695."},
            {"date": G, "where": "landedestates.ie (NUI Galway)", "what": "the Gamble holding at Cullenagh, Kilmeadan, and the 1695 lease", "found": "Estate 3429 states that 'the 1695 original lease was between John Otterington and Thomas Gamble', and records Stephen Gamble selling his interest in the Encumbered Estates Court in 1855 and the Landed Estates Court in 1864. Property 4298: the 1850 occupier of Cullenagh was Mrs Margaret Gamble, valuation \u00a311 15s, under the Viscount Doneraile estate.", "url": "https://landedestates.ie/estate/3429"},
        ],
    },
    "I262557103200": {   # Richard Gamble, 1812-1907
        "searched": [
            {"date": G, "where": BIB, "what": "every item in his Ancestry gallery, to see what had not been read", "found": "Two pages headed 'Transcribed From Cullinagh Cottage Bible in 1936 Plus Notes', shared by another member in 2019 and never worked through: his own statements of 1889 and 1896. Also a September 1979 colour photograph of his and Catherine's tomb at Kilmeaden, with the inscription hidden by lichen."},
            {"date": G, "where": "Ancestry, his source list", "what": "the Calendar of Wills and Administrations entry attached to him", "found": "Indexed only: Richard Gamble, died 31 Mar 1907, Waterford, primary beneficiary Richard Gamble. The citation points at willcalendars.nationalarchives.ie, which is not reachable; the calendar page itself has not been read."},
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Richard Gamble, Waterford district, 1900-1910", "found": "Richard Gamble, 1907, aged 95 (cide-4905075). The tree says 94; the register page (files/civil/deaths_returns/deaths_1907/05528/4549699.pdf) would settle it.", "url": IGS + "&firstname=Richard&lastname=Gamble&yearStart=1900&yearEnd=1910&event-death=on&location=Waterford"},
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "all Gamble deaths around Cullinagh, 1900-1950, to place the other Gamble households", "found": "William 1932 (82), Anne 1911 (58), Mary 1942 (63), Francis 1946 (70), George 1946 (59), Richard 1947 (70), besides his own children. The neighbouring William and George of the 1901 census belong to the other branches of the townland and have not been tied in."},
        ],
    },
    "I262557103201": {   # Catherine Acheson
        "searched": [
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Catherine Gamble, Waterford district, 1890-1900", "found": "Catherine Gamble, 1896, aged 78 (cide-4110857), which matches the bible exactly. Register page files/civil/deaths_returns/deaths_1896/05897/4673041.pdf, not yet read.", "url": IGS + "&firstname=Catherine&lastname=Gamble&yearStart=1890&yearEnd=1900&event-death=on&location=Waterford"},
        ],
    },
    "I262553185316": {   # Jane Gamble
        "searched": [
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Jane Kennington, 1880-1890", "found": "Jane Kennington, 1884, Waterford district, aged 38 (cide-6298106). The age fits the bible's 19 May 1845 and rules out the 13 January 1845 the tree carried.", "url": IGS + "&firstname=Jane&lastname=Kennington&yearStart=1880&yearEnd=1890&event-death=on&location=Waterford"},
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Kennington deaths in the Waterford and Carrick-on-Suir districts, 1881-1890, for her children", "found": "Richard 1881 (12, which matches the Graigavine burial already in the tree), Mary 1881 (2), Catherine 1883 (16), Moses 1886 (23), Rosanna 1888 (24), Richard 1889 (22). Probably all children of Moses and Jane; none of the register pages has been read, so none has been added."},
        ],
    },
    "I262558570926": {   # Sarah (Sally) Gamble
        "searched": [
            {"date": G, "where": "irishgenealogy.ie, civil marriages", "what": "Gamble marriages in the Waterford district, 1860-1890, for Richard and Catherine's daughters", "found": "Fifteen results. Two are theirs: Joseph Thompson and Sarah Gamble, 25 Jul 1863 (cima-3323147; the same entry is indexed again under John Thompson), and Edward Johnston and Susan Gamble, 7 Jan 1874 (cima-2832703). Others not yet placed: Richard Kennington and Eliza Gamble 1867, Richard Power and Anne Gamble 1862, William Batchelor and Alice Gamble 1862, Robert Scollon and Jane Gamble 1866, John Crampton and Susan Gamble 1878, William Kelly and Kate Gamble 1888. Five more on a second page, unseen.", "url": IGS + "&lastname=Gamble&yearStart=1860&yearEnd=1890&event-marriage=on&location=Waterford"},
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Sarah Thompson, Kilmacthomas district", "found": "Sarah Thompson, 1925, aged 88 (cide-2705376), which fits the bible's birth of 16 Sep 1836 and the Kealfoun death already in the tree."},
        ],
    },
    "I262558740401": {   # Ann Power
        "bio_add": "\n\n**What the bible adds.** Richard Gamble's 1889 entry names his mother as Anne Power, and him as her only son. She outlived George by fifty-five years and is recorded as dying in Dublin South in 1868.",
        "checks": [
            "Nothing new was found for her on 15 December 2026. Her Dublin South death entry of 1868 is still the next step: it should give her age and address, and whether she had remarried after George died in 1813.",
        ],
        "searched": [
            {"date": G, "where": BIB, "what": "whether the bible names her family or says anything of her after 1813", "found": "Only her name, as George's wife and Richard's mother. Nothing about her people or her widowhood."},
        ],
    },
    "I262558570915": {   # Robert Acheson, abt 1789-1864
        "bio_add": "\n\n**His death found.** Robert Acheson died at Briska, Kilrossanty, on 28 May 1864, and the civil register gives his age as 75, which fits a birth about 1789. His wife Sarah died at the same house in May 1871, aged 76. His daughter Catherine's husband called him 'Robert Acheson of Comragh' in 1889.",
        "checks": [
            "His link to Catherine Gamble is now probable rather than tentative. Her husband names him twice in the family bible, and AncestryDNA shows matches descending from five of Robert's other children besides Catherine: Anne (1834-1901), Elizabeth (1826-1891), Mary (1815-1862), Sarah (1832-1912) and Susan (1821-1850). That is a strong pattern for a man of this date.",
            "One caution on the DNA. The line through Mary Acheson runs on through a Gamble-Kennington marriage, so those matches may be sharing Kennington ancestry with John rather than Acheson. The Armstrong line from Anne and the two lines from Elizabeth do not have that problem, and they are what the case rests on.",
            "His own parents stay tentative. On 15 December 2026 every one of the 24 ThruLines matches offered for John Acheson (1750-1827) was found to descend through Robert himself, so they say nothing about whose son Robert was. Nothing but the family arrangement of the tree now links Robert to John Acheson and Mary Rainsberry of Rehill.",
            "Searching note: Kilrossanty, Briska and Comeragh are in the KILMACTHOMAS registration district, not Waterford. irishgenealogy.ie filters by district, not county, so an Acheson search under 'Waterford' returns nothing for this family.",
        ],
        "searched": [
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Robert Acheson, Co. Waterford, 1860-1870", "found": "Nothing under Waterford. Under Kilmacthomas: Robert Acheson, 1864, aged 75 (cide-8534824), which is him. Register page files/civil/deaths_returns/deaths_1864/21016/7373212.pdf, not yet read.", "url": IGS + "&firstname=Robert&lastname=Acheson&yearStart=1860&yearEnd=1870&event-death=on&location=Kilmacthomas"},
            {"date": G, "where": "irishgenealogy.ie, civil marriages", "what": "any Acheson marriage in Kilmacthomas district, 1845-1885, for his children", "found": "None at all. The only Acheson or Aitchison marriage in the Waterford district between 1845 and 1895 is George Aitchison and Isabella Palmer, 25 Apr 1849 (cima-3187988). His daughters married under their husbands' names and his sons seem to have married elsewhere or before civil registration."},
            {"date": G, "where": "AncestryDNA ThruLines", "what": "which of Robert Acheson's children carry DNA matches", "found": "Matches descend through Anne (two lines, 15 and 22 cM, plus a private match), Elizabeth (two lines, 27/29 cM and 29 cM), Mary (16 cM, but through a Kennington marriage), Sarah (seven matches) and Susan (four), as well as Catherine's own line. No match names recorded."},
        ],
    },
    "I262558570917": {   # Sarah Gaines
        "bio_add": "\n\n**Her death found.** Sarah Acheson died at Briska, Kilrossanty, on 10 May 1871; the civil register gives her age as 76, so she was born about 1795, which agrees with the Maudemount birth of 1796 already in the tree.",
        "checks": [
            "She is Catherine Gamble's mother by inference, not by record. She was Robert Acheson's wife from their marriage in 1814 until his death in 1864 and died at the same house seven years later, so Catherine, born 1817, was almost certainly hers; but the bible names only the father, and no register has been read.",
            "The Acheson-Gaines marriage licence of about 1814-15 (Cashel and Emly, or Waterford and Lismore) is still the record that would prove her maiden name and her own father.",
        ],
        "searched": [
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Sarah Acheson, 1865-1880", "found": "Sarah Acheson, 1871, Kilmacthomas district, aged 76 (cide-7226839; the same entry is indexed again as cidenc-671371). Register page files/civil/deaths_returns/deaths_1871/20771/7286765.pdf, not yet read.", "url": IGS + "&firstname=Sarah&lastname=Acheson&yearStart=1865&yearEnd=1880&event-death=on&location=Kilmacthomas"},
        ],
    },
    "I262558571991": {   # John Acheson, abt 1750-1827
        "checks": [
            "Checked by DNA on 15 December 2026 and not supported. All 24 of his ThruLines matches run down through his supposed son Robert, which is John McCarthy's own line, so none of them is evidence that Robert belonged to this family. The link stays tentative until a record is found.",
            "There is also a conflict to settle in the next generation down. A John Acheson died in the Kilmacthomas district in 1894 aged 60 (cide-3939648), while the tree has Robert's son John dying at Lemybrien in 1893 aged about 65, with two different days recorded for it (10 July and 18 July 1893). One of the three is wrong; the register images would show which.",
        ],
        "searched": [
            {"date": G, "where": "AncestryDNA ThruLines", "what": "whether any DNA match supports John Acheson and Mary Rainsberry as Robert Acheson's parents", "found": "No. All 24 matches descend through Robert himself, so they test nothing above him. No match names recorded."},
            {"date": G, "where": "irishgenealogy.ie, civil deaths", "what": "Acheson deaths in the Kilmacthomas district, 1885-1915, for the family's later generation", "found": "John 1894 (aged 60), Charles 1890 (18), Sarah 1897 (0), William 1910 (53), Ellen 1914 (83). The 1894 John conflicts with the 1893 death already in the tree."},
            {"date": G, "where": "titheapplotmentbooks.nationalarchives.ie", "what": "John Acheson at Shanrahan, Co. Tipperary, as the 'to revisit' note asks", "found": "The site is still unreachable, as on 14 December: robots.txt cannot be read, over both http and https. Stays on the recheck list."},
        ],
    },
    "I262558571998": {   # Mary Rainsberry
        "checks": [
            "Nothing new on 15 December 2026, and the DNA does not reach her: every match offered for her husband descends through Robert Acheson, so none of them tests this generation. The Cashel or Lismore marriage licence bond index, for an Acheson-Rainsberry licence about 1775-85, is still the only lead.",
        ],
        "searched": [
            {"date": G, "where": "AncestryDNA ThruLines", "what": "whether any DNA match sits above Robert Acheson on the Rainsberry side", "found": "None. The Rainsberrys carry no matches of their own; the whole 24 belong to Robert's line."},
        ],
    },
}


def apply(R):
    for pid, starts in DROP_CHECKS.items():
        if pid in R: R[pid]["checks"] = [c for c in R[pid].get("checks", []) if not c.startswith(starts)]
    for pid, v in list(GEN5.items()) + list(TL.items()) + list(GAMBLE15.items()):
        r = R.setdefault(pid, {"bio": "", "records": [], "checks": [], "refs": []})
        if "bio" in v and (not r.get("bio") or v.get("bio_force")): r["bio"] = v["bio"]
        if "bio_add" in v and v["bio_add"].strip() not in r.get("bio", ""): r["bio"] = r.get("bio", "") + v["bio_add"]
        r.setdefault("records", []); r.setdefault("checks", []); r.setdefault("refs", [])
        for x in v.get("records", []):
            if x["label"] not in [y["label"] for y in r["records"]]: r["records"].append(x)
        for c in v.get("checks", []):
            if c not in r["checks"]: r["checks"].append(c)
        s = r.setdefault("searched", [])
        for x in v.get("searched", []):
            if x not in s: s.append(x)


if "R" in globals():
    apply(R)
elif __name__ == "__main__":
    import json, os
    p = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "data", "research.json")
    R = json.load(open(p))
    apply(R)
    json.dump(R, open(p, "w"), ensure_ascii=False, indent=1)
    print("research_gen5: applied")
