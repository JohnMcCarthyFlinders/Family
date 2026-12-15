# Research scripts and how to resume

These scripts write the biographies, records, open questions ("checks") and place pictures shown on the site. Their output is in `data/research.json`, `data/pics.json` and `data/evidence.json`.

## Setting up a new session

The scripts use fixed paths, so put things back where they were:

```
git clone https://github.com/JohnMcCarthyFlinders/Family /home/claude/family
mkdir -p /home/claude/scripts /home/claude/gedin
cp /home/claude/family/tools/research/* /home/claude/scripts/
# Attach "McCarthy Family Tree.ged" (the December 2026 export kept by John; it may arrive
# as "McCarthy Family Tree.ged.txt" or inside a .zip, since chat uploads may refuse .ged) and copy it to:
#   /home/claude/gedin/McCarthy Family Tree.ged
```

Use that same GEDCOM file, not a new export from Ancestry. `tools/corrections.py` adds people with its own ids (e.g. `IONEILLKATE`) that were later also added on Ancestry under Ancestry ids, so a fresh export would create duplicates.

## Rebuild

Run from `/home/claude/family`:

```
python3 -I tools/gedcom2json.py "/home/claude/gedin/McCarthy Family Tree.ged" data/tree.json   # applies corrections.py and religion.py
python3 /home/claude/scripts/research.py        # runs research_piltown, kickham, cromwell, carr, ancestors, mysteries, pics
python3 /home/claude/scripts/evidence.py .      # builds its own list, and keeps any capture already in data/evidence.json
                                                # that it doesn't build (hand-added ones are safe); reuses media/evidence/*.jpg
python3 /home/claude/scripts/album.py           # Kennington album photos (after evidence.py)
python3 -I tools/certainty.py                   # how sure each child-parent link is -> data/certainty.json
python3 tools/sides.py                          # paternal / maternal side files
```

Commit as John McCarthy (`git -c user.name="John McCarthy" ...`) and push; GitHub Pages serves the site.

## Where things go

- New facts, people and families from records: `tools/corrections.py`, in the "Findings from Ancestry record hints" section. Use the `ev`, `addp`, `addfam`, `addev` and `note` helpers, and guard each block so it runs once.
- Biographies, record links and open questions: append to `research_mysteries.py`. Use `addk(pid, bio, records, checks, refs)` for new people, and edit `R[pid]` for existing ones.
- Pictures for people: the `ASSIGN` table in `research_pics.py`.

## Working rules agreed with John

- Mark anything not proven as "probable" in both places, and say what would prove it.
- Apply each finding to the Ancestry tree (tree 195534832, ancestry.com.au) and to this site. John wants Ancestry kept up to date as work goes along (12 Dec 2026), because good hints follow from it: don't let site-only findings pile up.
- Ancestry editing (Claude in Chrome): person pages are /family-tree/person/tree/195534832/person/<id>/facts, where <id> is the GEDCOM id without the 'I' (ids made in corrections.py, like IMCCMARIA1857, have different Ancestry ids: find them through a relative's page). Fact descriptions are capped at 1,024 characters. Put the register transcription and the irishgenealogy record id in the description. Ask John before deleting anything there.
- irishgenealogy.ie search URLs: /search/?church-or-civil=civil&firstname=..&lastname=..&yearStart=..&yearEnd=..&event-birth=on (or event-marriage, event-death)&location=..&mothers-surname=..  Record pages are /view?record_id=cibi-/cima-/cide-<n>; the page links the register PDF, which John downloads and sends as a screenshot.
- Historic Graves (historicgraves.com) has transcribed headstones with photos for many Irish graveyards; the photo URL is on the grave page. Captures of web pages or photos can be taken with the Chrome screenshot tool (save_to_disk) and cropped in the workspace.
- Never sign in or enter passwords for him. Don't bypass CAPTCHAs or bot checks. Work on Ancestry at human pace; no bulk scraping. Don't publish DNA match names.
- irishgenealogy.ie register PDFs don't render in Claude's browser, but if John downloads one and uploads it, Claude can read it in the workspace (`pdftoppm -r 110 -png file.pdf page`, then view the PNG). That is easier for him than screenshots. Ancestry register images still need his screenshots.
- irishgenealogy sometimes links the wrong image: files ending in 'a' (e.g. 4869906a.pdf) are late single-entry copies, and the full register page is usually the same name without the 'a'.
- The section 61 declaration on irishgenealogy.ie is approved in the name John McCarthy.
- Pictures (John's request, 10 Dec 2026): when adding images for a person or place, prefer ones contemporary to the person's lifetime (period engravings, Lawrence Collection photographs, early maps and the like). Modern photographs are fine when nothing contemporary exists. Apply this to new additions; existing pictures don't need a review.
- Register screenshots John sends are primary sources: add each to the person's page as a record capture (`evidence.py`, or straight into `data/evidence.json`), with a caption giving the transcription.
- Names (John's request): use the vernacular form (Maurice, not Mauritius) as the main name, and keep the Latin register form as an alternate ('aka' on the site; an Also Known As fact on Ancestry).
- Map places are set by hand in `data/geo.json` (no geocoding script). Check each new key on the map: 'Knockany' had been placed in Co. Down; Knockainy, Co. Limerick, is 52.4746, -8.4892 (logainm.ie).
- Only one chat should push to the repo at a time. Always `git pull --rebase` before pushing.
- The map shows blood relatives only (John's rule, 10 Dec 2026): the home person, their ancestors and every descendant of those ancestors. People related only by marriage are left off it, though they keep their pages.
- People with no chain of family links to the home person are left out of the site altogether (`drop_unconnected` in corrections.py; listed in the "Tidied" log). They stay in the Ancestry tree until John decides about deleting them there. If a link is unproven but has some evidence, reconnect it and mark it "probable" rather than leave an island.

## State at the end of the 9 December 2026 session

Resolved:
- Ahern: Michael Ahern, shipwright, married Kate O'Neill at Youghal in 1868. Their twins Bridget and Mary were born on 24 April 1882 at Strand Street. Kate died on 17 August 1892 at Market Square. Michael married Helena Bracken alias Loughlin in 1893. Bridget married Patrick Kickham on 6 September 1910. No older children were found.
- Walsh: Mary Walsh Kickham's probable parents are Michael Walsh and Margaret Mara of Ballyneale. They had children baptised there in 1840 (name left blank), 1842 (Mary) and 1845 (Bridget).

## 10 December 2026 session (overnight; stalled for about 7 hours midway)

Found and written up (end of `research_mysteries.py`):
- Griffith's Valuation 1852 (free at griffiths.librariesireland.ie): "Maurice Fitzgerald, jun." held 33 + 182 acres at Mortlestown from the Court of Chancery; an older Maurice Fitzgerald lived on his land. Eugene Byrne held 43 acres at Graigue, Kilworth, from Messrs Aylmer & Twiste, with five cottiers.
- 1901 census, Mortlestown house 17: Kate Fitzgerald (née Byrne), widow, with her sister Bridget Byrne and granddaughter Kathleen McCarthy (also counted in Kilfinane). The 1911 "Kate McCarthy, 64, born Co. Cork" is Kate Fitzgerald.
- Civil death indexes for Maurice Fitzgerald (1878), Maria Fitzgerald (1874), Eugene Byrne (1879), Katherine Fitzgerald (1924), Bridget Byrne (1928, probable).
- James Gubbins Fitzgerald of Dudley House, Beddington, died 1926; estate £5,771.

Applied to Ancestry (10 Dec, later): Bridget Byrne and her siblings John, Alice, David and Margaret, and mother Bridget Callaghan, added to Eugene Byrne's family; residences 1852/1901/1911 and death-register details added. Hints still to review: Edmund O'Neill (b. 1810 Ferry, Aghada; d. 7 Aug 1889 Ballymacoda; Find a Grave; tithe 1833), Edward Loughlin (Catholic bookseller 1864; wife Norry Scannell), Mary T McCarthy d. 1892 Tipperary (index shows a Mary McCarthy aged 66, so probably wrong), Michael Ahern US censuses (wrong man: ours stayed in Youghal). Dr David Barry of Killally East, Kilworth (b. c1866) is Bridget Byrne's nephew: his mother was a Byrne sister.

Not done: early Kilfinane McCarthys, 20th-century relatives (van Hengel, Tom McCarthy in New York). Gamble/Acheson was worked on 15 Dec 2026, see below.

Browser notes: irishgenealogy.ie search and view pages work in John's Chrome (`/search/?church-or-civil=civil&...`); its register PDFs are CCITT-fax images that neither the Chrome viewer nor screenshots show, so John still reads them. The NAI census search takes hash parameters, e.g. `#census_year=1901&townland__icontains=Mortlestown&county=Limerick&limit=100`.

Still open:
- The senior Maurice Fitzgerald of Mortlestown in 1852 (a Maurice Fitzgerald died in the Kilmallock district in 1872 aged 80).
- The mothers of Anne Boyle and James Daniel.
- The godparents of the Kickham children (1867-80), which might name Walsh or Mara relatives and so prove Mary Walsh's parents.

Applied to Ancestry (10 Dec, after John's register screenshots): Hannah Byrne now has spouse Timothy Barry and son David Barry (b. 23 Aug 1866, Ballylegan, Kilworth). Edmund O'Neill now has his death (7 Aug 1889, Ballycrenane, Ballymacoda; register details in the description), wife Mary McCarthy (from Philip's baptism; Kate kept as their child) and son Philip O'Neill. The "Potential father/mother" DNA suggestions on Edmund were not accepted. Ellen Drake (Dalton Family Tree, Clonakilty) rejected as a mother suggestion: John to click "No". Kate's 1845 baptism stays probable (the register gives the father as "Ed." Byrne).

### Edmund O'Neill (10 Dec 2026, late)

- Kate O'Neill's parents are confirmed by the Ancestry Catholic index of her 1868 marriage (record 9271952): Edmond O'Neil and Mary McCarthy.
- The family farmed at **Ballycarnane, Killeagh** (not "Ballycrenane, Ballymacoda", as first read). The tithe books spell it Ballycrenane, and "Mount Belle" is Mountbell, the next townland. Griffith's (printed 1853) gives "Edward O'Neill", 41a 2r 9p from John Courtney, £40. Philip, 61, had the farm in the 1901 census (NAI id 6016793), with wife Ellen and sons Michael and John.
- Children baptised at Killeagh: Philip on 8 Aug 1839 (6043067), Mary on 20 Feb 1846 (6044400), and probably James in Dec 1850 (6045055, indexed "Geo?", father "Edward"). Mary Anne married William Moane at Youghal on 25 Apr 1874 (9272564).
- Not ours: the Edmond O'Neill of Kilcraheen/Barnfield, Ightermurragh (Griffith's; the 1833 tithe hint "Kilcurriheen"). He was probably the Edmund Neile married to Mary Halloran (Ballymacoda, 1837).
- Find a Grave places Edmond (282268823) and Kate O'Neill Ahern (282268824, "1891") in The Hill Cemetery, Ballymacoda, with no photographs.
- Unproven: the other tree's birth (30 Sep 1810, Ferry, Aghada; parents Philip O'Neill and Catherine Henebry). Mary McCarthy's death (1889-1901) and Kate's baptism are not found.
- Picture added: Friar Street, Youghal, about 1900 (NLI Lawrence Collection), as `D1.0` in `pics_raw.txt`.

### The Lyndons of Gortrush (10 Dec 2026, evening)

- Margaret Lyndon's father John (Linden/Lynden) farmed 24a 3r 28p at **Gortrush**, Fiddown, from the Earl of Bessborough (Griffith's 1850, record 716931). Three other Linden holdings sat beside his: William, Charles and George. Probable death in Carrick-on-Suir district, Apr-Jun 1878, aged 64 (cide-6757992; image not read).
- Margaret's sister Mary (b. about 1845) married William Proctor at Fiddown on 19 Feb 1868. FamilySearch's transcription (QGV8-RBJK) names her father as John Lynden. Seven children; she was at Ballytobin in 1911.
- The Church of Ireland Lyndons stayed at Gortrush: John (b. about 1857), single, and his sister Ann were there in 1901 and 1911. In 1901 his married sisters Sarah Williams and Annie Keeffe and his nephew Joseph Doherty lived with him; Eliza Lyndon had married Joseph Doherty. These are probably John's younger children, but no record yet names their father.
- A separate Catholic family lived at Gortrush: William Lyndon (1819-1903) and Mary Reilly. Their son John (bapt. 1843), the Piltown customs pensioner who died in 1918, is not ours.
- Leads: Catherine Lynden (daughter of Richard) married William Norwood in 1846, and Ellen Linden married William Norwood in 1847. Ancestry suggests a Richard Lynden as John's father.
- FamilySearch is useful here: its transcriptions of pre-1864 Protestant civil marriages give the fathers' names. John signs in himself.
- On Ancestry, Mary shows as Margaret's "half-sister" because each was added to John with a separate unknown mother. Merge the two families once the mother is known.

### Kickhams and Kirkhams (10 Dec 2026, night)

- Thomas Kickham (husband of Ellen Neill) is reconnected, as **probable**, to Thomas Kickham and Mary Elliot of Kilvemnon, making him a brother of Laurence of Kilvemnon (1770-1841). Evidence: sponsors at his son John's baptism (5 May 1814, NLI Mullinahone microfilm 02488/01, page 35) were Michael Kickham and Margaret Kickham; Michael also sponsored Laurence's son Charles in 1811 (Humphrys); on 8 May 1816 the two families' sons were baptised one after the other (page 49). Martin's 1812 sponsors were John Dillon and Ellen Shea (page 25); 1816 sponsors James and Honor Neill.
- The Lancashire Kirkhams (Poulton-le-Fylde) and the invented 'Charles Kirkham Kickham' (b. 1694), Judith McDaniel and 'James Kirkham Kickham' (b. 1626) are rejected and no longer shown. Still in the Ancestry tree; ask John before deleting there.
- Oldest Kickhams (John asked about the Cromwellian origin): Thomas of Kilvemnon (d. about 1800) is the top of the shown line, unproven. Tradition: Lancashire-born Cromwellian farrier-sergeant named Kirkham (Maher 1955, Heffernan 1958, Comerford 1979, via Humphrys). Deeds index (only 3 hits; John sent the full extracts, now record captures): John Kickham, yeoman, St Johnstown, witness 1717 (15523, with the Jacobs of St Johnstown); John Kirkham, Mortlestown, witness to an earlier deed recited in a 1720 Everard-to-Jacob lease (70143); probably one man in the Jacob (Cromwellian) circle. Charles Kickham, farmer, Mullinahone, 1795 (312096; witness Rev. Patrick Fox PP). The index rows are readable with the search; the full extract pages show all parties. Laffan's Hearth Money Records 1665-67: John uploaded the PDF; the searchable PDF (original scans plus an OCR text layer) is tools/research/sources/Laffan_Tipperarys_Families_Hearth_Money_1665-67_searchable.pdf, and the plain OCR text is tools/research/sources/laffan_hearth_money_1665-67_ocr.txt (headers '=== PDF page N ===', for grep). No Kirkham/Kickham in any spelling (fuzzy match + visual check; 'Richard Knick', Drangan, is really Knick). Matthew Jacob held Knockkelly (4 hearths) with a Thomas Headin; Knockelly Castle was later James Kickham's (d. 1823). Next: Laffan's Hearth Money Records PDF (askaboutireland; WebFetch is blocked by robots, so John must open it), the two early deed images on FamilySearch, Cashel corporation records for 1672. Don't reattach the Poulton-le-Fylde pedigree without a named settler.
- FamilySearch full-text search of the deed memorial books (q.text=Kickham, years 1600s+1700s; URL .../search/full-text/results?count=100&q.text=Kickham&c.recordYear1=on&f.recordYear0=1600&f.recordYear0=1700) found: Charles Kickham of Mullinahone, BLACKSMITH, two leases from Wm Despard of Killaghy, 24 Apr 1790 (house + Clashaheany 16a); lives = Charles, 'Mary Kickham otherwise Coffee his wife', son Edward, daughters Mary and Elizabeth (vs Humphrys' Mary Clancey: unresolved). Henry Kickham of Grove, Gent., witness for the Bartons 1777/78. A 1724 'Kickham' hit is Wickham of Wicklow; 1714 'Kirkham' is Cork. Kirkham full-text search only partly checked (49 pages, mostly English).
- To strengthen the Kilvemnon link: sponsors at Mary's baptism (14 Apr 1819) and at Laurence of Kilvemnon's children's baptisms; tithe book for Mullinahone (Thomas as an occupier); Griffith's 1850.

### John Lyndon of Gortrush: pushing further back (10 Dec 2026, night; paused)

- Fiddown Church of Ireland registers before 1877 were destroyed in 1922 (RCB/NAI list: baptisms and burials from 1877, marriages from 1845). John's baptism (about 1814) and his parents' marriage are gone. Rathkieran transcripts survive in the Kilmacow vestry book (held by the Dean of Waterford), with some Fiddown entries for 1698-1723 only.
- irishgenealogy civil marriages, Carrick-on-Suir district, 1845-1900: the only Lynden/Lyndon/Linden marriages are daughters (Catherine 1846, father Richard; Ellen 1847, father Robert; Margaret 1860; Mary 1868; Sarah 1877; and a Mary Lyndon who married John Butler, 20 Feb 1882, not yet checked). No marriage for William, Charles or George Linden of Gortrush, so none names their father: they probably married before 1845.
- The Catholic Lyndons of Templeorum (William and Mary Reilly; John and Catherine McNamara) are a separate family.
- 10 Dec (night): Ossory marriage licence index on FamilySearch (full-text, collection M9VM-9DP; search q.text=Lyndon / Lynden / Lindon with &c.collectionId=on&f.collectionId=M9VM-9DP): John Lynden & Eleanor James 1834 (= our John & Ellen, probable); John Lyndon & Sarah Daniel 1838; John Lyndon & Alice Clifford 1765; John Lyndon & Mary Cosgrave 1807; Jane Lyndon & Arthur John Goffe 1816; Susanna Lyndon & Richard Egan 1827; Charles Lyndon & Maria Carroll 1832; Anne Jane Lindon & Charles Dudgeon 1836. Registry of Deeds index (wildcard L?nd?n): memorial 439963 (15 May 1811) Richard Lyndon senr & Thomas Lyndon of Gurtrush, farmers; Richard jnr, cabinet maker, Waterford, son of Thomas, marrying Aphra Taylor of Silverspring; Bessborough had earlier leased Gurtrush to the Lyndons. Memorial 62809 (1737): John Lyndon, prior occupier at Tibberaghny (Ponsonby estate). Tithe site still down.
- Later the same night (John supplied images): memorial 439963 read in full. Thomas Lyndon and Richard Lyndon senr, farmers of Gurtrush, made over their Bessborough-lease interest in c.20a of Gurtrush to Thomas's son Richard, cabinet maker of Waterford, on his intended marriage to SARAH Taylor (the index's 'Aphra' is a misreading) of Silverspring, portion £91. Catherine Lynden's 1846 marriage register: father Richard Lynden, CABINET MAKER, of Gurtrush; witness George Lynden. So John Lyndon (b. c1814) is entered as probable son of Richard and Sarah (FLYNDON1811), with Thomas as Richard's father. Memorial 62809 (1737): Tibberaghny townland (Tybroughney Castle, 210a) 'as Richard Furness and John Lyndon lately held the same'. John and family are renting Tybroughney Castle for a family event; that John Lyndon is possibly kin (unproven). Picture D2.0 = the castle (Mike Searle, geograph). FamilySearch's tithe index has no Fiddown entries; the NAI tithe site was down 10 Dec.
- 11 Dec: Ancestry now has Richard Lynden (accepted ThruLines 'potential father' from the Farr tree: b. abt 1785, d. 1864 'Dungarvan, Kilkenny', unverified) as John's father, Sarah Taylor as mother, Thomas Lyndon as Richard's father, Catherine (b. abt 1820) and William Norwood with the 1846 marriage. Searched for the Tybroughney tenancy without new finds: deeds index (the townland-index form raises a JS alert, avoid; use the main index or FamilySearch full text), FS full text (Tibrid, Tibberaghny, Furness), Phillimore Ossory wills (no Lyndons). Leads: NLI Bessborough rentals 1826-42 MS 29,791; 1831 Iverk census extracts DGS 7246482 (restricted; FamilySearch centre); 1659 census PDF at irishmanuscripts.ie (WebFetch copy stops before Kilkenny); Grantors index (Ponsonby as grantor); NAI will calendars (site down).
- 1659 census (Pender) now in the repo: tools/research/sources/census1659/ (4 PDF parts + page-by-page OCR text; see its README for county page ranges). Use it for any family's 17th-century presence: grep the text, then check the page image.
- Next steps: the tithe applotment book for Fiddown, Gortrush (NAI site was down, 10 Dec); the Ossory diocesan wills index (pre-1858) and the will calendars after 1858 for Lyndens of Gortrush; Bessborough estate rentals; the 1846 Norwood-Lynden marriage register (cima-3169585) for Richard Lynden's residence and the witnesses (Ancestry suggests Richard as John's father; Catherine was born about 1820).
- Ellen Lyndon, John's widow: still not found after 1878. The Waterford District Lunatic Asylum death of an Ellen Lynde, spinster, 61, on 21 Sep 1879 is recorded as a *possible* match. The asylum's admission register (Waterford City and County Archives or the HSE) would settle it: it gives residence, marital status and next of kin. The petty sessions index on FamilySearch has no Ellen Lyndon in 1878-79.

### Tybroughney and the Lyndons: verdict (15 Dec 2026)
- Question: can John Lyndon, who with Richard Furness "lately held" Tibrid (Tibberaghny, 210 acres) before the 1737 lease (memorial 62809), be joined to Thomas Lyndon of Gurtrush (`ILYNDONTHOMAS1811`)? **Not on present evidence.** The link stays a possibility in Thomas's biography and is not in the tree or on Ancestry. It is not rejected either: up to 1860 the deeds index has only two Lyndon families in Co. Kilkenny, both Ponsonby tenants in Iverk.
- Searched (all logged in Thomas's `searched` list): deeds index by residence "Tib", by surname Furness, by wildcard L?nd*n to 1860; the Grantors index (grantee L?nd?n; grantor Ponsonby); the NLI Bessborough papers list (starts 1826); the FamilySearch catalogue entry for the 1831 Iverk extracts (covers Tibberaghny, not Fiddown); Vicars' prerogative wills index; part of Eustace vol I; the 1664 Kilkenny hearth roll (Ida only); web.
- New facts: Briscoes of Tibraghny 1722-23 and 1763; the Furness family still farming at Corlahan in 1779 (memorial 234165); other south-east Lyndons only in Waterford city (1722) and Dungarvan (1716, 1747-78). Thomas's son Richard worked in Waterford city, so a Waterford origin is as likely as a Tybroughney one.
- Decisive next check (needs John's FamilySearch sign-in): memorial 30009, Duncannon to "Lawden", vol 45 p 456, film DGS 008088375; then memorial 32136, Duncannon to Elliott, vol 48 p 432, film 0522814.
- Practical notes for irishdeedsindex.net in Chrome: WebFetch is blocked by robots. The main search's submit button sits outside its form, so set the fields by script and click the button. Strip query-like characters from script output or the extension blocks it.

## 11 Dec 2026: Kennington family album and archive suggestions
- `album.py` builds 13 photos from John's Facebook album "Kennington family pics" into `media/album/` and adds `al-*` photo entries to `data/evidence.json`. **Run it after `evidence.py`.** Its sources were browser screenshots in /home/claude/fbalbum (not kept); the JPGs in the repo are the masters now.
- John's rules for the album: use only photos whose people are clearly named; use the original scans, not the colourised or MyHeritage-enhanced copies; everyone pictured is dead except Bobby Kennington, who gave permission. Don't name the relatives who commented. The US child photo is *not* Bobby.
- Left out: unnamed or "unknown" photos; the "Bill Carr" photos (identity disputed in the comments); the Avenue photos (Moses's children may be living); the 1970s–80s children's photos; Wicky Carr Cheshire's portrait (not in the tree yet; see William Warren Carr junior's checks).
- What the comments add is in `research_album.py`, as checks (Percy and Olivia's son "Al"; the Carrs in Wales: Albert/Tilley Quigley, Olive, Wicky Cheshire; the Avenue Joneses).
- `research_revisit.py` has "To revisit" archive suggestions for 22 direct ancestors.
- Pipeline: research.py → evidence.py → album.py → sides.py.

## 11 Dec 2026: county-only places on the map
- In `data/geo.json`, places given only as a county (e.g. "Kilkenny, Ireland", "Co Limerick", "Tipperary, Tipperary, Ireland", or a townland that couldn't be found) now carry `"level":"county"` and an `"area"` label, and sit at the county's centroid, not the county town. The map draws them as a dashed area and says "county only". They don't count towards life paths, and barely count towards a person's main place.
- Places naming only a country or state (France, USA, Ohio, Victoria…) have `"level":"country"`. They're left off the map, with a count in the legend.
- When you add a new place that is only a county, give it the same tags. Ancestry's "X, Ireland" and "X, X, Ireland" usually mean the county, not the town.
- Fixed: Ballylooby (it had fallen back to the diocese); Ballinvrana is probably Ballinvreena, Coshlea (approximate). Coolgeric (John Kickham, b. 1839) is still unlocated.

## 11 Dec 2026: Jim Kennington's notes
- `sources/jim_kennington_notes/` holds Jim Kennington's (The Avenue, Piltown) handwritten extracts from the Fiddown and Piltown Church of Ireland registers: 5 pages, rotated upright, with a full `transcript.md`. They're on person pages as captures (`jim-kennington-*` in evidence.py).
- Added to the tree in corrections.py:
  - spouses: Sarah and Robert James Cumming (1897); Mary and John Newman (1854); Lizzie and Richard Daniel (1904); Ellie and Robert Daniel (1919); Moses and Doreen 'Dodie' Jones (1949)
  - Rosanna and Henry Taylor: the 1888 marriage date
  - John and Anne Hannah Power with their eight baptised children
  - Elizabeth Esther, daughter of James and Hannah Power
  - Margaret, *probable* daughter of James and Maggie (married Robert Edward Newman in 1954)
  - several burial dates
- Not added (leads in research_revisit.py): the blacksmith branch of Ballyglassoon; unplaced infant burials at The Avenue; the 1923 and 1927 baptisms (the children could be living).

## 11 Dec 2026: living people (John's choice: names and family links only)
- `gedcom2json.redact_living()` runs after corrections. Anyone with no death or burial recorded who was born after 1926 is treated as possibly living. So is anyone with no dates whose parents were born after 1901, or whose spouse or child was born after 1926.
- For those people, every event (except one undated, town-level residence), alias, citation, note and media link is removed from the published data. Marriages involving them lose their date and place, `research.py` publishes no entry for them, and the site shows "living".
- To add a living descendant, give them a name and family links in corrections.py as normal. Their dates can go in too; the redaction removes them before publishing.
- Someone who has died but has no death date needs a dateless DEAT event (as for Rory and Jimmy), or they'll be hidden.

## 12 Dec 2026: password protection (John's request)
- The site is published from the **gh-pages** branch, not main. `tools/publish.py` rebuilds that branch from scratch with index.html, media/, robots.txt and every `data/**/*.json` encrypted (AES-256-GCM, key from the family password via PBKDF2). The page asks for the password and decrypts in the browser. "Remember on this device" keeps the key in localStorage.
- **After every change on main, republish:** `SITE_PASSWORD=<ask John> python3 tools/publish.py --push`. The password is never written into the repo.
- The main branch holds the plain data and all research files, so the repo itself should be private. Photos in media/ are not encrypted, but nothing links to them without the password.
- A local copy of main (no data/crypt.json) loads the plain JSON without asking, so the usual test commands still work.

## 12 Dec 2026: how sure is each link (John's request)
- Every child–parent link has one of three levels, shown on the tree chart by colour, line style and a symbol, and beside each parent on a person's page:
  - **Proven ✓** (dark green, solid): an original record names this parent of this child (register entry, civil record, census return giving the relationship, a deed), or the family knows it first-hand.
  - **Probable ≈** (bright green, solid): a record index or transcription names them but the original hasn't been seen, or strong indirect evidence (sponsors, land, DNA, names) points this way.
  - **Tentative ?** (orange, dotted; John chose orange because red would suggest a known wrong link): from other people's trees, record hints or tradition, or a name-and-age match only. These are the research targets.
- `tools/certainty.py` seeds the levels from the evidence (record captures in evidence.json, record links in research.json, census households, source types: "Ancestry Family Trees", Geneanet and GenealogieOnline count as other people's trees; "probable"/"possible" in the correction notes). Hand decisions go in its `OVERRIDES` table, keyed `child>parent` (or `child>*`), with the reason in plain words: the site shows it on hover.
- When a finding proves or weakens a link, add an override (or the note/record that the seed reads) and rerun certainty.py.
- First-hand family knowledge (proven, whatever the notes say) covers every descendant of Percy and Olivia (John knows them all; no records needed for the cousins), John's parents, and their parents. Percy's and Catherine Kickham's parentage is also family knowledge; their civil birth index entries are linked, and the register images are still to read.
- 12 Dec 2026 (later): John sent register images, now record captures (`ev-kennington-percy-1912-birth`, `ev-kickham-catherine-1911-birth`, `ev-mccarthy-kickham-1941-marriage`, hand-added to data/evidence.json; keep `prim` empty for records, or the page uses them as portraits). Findings are in `registers_12dec2026()` in corrections.py: Percy born at the Avenue, Piltown (aunt Ellie present); Catherine Mary Kickham born 11 Jul 1911 (11 Aug was registration); Robert G. McCarthy and Catherine married at St Mary's, Cahir, 2 Sep 1941. **Open:** the 1941 register names Robert's father as 'John McCarthy, banker', against the 1911 census (Robert, 2, with Thomas Patrick) and his 1909 birth index (Kilmallock, mother Fitzgerald). Robert's birth register image: https://www.irishgenealogy.ie/files/civil/birth_returns/births_1909/01618/1648743.pdf. Not yet applied to Ancestry.
- 12 Dec 2026 (graves): Kilfinane Old graveyard headstone LI-KLFN-0078 (Historic Graves) names John McCarthy (d. 4 Sep 1887, 61), 'her daughter Mary S. Coman' (d. 21 Oct 1892, 32), Thomas P. McCarthy (d. 9 Oct 1913) and 'his beloved wife Nora (nee Fitzgerald)' (d. 29 Mar 1945). Capture `ev-mccarthy-grave-kilfinane`; `graves_12dec2026()` in corrections.py. Mary S. Coman = probably Maria (bapt. 1857): indexes cima-2397230 (William Coman & Mary McCarthy, Kilmallock, 12 Jan 1887) and cide-3839851 (Mary Coman, Tipperary, 1892, 31). Robert's death: cide-554148 (Cashel district, 1 May 1967, 58). Applied to Ancestry the same evening: Catherine's birth (11 Jul 1911, Market Quay, transcription) and AKA Catherine Mary; Robert & Catherine's marriage (2 Sep 1941, Cahir); Robert's occupation 1941 and death-index note; Percy's birthplace (the Avenue) and transcription; John's burial (headstone); Maria's probable death (21 Oct 1892). Not added on Ancestry: William Coman as Maria's husband (wait for the register). Irishgenealogy register PDFs still can't be viewed by Claude (auto mode blocked loading a PDF renderer into the page), so John downloads them.
- 12 Dec 2026 (registers, evening): John sent four more images. Robert G. McCarthy's birth register (Kilfinane, 13 Feb 1909) names Thomas McCarthy, merchant, and Nora formerly Fitzgerald: the 1941 'John McCarthy, banker' was a slip; link proven. Robert died at 66 Main Street, Cashel (not Clonmel), bank manager. The 'Mary S. Coman' of the headstone is **Mary Teresa McCarthy** (about 1861-1892), a separate daughter of John and Kate, NOT Maria (bapt. 1857): married William Coman, merchant of Tipperary, son of Patrick, at Kilfinane chapel 12 Jan 1887; died Main Street, Tipperary, 1 Oct 1892 (stone: 21 Oct). New ids IMCCMARYTERESA1861, ICOMANWILLIAM1862, FCOMAN1887 in `graves_12dec2026()`. On Ancestry (same evening): Robert's birth and death facts carry the register transcriptions (death place now Cashel); Mary Teresa McCarthy (Ancestry person 262821483365) added as a daughter of John and Kate, with birth, death, marriage and transcriptions, and William Coman as her husband; the wrong death fact put on Maria (262820604546) was deleted with John's OK.

**Daniel (14 Dec 2026):** John Daniel of Raheen d. 14 Feb 1864 aged 82 (b. ~1782, clashes with Henry sr b. ~1775 as father; link now tentative). Wife named TENTATIVELY as Mary (d. Ballycahane, Portlaw district, 13 Aug 1864, aged 72; Ancestry 262822110209). 
**Boyle (14 Dec 2026):** ChatGPT first pass checked. Edward Boyle = Carrickshock sub-constable stays PROBABLE (Police Roll of Honour; Kilmoganny graveyard survey). Mary Boyle (m. Daniel Jaques, Fiddown 1858) is Edward's daughter (FS QGVD-BW8F), very probably Anne's sister. Wife still unknown; blocked on Kilmoganny register P.0391.01 (reported baptisms 1819-45), PSNI police record search, 1821 Fiddown census, Dec 1831 newspapers (all in TODO_later.md). To ask John: the 1858 Boyle-Jaques register image. Next line after Boyle: see the gen-5 order in the handover.

**Ancestry hint sweep (14 Dec 2026):** 1,097 hints (770 records) on 39 pages; filtered to direct ancestors (62 people with record hints). Most repeat facts already held (e.g. the 'Births and Baptisms' hints on Henry Carr and the 'Marriages' hint on Edward Boyle are their children's records). Taken: Rose's surname Deacon (1825 Ossory/Ferns licence index; site + Ancestry) and Robert Gerald McCarthy's 1926 census at Mortlestown (accepted). Second pass (same day): the Catholic-register hints on Edmund O'Neill, Eugene Byrne, Maurice Fitzgerald (b. 1804), Catherine Rice, Ellen Quaid, Margaret Mara and Mary Flyn are all their children's baptisms or marriages already held. Only leads: member-tree parents for Edmund O'Neill (Philip O'Neill and Catherine Henebry; b. 30 Sep 1810 Ferry, Aghada) and Catherine Rice (Richard Rice and Bridget Healy), both unsourced; logged as checks on their pages. Ancestry ids: O'Neill 262820606033, Byrne 262553311260, Fitzgerald 262553311972, Rice 262557481475, Quaid 262821483916, Mara 262820610814, Flyn 262822010693.

**AncestryDNA (15 Dec 2026):** Origins re-processed with SideView (12 regions): Leinster 44%, Munster 25%, East Midlands & Yorkshire 6%, Connacht 6%, West Midlands 4%, Cornwall 3%, N Wales & NW England 3%, Ulster 3%, S Wales 2%, Scottish Lowlands 2%, Brittany 1%, Devon & Somerset 1%. 'By parent' split now available (11% of DNA not linked to a grandparent). Ancestry does not say which parent is which. Parent 1 (50%): Leinster 24, Munster 3, Connacht 1, Ulster 2, plus about 20 of British regions (E Midlands 6, Cornwall 3, N Wales/NW England 3, W Midlands 2, S Wales 2, Scotland 2, Brittany 1, Devon 1). Parent 2 (50%): Munster 22, Leinster 20, Connacht 5, W Midlands 2, Ulster 1, no other British regions. Reading: Parent 1 = mother (Kennington/Carr, Kilkenny and Laois, Church of Ireland, English-planter names), Parent 2 = father (Limerick/Cork/Tipperary), which agrees with the sides.py split. The Munster:Leinster balance on the father's side (22:20) is weaker than the tree predicts and is probably regional-cluster overlap (East Tipperary, Limerick/Cork borders); the Connacht 5% on his side is unexplained. Weak regional signal only, not proof of any link. Grandparent boxes are unlabelled: Parent 2's two look alike (Leinster 10/9, Munster 10/11, Connacht 3/3). ThruLines examined 15 Dec 2026 (next section). No match names recorded.

**ThruLines check (15 Dec 2026):** all 36 "potential ancestors" listed and the first batch checked. They sit in two rows: 13 at 4x great-grandparent level and 23 at 5x great. How to read them: a potential ancestor is only worth anything when DNA matches descend through a child OTHER than John's own ancestor. Where the only path ThruLines can draw runs through John's own line, the suggestion is one member's tree and nothing more. Match counts and shared cM are recorded; no match names.

- 4x great: Michael O'Brien and Johanna "Mammy Jug" Purcell (for Mary Frazer); Thomas Fitzgerald and Ellen Drake (for Maurice Fitzgerald b. 1804); Patrick Byrne and Catherine Hughes (Kelly) (hung on Bridget Callaghan); Richard "ho Healy" Rice and Bridget Healy (for Catherine Rice); Philip O'Neill and Catherine Henebry O'Neill (for Edmund O'Neill); John McCarthy and Mary O'Connor (for Mary McCarthy); Alice (Deacon) Daniel (for John Daniel).
- 5x great: James O'Brien Sr and Mary Healy Kelly; William Purcell and Ellen Clancy; Thomas B Gubbins and "Annsville Mother"; Thomas (Thomae) Madden and Maria "Mary Ann" Gallerger; Patt Byrne and Ann Egans; Robert Rice (Vey) and Margaret Tierney; Edmond O'Neill and Mary Halloran; "Linking Jniberry"; Daniel McCarthy and Mary (unknown maiden name) McCarthy; Michael Connor and Ellen Hyde; Richard (Robert) Gamble and Jane Cronyn; James Daniel; John Deacon. Each hangs off a 4x great suggestion, so a 4x great that fails takes its parents with it.

All 36 checked (the notes and the searches are on each person's page). Nothing here is strong enough to go on the tree, so nothing was added on Ancestry.

Leads worth work, best first:
- **The Daniels.** The best DNA in the whole set, and it is not the suggestion itself. ThruLines offers Alice (Deacon) Daniel, 1778-1873, as the mother of John Daniel of Raheen, which is impossible, since he was born about 1782; she is the Alice the elder Henry's page already warns is a muddle of Eliza Deacon. But the same page brings in **Patrick Daniel, 1810-1894**, with three matches of 9, 23 and 26 centimorgans descending through two of his children. That is independent of the nine matches already recorded through Henry Daniel junior, and it points to a third man in the Raheenarran generation. His death in 1894 and his children's marriages should be in the Carrick-on-Suir or Callan civil registers.
- **Philip O'Neill and Catherine Henebry** (parents of Edmund O'Neill): still a lead, the best of the Cork set. Five matches, 10 to 18 cM, through two putative sisters of Edmund (a Terry line and an O'Connell line), so two sibling lines rather than one. No register can test the claimed birth of 30 Sep 1810 at Ferry, Aghada: NLI Aghada baptisms begin 1 Jan 1815 and Killeagh baptisms 29 Mar 1829. The tree behind it also carries a placeholder called "Linking Jniberry" as Catherine's father, which is a reason to lean on the Killeagh register instead.
- **John McCarthy (1790-1847) and Mary O'Connor** (parents of Mary McCarthy, Edmund O'Neill's wife): one match of 29 cM, the largest single figure in the set, through a putative sister who married a Curtin. One match, and McCarthy is the commonest surname in Cork, so it is a lead; but it is the only lead her parents have.
- **Richard Gamble (1744-1797) and Jane Cronyn** (parents of George Gamble): one match of 13 cM through a putative brother, Dr T C Gamble (1788-1872). Slight, but the path runs through another child, and a doctor leaves records.
- **Richard Rice and Bridget Healy** (parents of Catherine Rice): one match of 12 cM through a putative sister. Callan registers begin 27 Jan 1821, so her baptism about 1806 cannot survive.
- **Patrick Byrne (1783-1870)**: hung on Bridget Callaghan, which cannot be right, because a daughter of his would have been a Byrne and Bridget was one only by marriage. Turned round, he is a fair candidate for the father of her husband Eugene Byrne, and that line has had no parent lead at all. No DNA behind it either way.

Rejected:
- **Michael O'Brien and Johanna Purcell** (for Mary Frazer): eleven and nine years older than her, and a daughter of theirs would not be a Frazer.
- **Thomas Fitzgerald and Ellen Drake** (for Maurice Fitzgerald b. 1804): aged 15 and 11 at his birth, and no match descends through any other child.
- **Thomas Madden and Maria Gallerger** (for Margaret Madden): he is dated 1777-1800, so eight years old at her birth and dead before the sister they give her was born.
- **Alice (Deacon) Daniel** (for John Daniel): four years old at his birth.

The 5x great row needs no separate verdict. Each of the 23 hangs off a 4x great suggestion, so the ones above a rejected suggestion fall with it (the O'Brien, Purcell, Byrne and Deacon parents), and the ones above a lead cannot be firmer than the lead (the Rice, O'Neill and McCarthy parents). Only four stood on a person already in the tree: the Gamble pair (a real lead, above), the Gubbins pair and the Madden pair (both resting on the same single 9 cM match, routed through one woman who is given two different mothers, so it supports neither), and James Daniel 1750-1805 for the elder Henry, which is the unsourced tree claim already recorded on his page.

How this set reads overall: ThruLines is reproducing a handful of member trees, several of them careless with women's surnames (Bridget Callaghan, "Hughes (Kelly)", "Alice Deacon") and with generations. Where it earns its keep is in naming people who are not in the tree at all and then showing matches that descend from them, which it does in exactly two places: Patrick Daniel, and the two O'Neill sisters.

**Saved for later:** `tools/research/TODO_later.md` lists the in-person archive work (for a trip to Ireland) and the websites that were down and need rechecking across all entries. Add to it rather than repeating dead ends.

## The 3x great-grandparent row (generation 5), from 12 Dec 2026
John's current target. Work is kept in `tools/research/research_gen5.py`: biographies, records, checks and a **"searched" log** per person (date, where, what, result; shown on the site as "Searches already made"). Log every search, including the ones that find nothing.
- **Placeholders**: empty places in the row get an "Unknown (Surname)" person (ids `IUNK_*`, `PLACEHOLDERS` in corrections.py, flag `placeholder: true`): dashed on the tree, no certainty symbol, a page for notes. When the person is found, replace the placeholder with a real id (move the family's wife/husb), and carry its research entry across. Placeholders are site-only, not added to Ancestry.
- Row status (Ahnentafel numbers from John = 1):
  - 32/33 Patrick McCarthy and Mary Frazer: probable (index).
  - 34/35 **John Dillon and Ellen Quaid of Kilfinane: probable, found 12 Dec 2026** (on Ancestry: John 262821483902, Ellen 262821483916, children Ellen 262821483973, John 262821483987, Patrick 262821483994; Kate has the 1836 baptism fact marked PROBABLE) (Kilfinane baptisms 1834-40; Kate = Catherine bapt. 18 Mar 1836). Next: Kate's death register (candidates on her page), Griffith's, Maria Dillon (m. 1854).
  - 36/37 Maurice Fitzgerald and Mary Teresa Gubbins; 38/39 Eugene Byrne and Bridget Callaghan: probable.
  - 40/41 Laurence Kickham and Catherine Rice: proven. 42/43 Michael Walsh and Margaret Mara: probable.
  - 44 Michael Ahern (farmer): proven; 45 Mary Flyn (id `IUNK_AHERN_M`, kept), named TENTATIVELY on 14 Dec 2026 at John's request from the Killeagh baptism of 9 Nov 1836 (`flyn_14dec2026()`); Bally Kitty 1831 noted for the father. Worked hard on 12 Dec 2026 and NOT settled; 15 searches logged on the placeholder page. Three candidate families: (a) Killeagh, Michael Ahern and Mary Flyn (son Michael bapt. 9 Nov 1836, Ancestry record 6042531; best age fit, but no Michael Ahern held land in Killeagh in Griffith's); (b) Monatrea, Kinsalebeg, Co. Waterford: Michael Ahern, boat builder, widower, d. 6 Aug 1867 aged 86 (informant Mary Ahern), with Andrew Hearne at Monatray East in Griffith's 1851; strong trade match but the marriage registers say 'farmer'; Clashmore register has only Maurice 1834 (Michael and Catherine Roche); (c) the Ahern farmers of Ring/Ballykinealy, Ballymacoda (no baptism found). Ruled out: Killeagh 1833 (Michael and Mary Long), probably the bachelor farmer d. Ballydahin 1866 aged 32; Aghada 1836 (father Patrick). Michael's own death: 2 Jan 1914, Market Place, Youghal, aged 77 (`ahern_12dec2026()` in corrections.py; also on Ancestry).
  - 46/47 Edmund O'Neill and Mary McCarthy: probable.
  - 48/49 = 52/53 Moses Kennington and Rose (surname unknown): cousin marriage, same couple twice.
  - 50/51 Richard and Catherine Gamble: probable. **15 Dec 2026:** his parents George Gamble and Anne Power, and her father Robert Acheson, moved from tentative to probable on his own bible entry of 1889; seven more children found; five generations added above George as tentative. See below. 54/55 John Lyndon and Ellen (probably James): proven/probable.
  - 56 Henry Carr sr: proven; 57 placeholder `IUNK_CARR_M`. 58 William Warren: proven; 59 placeholder `IUNK_WARREN_M`. **14 Dec 2026:** William held Curraghacronacon (131a, de Vesci) and Stewartsgrove (93a, printed 'William Waring') in 1842 and 1850; attached TENTATIVELY to John Warren of Lisbigny and Elizabeth Power (ids `IWARRENJOHN_LIS`, `IPOWERELIZ_LIS`; grandfather `IWARRENTHOMAS_LIS`; brother `IWARRENJOHNRALPH`) from Rev. Thomas Warren's *Warren Family* (1902), pp. 315-316 (FamilySearch Books item 104809, images 330-331; the archive.org and seekingmyroots copies don't open). Conflict: the book says William of Lisbigny died unmarried. `warren_14dec2026()` in corrections.py (applied to tree.json directly, as the GEDCOM wasn't attached). Candidate for 59 ruled out: Catherine Warren d. 1879 aged 82 was a farmer's widow at Derreen (Catholic Warrens of Aghmacart); William Warren d. 1887 aged 60 at Ballyboodan was a bachelor, sister Catherine Ryan (register images from John, now captures). On Ancestry (14 Dec 2026): William Warren 262820583710 (1842 residence and two 1850 property facts with transcriptions), father John Warren 262822057734 (residence and burial facts carrying the book text and the TENTATIVE note), mother Elizabeth Power 262822057761 (AKA Elizabeth Le Poer), Thomas Warren 262822057862 (residence, PROBABLE), John Ralph Warren 262822057889 (1844 property, d. 1862 Dublin). Mary Warren (262820583623) has 4 unreviewed hints.
  - 60 John Daniel: proven; 61 placeholder `IUNK_DANIEL_M`. 62 Edward Boyle: proven; 63 placeholder `IUNK_BOYLE_M`.
- Ancestry's Catholic parish register images (collection 61039) display in Claude in Chrome and can be zoomed and captured; search URL pattern: /search/collections/61039/?name=Given_Surname&name_x=1_1&event=_kilfinane-limerick-ireland_&eventx=1 (name_x=_1 = exact surname). FamilySearch search shows nothing unless John is signed in.

## 12 Dec 2026: Kilfinane Coshlea Historical Society, Mortlestown 1911 (ouririshheritage.org)
- John asked for the society's pages to be used (no copyright issue). Houses 2 (Thomas Patrick McCarthy) and 3 (William Fitzgerald) added: 21 images as `ev-oih-*` captures/photos (taken with Chrome screenshots, since the workspace can't reach the site), facts in `ourirish_12dec2026()` (corrections.py) and biographies in `tools/research/research_mortlestown.py` (runs after research_gen5.py).
- New people: Patrick Joseph McCarthy (Thomas's elder brother, emigrated 1888; probable), Ina Frost, David Barry, Mary Anne Reardon, Dr Maurice M. Fitzgerald (1881-1940), Mary Teresa (Maria) Roche, Ellen (Eily) and Margaret M. Fitzgerald.
- Houses 7 and 8 are other McCarthys (Daniel; Jeremiah and John 'of The Boreen'), no known link: noted on Thomas Patrick's page, not added.
- Leads: the 'Catherine M[?]' informant at Robert's 1909 birth may be a Frost (Jack married Ina Frost, 1926). Kate Dillon is 'Mary Katherine Dillon' in the society's account.
- ON ANCESTRY (12 Dec 2026), each fact noting the society as its source:
  - New people: Patrick Joseph McCarthy 262821485175 (son of John and Kate; emigration 1888, US); David Barry 262821485352 (spouse of Kathleen); Ina Frost 262821485401 (spouse of Jack, attached to his Sep 1926 marriage); Mary Anne Reardon 262821485448 (spouse of William Fitzgerald 262553312187, death 22 Feb 1922); their children Maurice M. 262821485471, Mary Teresa (Maria) 262821485475, Ellen (Eily) 262821485482, Margaret M. 262821485487.
  - Facts: John McCarthy occupation; Kate AKA Mary Katherine Dillon; Thomas Patrick occupation, 1911 residence (Sycamore Lodge), burial, probate, marriage date now 5 Feb 1896; Norah, Kathleen, Jack, Patrick, Robert and Sr Brendan burials; Jack, Patrick, Tom, Sr Brendan and David Barry occupations; Sr Brendan AKA; William's 1911 residence; Maria AKA Mary T. Roche and death note; Dr Maurice occupation, burial, AKA; Eily burial.
  - Kathleen's death and Jack's death were already there (Jack's is at Phoenix Park, where St Mary's Hospital is), so they were left as they were.
  - Patrick McCarthy (1907-97) is 262552337660 on Ancestry; the site's id I262553183440 is a duplicate that no longer exists there.
- Ancestry working notes (learned 12 Dec 2026): a place typed by script into the add-fact dialog is NOT saved. Add the fact, then open its Edit dialog, focus the location box and type the place with real keystrokes, click away from the suggestion list and Save. The 'Also Known As' form has a single 'Enter a description' box that also needs real typing. Its add dialog is position:fixed, so look for visible elements with getClientRects, not offsetParent.

## 15 Dec 2026: the Gambles of Cullinagh and the Achesons of Comeragh

John's word on the earlier line was that it had bottomed out, and that the Gambles and Achesons were next. They were one of the two blocks the gen-5 row still listed as not done, with nine "to revisit" notes and not a single search logged against any of them.

**The find.** It was already in the tree. Richard Gamble's Ancestry gallery holds two images called "Transcribed From Cullinagh Cottage Bible in 1936 Plus Notes", shared by another member in 2019 and never read. They are Richard Gamble's own entries in the family bible, written on 1 May and in November 1889 and again after Catherine died in 1896, copied out at Cullinagh Cottage in 1936. He names his parents, his wife's father, all twelve of his children with their birth dates, the land he held and bought, and the male line back six generations to Thomas Gamble, who leased Cullinagh from John Otterington in 1695. The whole of the work below comes out of it.

**Treated as probable, not proven**, because the bible itself has not been found: what survives is a 1936 transcription of entries written in 1889.

**What changed**
- Seven children added to Richard and Catherine: Ann (1838), George (1839-1912), Robert (1841-1882, a merchant tailor in Dublin, buried at Mount Jerome), Thomas (1844-1923), Susan (1847-1927), Maria (1850-1851) and Catherine Elizabeth (1860-1945), twin of the Richard already in the tree. The family goes from five children to twelve.
- Jane Gamble's birth corrected from 13 January 1845 to **19 May 1845**: the bible gives it, and her 1884 death entry gives her age as 38, which only fits May. Richard junior corrected from "about 1861" to **19 July 1860**, with his 1946 death age agreeing.
- Two marriages found in the civil indexes: Sarah to Joseph Thompson, 25 Jul 1863, and Susan to Edward Johnston, 7 Jan 1874. Susan is the "Grandmother Johnston" pencilled on the transcription, which is how the bible came down to the family that shared it.
- **George Gamble and Anne Power** (Richard's parents) and **Robert Acheson** (Catherine's father) moved from tentative to probable. Sarah Gaines is probable by inference only: the bible names the father alone.
- Five generations added above George, all tentative: Richard (the ThruLines Richard of 1744-1797), Richard, Thomas, Richard, and Thomas of Cullinagh with the 1695 lease, plus Thomas's second son William. Ids `IGAMBLERICHARD1744`, `IGAMBLERICHARD_C2`, `IGAMBLETHOMAS_C3`, `IGAMBLERICHARD_C4`, `IGAMBLETHOMAS_1695`, `IGAMBLEWILLIAM_C`.
- Independent check on the pedigree: the Landed Estates database (NUI Galway, estate 3429) says "the 1695 original lease was between John Otterington and Thomas Gamble", and records a Stephen Gamble selling his interest in 1855 and 1864, which is the branch the bible describes. The statement is also internally consistent, in that the "great great grandfather Thomas" who divided the land is the Thomas four steps up.

**DNA, checked again rather than taken on trust**
- George Gamble: the 13 cM match runs through Dr T C Gamble (1788-1872) and his son and grandson, exactly as the ThruLines review recorded on the same day. It agrees with the bible on the father's forename, which the trees behind ThruLines were built without.
- Robert Acheson: matches descend from **five of his children besides Catherine** (Anne, Elizabeth, Mary, Sarah, Susan). One caution recorded on his page: the line through Mary runs on through a Gamble-Kennington marriage, so those matches may be Kennington rather than Acheson.
- John Acheson (1750-1827): all 24 matches run down through Robert, so they test nothing above him. **Robert's own parents stay tentative**, with no record and no DNA.

**Still open:** Robert Acheson to John Acheson and Mary Rainsberry; the pedigree above George; a John Acheson who died in Kilmacthomas in 1894 aged 60, against the 1893 death aged 65 in the tree; and Richard Gamble's 1907 will-calendar page, which Ancestry indexes but does not reproduce.

**Searching lesson (costly):** irishgenealogy.ie's `location=` is the **registration district, not the county**. Kilrossanty, Briska and Comeragh are in **Kilmacthomas**, so an Acheson search under "Waterford" returns nothing at all and reads like a dead end. Cullinagh and Kilmeaden are in Waterford district.

**Environment, 15 Dec 2026:** this workspace cannot reach irishgenealogy.ie by curl (the proxy refuses the host), so register PDFs cannot be downloaded or converted here; WebFetch reaches its search and view pages fine. titheapplotmentbooks.nationalarchives.ie was still unreachable. Ancestry person pages have no `/sources` path: the sources are on `/facts`.

**Two pre-existing syntax errors fixed** so that the rebuild would run at all: an unescaped pair of quotes round "John McCarthy, banker" in `research_piltown.py` and a doubled quote in `research_ancestors.py`. Both were on main and both stopped `research.py` dead. Worth running the pipeline before pushing.
