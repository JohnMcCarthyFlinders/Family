# Handover: next chat (Family Tree)

Repo: `JohnMcCarthyFlinders/Family`, cloned at `/home/claude/family` (add it with `add_repo` if the clone is missing). Ancestry tree: "McCarthy Family Tree", id 195534832, ancestry.com.au.

Read `tools/research/README.md` first (pipeline, John's rules, row tracker, Ancestry notes), then `census_log.md` (the long narrative log, and the source techniques below in full), `HANDOVER_gen5_Carr.md` (workflow and site tips that still apply) and `TODO_later.md` (Ireland-trip archive work).

## Two things need John, before anything else

**1. Ancestry is well behind the site.** John's instruction: *"We will carry on with updating the 1901 and 1911 until we've covered everything then you will be asked to update ancestry but don't do that for now."* That moment has arrived and passed — the census work finished, and three register-reading sessions have run since. The site now holds a large body of people, events, notes and record images that are not on Ancestry. The standing rule is that the two must carry the same entries, so **ask John whether to start the Ancestry catch-up** early in the next chat. It is a big job; scope it with him rather than beginning unprompted.

**2. The publish workflow has not yet had a successful run.** See "Publishing" below.

## Standing rules (John's, unchanged)
- Commit as John McCarthy: `git -c user.name="John McCarthy" -c user.email="john.mccarthy@flinders.edu.au"`. `git pull --rebase` before pushing to main (`git -c push.negotiate=true push -q origin HEAD:main`). The "repository moved" remote message is harmless.
- **Do not publish the live site.** John runs it himself with the family password, so the online site only updates when he chooses.
- Never sign in or type passwords; no CAPTCHA workarounds; Ancestry at human pace; ask before deleting on Ancestry.
- The site and Ancestry must carry the same entries. Anything added to one goes to the other.
- **Add record images to the relevant site entries** (`data/evidence.json`, `media/evidence/` plus `thumb/`) — not just to a research folder. Crop to the row with enough margin to catch text running past the entry.
- Three certainty levels: proven (dark green), probable (bright green), tentative (orange). Log every search in each person's `searched` list so nothing is repeated.
- Give John URLs plus specific details whenever he must check a record himself. He has no RootsIreland login, and the NAI wills calendar and the Abbeyleix CoI register are not available to him.
- Do not publish or record DNA match names. Treat DNA ethnicity as a weak regional signal, never proof of a link.
- Save in-person archive work for his possible Ireland trip in `TODO_later.md`.

## Reading register images yourself — this is the big one
Chrome's own viewer shows irishgenealogy.ie's CCITT PDFs blank. **pdf.js renders them perfectly.** This changed the pace of the work completely: four to six records can be read in a session instead of being handed to John as links.

Load the helper into a tab already on irishgenealogy.ie (same origin matters), then screenshot and `zoom` on the row:

```js
window.PDFSHOW=async(path,scale)=>{
 if(!window.pdfjsLib){await new Promise((res,rej)=>{const s=document.createElement('script');
   s.src='https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.min.js';s.onload=res;s.onerror=rej;document.head.appendChild(s)});
  window.pdfjsLib.GlobalWorkerOptions.workerSrc='https://cdn.jsdelivr.net/npm/pdfjs-dist@3.11.174/build/pdf.worker.min.js';}
 const buf=await (await fetch(path,{credentials:'include'})).arrayBuffer();
 const pdf=await pdfjsLib.getDocument({data:buf}).promise;
 const pg=await pdf.getPage(1); const vp=pg.getViewport({scale:scale||2});
 const c=document.createElement('canvas'); c.width=vp.width; c.height=vp.height; c.id='reg';
 await pg.render({canvasContext:c.getContext('2d'),viewport:vp}).promise;
 const old=document.getElementById('reg'); if(old) old.remove();
 document.body.insertBefore(c,document.body.firstChild);
 c.style.width='100vw'; c.style.height='auto';
 [...document.body.children].forEach(el=>{if(el!==c) el.style.display='none'});
 window.scrollTo(0,0); return [pdf.numPages,c.width,c.height]};
```

**Injecting that script is blocked by the auto-mode classifier.** It fired once as "[Undermining Oversight]". Do not work around it: stop, explain what the script does and why, and ask John. He has approved it before and will recognise the request. Screenshot at `scale: 0.6` to find the row, then `zoom` at full resolution to read it.

## Searching irishgenealogy.ie — the traps
- **There is no GET pagination.** A search returns ten results however many exist, and `page=`, `offset=`, `limit=` and friends are all ignored. **Sweep one year at a time**, which keeps almost every query under ten. This is what finally found Richard Daniel junior's birth after a wider search had hidden it.
- Search URL: `/search/?church-or-civil=civil&lastname=X&firstname=Y&event-birth=1&yearStart=&yearEnd=&location=&exact-matches-only=1`. Swap `event-birth` for `event-marriage` or `event-death`. `location=` takes a registration district.
- **A record can carry more than one image.** Always collect every `/files/civil/...pdf` link on the view page; taking only the first produced a wrong URL that John caught.
- A bare directory URL returns 403. Only full file paths work; there is no index page.
- Cross-referencing two searches is powerful: Richard Daniel's and Margaret Leader's marriage lists shared exactly one record id, which was the marriage.
- The index's "SR District" is the **union**, not the registrar's district. The registrar's district appears only on the image, and the certificate at the foot of a death page names it. This is what ruled out the wrong Kate McCarthy.

## NAI census API (the workspace is blocked from it; use Chrome, on a tab already on nationalarchives.ie)
- 1901/1911: `https://api-census.nationalarchives.ie/census/query?<filters>&limit=100&offset=<n>`. Filters: `surname__icontains`, `firstname__icontains`, `townland__icontains`, `ded__icontains`, `county`, `census_year`, `age__gte`, `age__lte`, `birthplace__icontains`, `relation_to_head__icontains`, `image_group`. **`image_group` returns the whole household.** No 1,000-row cap, unlike the CSV export.
- 1926 is a **separate database**: `https://c26-api.nationalarchives.ie/api/census/query_c26a?<filters>`, with different field names (`first_name`, `updated_age`, `updated_sex`, `updated_marriage`, `updated_religion`, `relationship_to_head`, `years_married`, `children_born_alive`, `children_living`, `birthplace_county`, `categorised_personal_occupation`, `irish_or_english`, `aform_name`). The 1926 transcription is rougher — years-married and children columns are often garbled.
- Match surnames with a normalising function and a strict prefix/length test. A loose "Carr" search matched Carroll and Carrigan. Filter by county and age range server-side or the query times out.

## State of the tree
- Site counts: **proven 177, probable 125, tentative 374**. 463 people, 132 families, 158 evidence records.
- `data/tree.json` is built from a GEDCOM plus `tools/corrections.py`. **The GEDCOM is not in the workspace**, so each new correction function is also applied directly to `data/tree.json` by a small script that calls the function, merges `C.NOTES` into `d['notes']`, appends `C.LOG` to `d['corrections']` and re-dumps with `indent=1`. Keep that indent — `separators=(',',':')` once destroyed the diffs.
- Each correction is a guarded run-once function (early `return` if a sentinel id exists), registered in `apply()`.
- Regenerate after data changes: `python3 tools/certainty.py`, `python3 tools/sides.py`. Hand decisions go in `certainty.py`'s `OVERRIDES`, keyed `"child>parent"` or `"child>*"`.

### Recently settled
- **The Dowling Daniels gained a generation.** Richard Daniel junior born 22 Jul 1875 at Dowling; his parents Richard Daniel and Margaret **Leader** married 8 Jan 1872 at the Church of Fiddown; Richard senior proven a son of **Patrick Daniel** of Dowling, who died there 19 Dec 1894 aged 84, his granddaughter Margaret (aged twelve) informant. Margaret Leader's father was **John Nicholas Leader, a doctor**.
- **Michael Daniel of Raheenarran** proven a son of **Henry** Daniel, from his 1860 marriage to Sarah Richardson (widow, daughter of James Clayton). All three Raheenarran brothers are now proven Henry's; the old idea that they were James Daniel's (1824–1893) is dead. A witness was **Ralph Deacon**.
- **Kate Dillon** died 10 Apr 1920 at Kilfinane, aged 83, a widowed shopkeeper. Her age of 55 in the 1901 census is simply wrong.
- **James "The Ripper" Kennington's** birth confirmed from the original (20 Mar 1873, Avenue, son of Moses Kennington and Jane Gamble).
- Earlier: William Prior Daniel and George Daniel's marriages; the Raheenarran Daniels register in **Callan**, not Carrick-on-Suir; full 1901/1911/1926 census sweeps across collateral lines.

### Open leads, roughly in order
1. **John Nicholas Leader, doctor** — Margaret's father. Medical registers, Griffith's Valuation, Fiddown vestry books. A doctor's daughter marrying a Dowling farmer cuts across the social grain here.
2. **Patrick Daniel's wife**, dead before Dec 1894, unidentified. His marriage predates civil registration (he was born about 1810), so Fiddown parish registers are the route.
3. **Rebecca, Charlotte and Margaret Daniel's births** — none appears under Daniel at Carrick-on-Suir in a year-by-year sweep. Try other spellings or neighbouring districts.
4. **Sarah Richardson's first marriage**, and whether she and Michael had children.
5. **Killeagh parish registers** (NLI): the O'Neill marriage, years 1822–36 and 1840–45; Edmund O'Neill's and Catherine Rice's baptisms. *This is the one item carried over unstarted from the previous handover.*
6. Ann Lyndon's death; the Gubbins and both Carr brothers, missing from all three censuses.
7. Long-standing blocked mothers: Carr (Abbeyleix CoI register), Warren, Boyle.
8. Y-DNA and GEDmatch remain John's decision, not started.

## Publishing (new, and not yet proven working)
John has nothing on his own machine — no repo, no Git, no Python. So publishing now runs on GitHub: **Actions → Publish family site → Run workflow**. He has stored the family password as the `SITE_PASSWORD` repository secret.

- `.github/workflows/publish.yml` — manual trigger only, checks out `main`, never writes to `main`, force-pushes `gh-pages` only. `gh-pages` holds nothing that is not regenerated, so a bad run is fixed by running it again.
- `.github/scripts/preflight.py` — refuses to publish if any data file is invalid JSON, if the tree has collapsed, if an `evidence.json` image is missing from the repo, or if the site is much smaller than the live one (overridable by a tick-box). All four were tested against deliberately broken data.
- **Run #1 failed**, at the push step only: `publish.py` builds the site as a fresh repo in a scratch folder with no credentials. Fixed by adding a step that sets `url.insteadOf` with `GITHUB_TOKEN`. **That fix has not yet been exercised** — ask John whether his re-run succeeded, and read the log with `gh run view <id> --log-failed` if not.
- `publish.py` warned that the family password is **under 12 characters**. The encrypted files are public, so guesses can be tested offline at speed. Raised with John once; his call, do not nag.

## Practical notes
- Claude in Chrome: new tab each session, load the tools in one ToolSearch call, close tabs when done.
- The workspace is blocked from irishgenealogy.ie and nationalarchives.ie (proxy 403). All record access goes through Chrome.
- Base64 image exfiltration and raw HTML dumps are blocked by the tool output filter. Parse the DOM into compact arrays instead. Browser screenshots land in `/tmp/claude-tool-results/.../` and **are readable from Bash**, which is how evidence crops get built.
- Check `tools/corrections.py` and `tools/certainty.py` with `ast.parse` after each edit.
- Two of my own conclusions were wrong this session and had to be undone. Both came from reasoning about who ought to fit rather than from a record. Read the image before attaching a parent.
