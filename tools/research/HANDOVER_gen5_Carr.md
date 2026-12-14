# Handover: next chat (Family Tree 4), 3x great-grandparent row, Carr line first

Repo: JohnMcCarthyFlinders/Family (Ancestry tree 195534832, ancestry.com.au). Read `tools/research/README.md` first: it has the pipeline, John's rules, the gen-5 row tracker and Ancestry working notes. This note adds what we learned on the Ahern line (12-14 Dec 2026) that should speed up the next slots.

## Standing rules (unchanged)
- Commit as John McCarthy: `git -c user.name="John McCarthy" -c user.email="john.mccarthy@flinders.edu.au"`. Always `git pull --rebase` before pushing to main. **Do not republish gh-pages.**
- Never sign in or type passwords; no CAPTCHA or bot-check workarounds; Ancestry at human pace; no DNA match names; ask before deleting on Ancestry.
- Proven / probable / tentative kept distinct (certainty colours: dark green / bright green / orange). Blood relatives only on the map. Living people: name, family links and town only.
- John has given permission to use all heritage websites, and wants Ancestry kept up to date (hints).

## Next targets (empty slots in the row)
Work in this order, unless John says otherwise:
1. **Carr: `IUNK_CARR_M`**, the mother of Henry Carr (born about 1828, Queen's County; died 1894, Abbeyleix district). Henry's father was **Henry Carr** (`ICARRHENRYSR`, probably born before 1805). Henry jr married **Mary Warren** at Abbeyleix on 6 Dec 1855. The family was **Protestant** and lived around Ballinakill, Abbeyleix and Lisbigney.
2. **Warren: `IUNK_WARREN_M`** (14 Dec 2026: William's land and a tentative Lisbigny pedigree added; see the README row tracker), the mother of Mary Warren. Her father was William Warren, very probably the de Vesci tenant at Curraghacronacon, Abbeyleix, in 1850.
3. **Daniel: `IUNK_DANIEL_M`**, the wife of John Daniel of Raheen, Fiddown, Co. Kilkenny (Church of Ireland). The Fiddown CoI baptisms before 1877 are lost.
4. **Boyle: `IUNK_BOYLE_M`**, the mother of Anne Boyle (born about 1827). Her father was Edward Boyle, probably the sub-constable killed at Carrickshock on 14 Dec 1831, which would leave a widow.

Done: Ahern, with **Mary Flyn** named tentatively (see below). Carr and Warren (14 Dec 2026) are blocked on the Abbeyleix Church of Ireland register, which is not online; their remaining work is in `TODO_later.md`. Daniel (wife named tentatively as Mary, d. 1864) and Boyle (wife unknown; leads in `TODO_later.md`) done to a dead end on 14 Dec 2026.

## Workflow that worked
1. **Read the slot's page first.** `data/research.json` holds the bio, records, checks and the "searched" log. Don't repeat a logged search.
2. **Set up the evidence ladder before searching:**
   - the child's ages in every census and at death, which give a birth window;
   - the father's name and occupation from the child's marriage(s);
   - the residence at marriage;
   - the denomination of every event.
3. **Find which registers cover the place and year,** then **check for gaps**. Tally baptisms by year for a common surname in that parish; if one year has plenty of Walsh entries but none for your surname, the gap is in the family, not the register.
4. **Collect every couple** in the parish with the right father's first name, and read each record page for the mother's surname. Several couples often share the same pair of first names (Killeagh had three "Michael and Mary Ahern" couples).
5. **Rule candidates out with civil deaths.** The 1864+ death index gives ages, so you can see whether a namesake died young. John downloads the PDFs and sends screenshots.
6. **Griffith's Valuation** (griffiths.librariesireland.ie) for the father's holding about 1850:
   - The name search ignores the county filter; use the place search and the parish filter instead.
   - The record's "printed page" link gives a full JPG (`/gv4/z/pix/NNN/NNNNNN.jpg`). Set the img to 1500px wide and zoom-screenshot it for captures.
7. **Record as you go:**
   - each search goes into the slot's `searched` list (in `tools/research/research_gen5.py`), with date, where, what, found and URL;
   - captures go into `data/evidence.json` (with `prim: []` for records), with a crop in `media/evidence` and a 420px thumbnail in `media/evidence/thumb`.
   - Then run `python3 tools/research/research_gen5.py`, `tools/certainty.py` and `tools/sides.py`, and commit.
8. **When the evidence plateaus,** offer John a *tentative* naming rather than leaving the slot blank. Use a `*_14dec2026`-style guarded function in `tools/corrections.py`, an OVERRIDES entry in `tools/certainty.py`, and a `bio_force` bio. That is what he chose for Ahern ("we need to move on").

## Site-specific tips
- **Ancestry Catholic registers (collection 61039)** index Catholic parishes only.
  - The Carr/Warren/Daniel lines are Protestant, so the Catholic index won't help; use Church of Ireland sources (below).
  - Search URL pattern: `/search/collections/61039/?name=_Surname&father=Given&birth=YYYY&birth_x=N-0-0&event=_parish-county-ireland_&eventx=1&count=50`.
  - Parish slugs like `_clashmore-and-kinsalebeg-waterford-ireland_` work.
  - Record pages give the mother's maiden name and sometimes a residence; the image viewer zooms with the left toolbar and pans by dragging.
- **Don't loop `fetch()` over many Ancestry record pages.** It froze the tab, and later Ancestry returned errors. One page at a time, with waits.
- **irishgenealogy.ie** (John is signed in):
  - Search: `/search/?firstname=&lastname=&yearStart=&yearEnd=&event-death=on&location=District&perPage=100`.
  - Records: `/view/?record_id=cide-…` (deaths), `cibi-` (births), `cima-` (marriages); the "View record image" link is a PDF.
  - **I can't render the PDFs**: the tab shows blank, and injecting pdf.js is blocked. Collect the PDF URLs and ask John for screenshots.
  - The birth index shows the mother's maiden name only from 1900.
  - The church records there cover Dublin, Kerry, Cork & Ross and Carlow, so **not Laois or Ossory**.
- **NAI census 1901/1911** (nationalarchives.ie/collections/search-the-census/):
  - Fill in the form; the results URL uses a hash, which you can edit directly: `…/search-results/#census_year=1911&surname__icontains=Carr&county=Laois&ded__icontains=Ballinakill&limit=100` (then `&offset=100`).
  - The record page has the Form A PDF link (`view-pdf/?doc=nai…`); John screenshots it.
  - Laois appears as "Queen's Co." in the county list.
- **FamilySearch:** John is signed in, so collection searches work, e.g. `familysearch.org/search/record/results?q.givenName=&q.surname=&f.collectionId=2346275` (Census Search Forms 1841/51). Useful for Protestant registers and indexes where available.
- **Census Search Forms (1841/1851):** worth one search per slot. There was nothing for the Ahern line.
- **Find a Grave** listings by cemetery have no inscriptions here. **Historic Graves** (historicgraves.com) has real inscriptions, which can name the father of the deceased.
- **ChatGPT research John shares:** check every claim at the source before using it.
  - The Towns Atlas claims were accurate.
  - It made a chronology slip and was out of date on what we already held.
  - Its best contribution was a lead to the **1831 tithe defaulters lists** (discovery.failteromhat.com/tithes1831/). Those cover Cork mainly, but check whether any exist for Laois or Kilkenny.

## Source ideas for the Protestant, Laois and Kilkenny slots
- **Church of Ireland registers:**
  - Many burned in 1922. Check the RCB Library "List of parish registers" (churchofireland.org, PARISHREGISTERS.pdf) and the NAI CoI microfilm list for **Abbeyleix, Ballinakill (Ballinakill/Dysartgallen), Rathdowney, Fiddown, Kilmoganny**.
  - Some survive locally or as RCB transcripts.
- **Tithe Applotment Books** (titheapplotmentbooks.nationalarchives.ie): about 1823–37, heads of holdings. Look for a Henry Carr and a William Warren around Ballinakill and Abbeyleix.
- **Estate records:** the de Vesci (Abbeyleix) estate papers are at NLI and PRONI. William Warren was a de Vesci tenant.
- **Griffith's Valuation, Queen's County (about 1850–52),** plus the Valuation Office revision books, to follow a holding to the next generation.
- **Laois Heritage Society and Laois County Library** have graveyard transcriptions (Abbeyleix, Ballinakill, Dysartgallen).
- **Registry of Deeds** (index on FamilySearch): Protestant farmers leased land. A lease can name a wife and children.
- **Wills:** the calendars of wills and administrations (NAI, 1858+) for the deaths of the elder Henry Carr and of William Warren.
- **Kilkenny (Boyle):** the police death at Carrickshock (1831) may be covered in Constabulary records, newspapers, the CSO Registered Papers or a pension or gratuity to the widow, and Hugginstown/Knocktopher parish records.

## Current state
- Last commit on main: d45db9f, "Name Michael Ahern's mother tentatively as Mary Flyn (Killeagh 1836)".
- Ancestry: Mary Flyn (262822010693) has been added as Michael Ahern's mother.
- The site's local server, for Playwright checks: `python3 -m http.server 8765` from the repo. Test scripts are in `/home/claude/shots` (they may not exist in a new session).
