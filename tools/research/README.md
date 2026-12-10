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
python3 tools/sides.py                          # paternal / maternal side files
```

Commit as John McCarthy (`git -c user.name="John McCarthy" ...`) and push; GitHub Pages serves the site.

## Where things go

- New facts, people and families from records: `tools/corrections.py`, in the "Findings from Ancestry record hints" section. Use the `ev`, `addp`, `addfam`, `addev` and `note` helpers, and guard each block so it runs once.
- Biographies, record links and open questions: append to `research_mysteries.py`. Use `addk(pid, bio, records, checks, refs)` for new people, and edit `R[pid]` for existing ones.
- Pictures for people: the `ASSIGN` table in `research_pics.py`.

## Working rules agreed with John

- Mark anything not proven as "probable" in both places, and say what would prove it.
- Apply each finding to the Ancestry tree (tree 195534832, ancestry.com.au) and to this site.
- Never sign in or enter passwords for him. Don't bypass CAPTCHAs or bot checks. Work on Ancestry at human pace; no bulk scraping. Don't publish DNA match names.
- irishgenealogy.ie register PDFs and Ancestry register images don't render for Claude, so John reads them and sends the transcription.
- The section 61 declaration on irishgenealogy.ie is approved in the name John McCarthy.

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

Not done: Gamble/Acheson, early Kilfinane McCarthys, 20th-century relatives (van Hengel, Tom McCarthy in New York).

Browser notes: irishgenealogy.ie search and view pages work in John's Chrome (`/search/?church-or-civil=civil&...`); its register PDFs are CCITT-fax images that neither the Chrome viewer nor screenshots show, so John still reads them. The NAI census search takes hash parameters, e.g. `#census_year=1901&townland__icontains=Mortlestown&county=Limerick&limit=100`.

Still open:
- The senior Maurice Fitzgerald of Mortlestown in 1852 (a Maurice Fitzgerald died in the Kilmallock district in 1872 aged 80).
- The mothers of Anne Boyle and James Daniel.
- The godparents of the Kickham children (1867-80), which might name Walsh or Mara relatives and so prove Mary Walsh's parents.

Applied to Ancestry (10 Dec, after John's register screenshots): Hannah Byrne now has spouse Timothy Barry and son David Barry (b. 23 Aug 1866, Ballylegan, Kilworth). Edmund O'Neill now has his death (7 Aug 1889, Ballycrenane, Ballymacoda; register details in the description), wife Mary McCarthy (from Philip's baptism; Kate kept as their child) and son Philip O'Neill. The "Potential father/mother" DNA suggestions on Edmund were not accepted. Ellen Drake (Dalton Family Tree, Clonakilty) rejected as a mother suggestion: John to click "No". Kate's 1845 baptism stays probable (the register gives the father as "Ed." Byrne).
