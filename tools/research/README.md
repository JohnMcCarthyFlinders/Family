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
python3 /home/claude/scripts/evidence.py .      # reuses media/evidence/*.jpg when the raw captures are absent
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

Still open:
- The mothers of Anne Boyle and James Daniel.
- The godparents of the Kickham children (1867-80), which might name Walsh or Mara relatives and so prove Mary Walsh's parents.
