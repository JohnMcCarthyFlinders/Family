# Handover: next chat (written 23 Dec 2026)

Repo `JohnMcCarthyFlinders/Family`, clone at `/home/claude/family` (`add_repo` if missing). Ancestry: "McCarthy Family Tree", id 195534832, ancestry.com.au.

**What John wants next: a redesign of the website, "and other things".** Research is paused, not finished. Ask him what he wants from the redesign before building: the brief has not been given.

## 1. Raise with John first: the repository is public
On 23 Dec 2026 GitHub reported this repo as **public**. The live site is encrypted behind the family password, but `main` holds the same data unencrypted, so anyone who finds the repo can read it all without the password. `tools/publish.py` says in its header that the repo is private; that is wrong. John chose "public for now" on 15 Dec, but he may think the password now covers everything. Images in `media/` are not encrypted on `gh-pages` either.
- Making it private may stop GitHub Pages, depending on his GitHub plan. Check the plan before changing anything. It is his decision; do not change it yourself.

## 2. The website as it stands
- One file, `index.html` (about 1,300 lines: CSS, HTML and plain JavaScript; no build step). D3 7.9 for the chart, Leaflet 1.9.4 for the map, fonts Cormorant Garamond and Source Sans 3. Colours are CSS variables at the top of the `<style>` block.
- Views, chosen by the address hash in `route()`: `viewPerson`, `viewChart` (landing view), `viewMap`, `viewLifespans`, `viewSurnames`, `viewPlaces`, `viewSources`. Also a sidebar list, search, pinned cards ("desk"), a help box and the Share menu.
- **Essays** (added 23 Dec 2026): tab and view `viewEssays`, addresses `#/essays` and `#/essays/<id>`. Text lives in a script per essay in `tools/essays/`, which writes `data/essays.json`; pictures in `media/essays/`. An essay with `side` shows only on that side's link. First one: the Kenningtons in Ireland.
- Data, all in `data/`: `tree.json` (people, families, notes, corrections), `research.json` (biographies, records, checks, searches), `evidence.json` (record images), `media.json` (family photos), `pics.json`, `certainty.json`, `religion.json`, `places.json`, `geo.json`. `data/paternal/` and `data/maternal/` are filtered copies made by `tools/sides.py`.
- Two breakpoints only, both at 860 px. Relatives will open it on phones, so test there.
- **Preview:** `python3 -m http.server` in the repo root. With no `data/crypt.json` the page reads the plain files and shows no password box. Playwright works in the workspace for screenshots (person pages tested 23 Dec). The workspace cannot reach cdnjs or Google Fonts, so the chart and map fail there and fonts fall back: `npm install d3@7.9.0 leaflet@1.9.4` outside the repo and use Playwright's `page.route` to serve those files for the cdnjs addresses.
- `publish.py` copies only `index.html`, `media/` and `data/**/*.json`. **If the redesign adds CSS, JS or other files, publish.py must be taught to copy them** or the live site will break. `.github/scripts/preflight.py` also checks the build.

### Things a redesign must keep
- The password gate (`unlock()`, `getJSON()`), and `?side=paternal` / `?side=maternal` links, which relatives may already have.
- Old addresses: `#/person/<id>`, `#/chart/<id>`, and merged ids (`D.merged`).
- Living people: name, family links and town only; no dates.
- Certainty colours: dark green proven, bright green probable, orange tentative. Not red: John thinks red would suggest a known error.
- Map: only people linked to John, not those related only by marriage; no large county areas.
- Record images on people's pages with links to the original; searches already done; "Tidied in this viewer".
- Photos: only where people are clearly named; original scans, not colourised; pictures from the person's own time preferred.
- British spelling. A form for relatives to add themselves was put off, not dropped.

## 3. Standing rules
- Commit as John: `git -c user.name="John McCarthy" -c user.email="john.mccarthy@flinders.edu.au"`. `git pull --rebase`, then `git -c push.negotiate=true push -q origin HEAD:main`.
- **Never publish the live site.** John runs https://github.com/JohnMcCarthyFlinders/Family/actions/workflows/publish.yml himself. He last did so on 23 Dec at about 08:13 Adelaide time, after the last research commit, so the live site held everything up to `ed25005`.
- Never sign in or type passwords; no CAPTCHA workarounds; Ancestry at human pace; ask before deleting or overwriting on Ancestry.
- Site and Ancestry carry the same people, dates and images. Add record images to site entries.
- Never record DNA match names. Keep living people's private details off the site.
- Read the image before attaching a parent. Log every search. In-person archive work goes in `TODO_later.md`.

## 4. State of the tree
- 527 people, 153 families, 291 record images. Parent links, after the full review of 23 Dec: **304 proven, 200 probable, 256 tentative**. See `confidence_review_23dec2026.md`, which also covers the map places; John's answers are applied there.
- Ancestry is up to date for people, dates and most images (`ancestry_sync.md`). The merges, the removal and Eleanor Violet's details were done there on 23 Dec 2026. Not there: marriage facts, occupations, wills and notes for people added on 22-23 Dec; the register pages on the galleries of Josias Kennington's six Dublin children (they are on Josias's).
- To change data: write a run-once function in `tools/corrections.py` before `lizzie_birth_21dec2026`, register it in `apply()` after `isaac_1700_23dec2026`, and run it once on `data/tree.json` (merge `C.NOTES` and `C.LOG`; keep `indent=1`). The GEDCOM is not in the workspace, so do not rebuild from it. Evidence and biographies: copy the pattern of `tools/research/research_nicholas_within.py`. Then `python3 -I tools/certainty.py` and `python3 tools/sides.py`. Hand decisions go in `OVERRIDES` in `certainty.py`. When rewording a biography paragraph, remove the old one from `research.json` or it appears twice.

## 5. Research leads, when it resumes
**Not available:** John cannot get The Irish Builder (Newspapers.com), and said on 23 Dec that he could not get the Irish newspapers subscription; later the same day he said it is available, and it worked, signed in on his Chrome.

Free and worth doing:
1. **Josias's wife and Ralph's baptism in other Dublin churches.** St Nicholas Within is done: John found the typed register on FamilySearch (book 879027), read by eye for baptisms 1683-95 and marriages to 1714. No Ralph. Mrs Jane Kennington, buried 17 March 1712, was probably Josias's wife. Next: irishgenealogy.ie for first name Ralph, 1689-90, any Dublin parish; Dublin marriage licences for Josias about 1675-85.
   - **Best new lead: FamilySearch full text with + signs** (see the end of `kennington_weak_links.md`). It gave the first record of Moses (d. about 1795): a Bessborough deed of 1802. A second run found Ralph's probate (1905) and four more; earlier Bessborough settlements (1739, 1780) list no tenants, so that lead is closed. The lists still to finish are named there.
2. When William Godfrey of Bushfield died, and whether his widow Deborah married Captain Charles Monck in 1700. That would show that "Isaac" Kennington was Josias.
3. NAI tithe books and the Virtual Treasury, both down in December: recheck.
4. Philip O'Neill of Ballydaniel as a relative of Edmund; John O'Neill's four children in Boston; Killeagh marriages 1822-36 and 1840-45.
5. Paid or in person: Anglesey estate papers, Rice's memoir of Father Peter O'Neill, the Abbeyleix register (`TODO_later.md`).

**Kennington line, honestly:** Ralph (d. 1767) is the earliest proven ancestor. Josias as his father is possible but unproved: his daughter Catherine was born 13 March 1691, so Ralph fits if born by about May 1690. Thomas and Hannah (1697) are only a guess. Full detail: `kennington_weak_links.md`.

Violet (d. 1939) is settled: she is the Ellen of the 1926 census, Eleanor Violet in the burial list. Question for John: what was Al's exact birth date?

## 6. Where things are
`HOWTO_sources.md` (reading the record sites), `kennington_weak_links.md`, `newspapers_log.md`, `ancestry_sync.md`, `census_log.md`, `census_gaps.md`, `hints_log.md`, `TODO_later.md`, `README.md` (pipeline and row tracker), `HANDOVER_gen5_Carr.md` (older).

**Newspaper pictures, 23 Dec 2026:** after adding any cutting, run `python3 -I tools/newsprint_rule.py` before `sides.py`. It hides pictures of newsprint less than 70 years old.
