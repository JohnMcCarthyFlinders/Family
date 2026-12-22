# How to read the record sites (kept from the handover of 21 Dec 2026)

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

## Added 22-23 Dec 2026
- **The cloud browser (mcp__remote-browser) shows PDFs well**, including plain irishgenealogy.ie PDF files (no script needed, signed out): navigate, press Control+Backslash to fit the page, screenshot. Pictures land in `/tmp/claude-tool-results/`. Try this before the pdf.js helper above.
- irishgenealogy.ie's church record search has a human check: only try it after John's yes on the card. Plain PDF files do not.
- **Ancestry helpers** sit in localStorage on ancestry.com.au in John's Chrome (use with `eval(localStorage.__XX)`): `__AC` (`await AC('Son')` opens the add form on a facts page), `__ADD` (`await FILL({fname,lname,bdate,bplace,ddate})` saves; `REL()` lists relatives with ids), `__QE`/`__SET` (quick edit; `~` = only if empty), `__UP` (`UPB()` opens gallery upload, `DN()` presses Done), `__CK`, `__SR`. Gallery: page `/person/{id}/gallery`, UPB, `find` "hidden file-input", file_upload from `/home/claude/up`, wait, DN, reload.
- **FamilySearch full text** (when signed in): `https://www.familysearch.org/en/search/full-text/results?count=20&q.text=%2BKennington` plus `&f.recordPlace1=9%2CIreland&f.recordYear0=1700`; helpers `__RS`, `__LK`, `__TX`. If it says it could not complete the search, reload.
- archive.org books: `fetch('/stream/ID/ID_djvu.txt')` from a tab on archive.org gives the whole text to search.
- irishnewsarchive.com links are explained in `newspapers_log.md`.
- After a Chrome tab changes site, navigate on its own first, then batch. Batches over about 45 seconds time out. Tool output strings are cut at 1,000 characters.
