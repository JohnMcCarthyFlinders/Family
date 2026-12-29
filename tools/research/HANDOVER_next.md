# Handover: next chat (written 28 Dec 2026)

Repo `JohnMcCarthyFlinders/Family`, clone at `/home/claude/family` (`add_repo` if missing). Ancestry: "McCarthy Family Tree", id 195534832, ancestry.com.au.

**John is starting more research.** He will say what. Everything below is finished and pushed; the only thing left waiting is the Down Survey (section 5). Section 6 lists the open leads.

## 1. State on 28 Dec 2026
- John published at 23:29 Adelaide time on 28 Dec, with every change to the sites up to `223afae`. Only this handover and a test script came after, so there is nothing to publish.
- 584 people, 163 families, 329 record images. Parent links: 354 proven, 237 probable, 264 tentative.
- Two sites on the same data: the original, and the illustrated one with its three trees. A change to the data shows on both.
- Six essays, in this order: With Cromwell's Army; The Kenningtons in Ireland; of Indianapolis; of Kerry (all maternal); Fenians and Volunteers; The Sporting McCarthys (paternal).
- "Add what you know" is live: a button on each full entry opens the visitor's own email app, addressed to John, subject "Family site: ...". His address is only in the `CONTACT_EMAIL` secret. **Never commit it: the repo is public.** John was offered help going through the emails as they arrive.
- **The repo is public** and holds the data unencrypted; only the live site has the password. Whether to change that is John's decision. Making it private may stop GitHub Pages, depending on his plan.
- The branch `map-test` is a leftover with no family data. The workspace cannot delete branches; John can.

**Added from relatives, 25 to 28 Dec** (all in `tools/corrections.py`, `gentler_entries.py` and on the Ancestry list):
- Rory's later marriage to Narcy McCarthy, and sons Chris and Kevin: names and links only. Their home is left off their entries, because John has not said whether the brothers are adults.
- Lynn McCarthy (d. about 2000), Rory's sister. Her father's death notice of 1967 calls him "father of Lynn and Rory".
- **Shayle** Briscoe ("Shaylee" was a typing slip; do not use it): Freda Ellis Shayle Briscoe, **living**, of the Briscoes of Harristown. She married Al Kennington in 1963 at St Paul's, Piltown, and is the mother of Rose, William (d. 1965, very young) and Clive.
- Al, Bobby and Jimmy went to the Flood Memorial School. It is taken to be the one in Stoneyford.

## 2. Standing rules
- **Never publish the live site.** John runs https://github.com/JohnMcCarthyFlinders/Family/actions/workflows/publish.yml himself.
- Commit as John: `git -c user.name="John McCarthy" -c user.email="john.mccarthy@flinders.edu.au" commit`. Then `git pull -q --rebase` and `git -c push.negotiate=true push -q origin HEAD:main`. The "repository moved" notice is harmless.
- Never sign in or type passwords; no CAPTCHA workarounds; Ancestry at human pace; ask before deleting or overwriting on Ancestry. John has given general permission to use public heritage websites.
- Never record DNA match names. Living people: name, family links and town only. Name nobody living in an essay.
- Kilfinane pub and the McCarthys connected with it: **public records only**. Do not suggest that John contacts that family, and do not research living people there.
- The causes of death of Jane McGrath and Walter Kennington stay off the site.
- Read the image before attaching a parent. Log every search. Record images go on the person's entry. In-person work goes in `TODO_later.md`.
- Newspaper pictures: only those 70 years old or more are shown (1956 or earlier in 2026). Newer ones go in `withheld/newsprint/`. Run `python3 -I tools/newsprint_rule.py` after adding any cutting, before `sides.py`.
- Copyright articles John sends (JSTOR and so on): cite and paraphrase. Do not put their pages in the repo.
- **Any descendant of James 'the Ripper' Kennington may go on the tree** (John, 29 Dec 2026), living ones by name and family links only. Moses and Dodie's nine children are on. Missing: their husbands, wives and children, and any children of Margaret and Robert Newman. Tony Kennington may know.
- **Someone who married in: their parents may go on the tree, but no further back** (John, 29 Dec 2026: it is his family's tree and must not grow chaotic). Earlier generations go in the text of an entry. The Kennington and McCarthy trees leave in-laws' parents out altogether (`sides.py`), so name them in the couple's entry as well. Three grandparents were already there and were left: Patrick Daniel of Dowling, John Nicholas Leader, William Power (1825).
- British spelling. Say how sure each link is, and label guesses as guesses.

## 3. How to change things
**A fact in the tree.** Write a run-once function in `tools/corrections.py` (pattern: `henry_line_24dec2026`), then `python3 tools/checks/apply_correction.py <function>`. Never run an old one again. New places need an entry in `data/geo.json`. The GEDCOM is not here, so do not rebuild from it.

**A person's page.** Biography, records, checks and references are in `data/research.json` (indent 1, `ensure_ascii=False`). Pattern: `tools/research/research_jstor_dec2026.py`. Remove the old paragraph when rewording, or it appears twice.

**A record image.** Entry in `data/evidence.json`; file in `media/evidence/`, thumbnail 360 px in `media/evidence/thumb/`.

**An essay.** One script per essay in `tools/essays/`, which writes `data/essays.json`; pictures in `media/essays/`. Each script moves its essay to the end, except `with_cromwells_army.py`, which goes to the front. After changing one, run those that follow it, in this order, to restore the order: `kenningtons_in_ireland`, `kenningtons_of_indianapolis`, `kenningtons_of_kerry`, `fenians_and_volunteers`, `the_sporting_mccarthys`, `with_cromwells_army`. Markup: `[[personId|words]]`, `[words](#/essays/id)`, `{n}` for one source, `**bold**` (not in tables). A missing comma in `SOURCES` stops the script. `map_cromwell.py` needs `countries-10m.json` from npm `world-atlas@2`.

**Then, every time:**
1. `python3 -I tools/certainty.py` (hand decisions go in `OVERRIDES`)
2. `python3 tools/sides.py`. It shuffles `data/paternal/tree.json` and `data/maternal/tree.json`; if only the order changed, `git checkout` those two.
3. `python3 -I .github/scripts/preflight.py`
4. `python3 tools/checks/page_test.py "#/essays/<id>" "#/person/<id>"` (its header gives the one-off npm install)
5. If the illustrated site changed: `python3 tools/checks/oak_test.py look kennington 1500x900 "go:#/person/<id>"`, and again at 390x844. Check a change on both families' trees.

## 4. The original website
- One file, `index.html` (CSS, HTML, plain JavaScript, no build step); D3 7.9, Leaflet 1.9.4. Views are chosen by the address hash in `route()`.
- `publish.py` copies `index.html`, `media/`, `data/**/*.json` (encrypted) and the folders `oak/`, `kennington/` and `mccarthy/`. Anything new outside those must be added to it.
- Any redesign must keep: the password gate; `?side=paternal` and `?side=maternal`; `#/person/<id>`, `#/chart/<id>`, `#/essays/<id>` and merged ids; certainty colours (dark green proven, bright green probable, orange tentative, never red); the map showing only people linked to John; "Tidied in this viewer"; the "Add what you know" button; original photographs, not colourised.

## 5. The illustrated site
`oak/` (everyone), `kennington/` and `mccarthy/`: a second site on the same data; the original stays. See `README.md`. John's brief: roots are ancestors, branches are cousins; **every generation the same distance apart, however old**, in the roots and in the Simple tree (`#/chart`); atmospheric, like the opening credits of Game of Thrones or The Rings of Power, with an Irish feel; pale vellum for reading; nothing under 12 pt; old maps; "Find yourself" with the note that most living relatives are not on the tree. **Each family's tree is its own ("The Irish Kennington family tree", "The McCarthy family tree"; John, 25 Dec: not "Irish McCarthy", since most McCarthys are Irish) and must not mention the other family.** The Kennington tree opens on Percy and Olivia, the McCarthy tree on Robert and Catherine. The opening plays by itself on arrival, once a visit, with a Skip button (John, 25 Dec); the camera must glide, never whip round (its whole path is averaged over time and its gaze is a direction, see `makeFilm` in `oak.js`), and the canvas must never be resized while it plays, because that shows as a black flash (quality is settled in `tune()` before it starts); all three tours pass Slievenamon (John asked for it; it is a landmark, not a family home, and no record of the family there is known), and the Kennington tour ends at Blackbog, modelled on the album photo, and the oak stands beside the house. On the model Raheenarran and Blackbog are each moved a kilometre or so, because they are too close together to show side by side. Not on it yet: lifespans, indexes.

**The map** (`#/map`, `oak/atlas.js`, 28 Dec). The original map's records on real 3D land, hills at **three times** their height (John's choice; it does not apply to the opening). Buttons: Today, 1940s, 1900, 1840s, Townlands, Monuments; "Follow one life" tours one person's places. All of it comes live from free services with no key (listed in `README.md`). Not Google: that needs a billing account and a key anyone could copy. Esri's terms for the close-up pictures could not be confirmed; to do without them, delete the `near` source and layer. The one-line explanations of monuments (`KIND`) are Claude's wording; John was asked to check them.
- **Markers John placed himself; keep them** (`data/geo.json`): Blackbog 52.426626, -7.327160 (five spellings, including "Monteen near blackbog") and Grangemore 53.120871, -6.711444.
- **Turned down by John:** the 25-inch maps (they need a licence from Tailte Éireann).
- **Waiting: the Down Survey of the 1650s.** John says he has cleared it with Trinity. On 28 Dec downsurvey.ie was down, in his browser too, and the Virtual Record Treasury's maps would not load, after the cyber incident at Trinity of 12 Dec. When they are back, or John sends scans: start with the baronies of Iverk and Kells (Kilkenny) and Coshlea (Limerick); line them up by hand on churches, rivers and barony edges; add a "1650s" button in `OLD` and `look()`; credit Trinity and the Bibliothèque nationale de France, which holds the originals. First ask John whether the permission covers copies in a public repository. The Treasury's own page carries a no-derivatives licence.

**The simple tree** (`#/chart`, `oak/chart.js`, 28 Dec) fills the screen and moves like a map; **the page itself must never scroll there** (John). Wheel zooms, dragging moves, pinch, arrow keys, an overview, "Whole tree". Children are joined to both parents, marriage by marriage. Since late on 28 Dec (John) it has large text (names about 24 px, more with "Larger text") on the Knockroe passage tomb at dusk, with lighter line colours so that they show on the dark. Ancestors reached twice (cousins who married) get ordinary boxes both times, never a marker or label (John). **The simple tree is not published yet in this form.**

**Clicking a place, townland or numbered stop on the map never moves the view** (John, 29 Dec); choosing from the list flies there but keeps the visitor's direction and tilt.

**Testing it.** The workspace cannot reach the map services, and the cloud browser has no 3D graphics. `tools/checks/oak_test.py` opens any page with stand-in maps and saves pictures (`look`), and tries the simple tree with mouse, keys and touch (`tree`). The real maps can only be judged on John's own machine.

**Entries that living relatives may read** (John's rule, 25 Dec 2026): for his parents' generation, and anyone whose children may be living, an entry may be short but never blunt or cold, and never only one or two negative facts. Lead with home, family, work and what they enjoyed. No "recorded as deceased", "died suddenly", "names no relatives", hospital names, causes of death or court fines in the text. `tools/research/gentler_entries.py` did the first review (20 entries); `kept_off_the_site.md` lists what was left out.

## 6. Open research
Full lists: `TODO_later.md` (Ireland trip; websites to recheck).
1. **Who was Ralph's father?** Ralph (d. 1767) is still the earliest proven Kennington ancestor. Josias is possible, unproved. Captain John's planters of 1651, probably at Waterford, Ross or Carrick, are a rival origin. Next: St Bride's, Dublin, registers of the 1680s, where Josias lived in Sir William Domvile's house. See `kennington_weak_links.md`.
2. **The Kerry account of about 1682.** Credited in print to Thomas Kennington, who died in 1673; very probably by Josias. The manuscript should be on the Virtual Record Treasury, whose pages were still not loading on 28 Dec (cyber incident at Trinity). Check whether it gives a first name.
3. **"John Keneslon gent", Bennettsbridge, about 1659:** Kennington or another name? First to try: Walton's hearth money rolls article (Irish Genealogist 5).
4. **Ireland trip:** the 1657 Fermanagh lease (Westport Estate Papers) and O'Sullivan's 1971 article, both at the National Library. John cannot get either from Australia.
5. Kerry Kenningtons: no proven link to Thomas or Josias. See `kerry_kenningtons.md`.
6. Still out on 28 Dec, 23:40: the Virtual Treasury's search and record pages. The National Archives tithe books and wills calendars were withdrawn in July 2026 for rebuilding, with no return date. Details, a quick test and the order of work are in `TODO_later.md`, section 2.
7. **The Briscoes of Harristown** (new). The Schools' Collection of the 1930s (vol. 0842, p. 176, duchas.ie) puts the dolmen, Leac an Scáil, on Dick Briscoe's land; how he was related to Shayle is not known. Her parents, Joseph Rivers Briscoe and Ida Barnes of Harristown House, are on the full tree and named in Al's entry. They are very probably the Briscoes raided for arms with the Daniels and Carrs in 1920, in "The Kenningtons in Ireland", so her family may have stories. The same collection (p. 187) remembers a "Whippy Briscoe" as a harsh landlord: hearsay, told to John, **not on the site**.
8. Where was **Monteen**, "near Blackbog", where the Daniel children were born from 1854? It shares the Blackbog marker for now.

## 7. Ancestry still to catch up
`ancestry_sync.md` lists what the site has and Ancestry does not, with boxes to tick. Mostly 24 Dec (the Barrys of Ballylegan, Tom McCarthy's facts and cuttings, Henry McCarthy's Kilfinane descendants) and 25 to 28 Dec (the relatives above; Ancestry still says "Shaylee"). The Indianapolis people added on 23 Dec should be checked against it too. John signs in himself, in his own Chrome. He has two Windows browsers connected: he chose "Browser 9b80" on 28 Dec, but ask again.

## 8. Where things are
`HOWTO_sources.md` (reading the record sites), `kennington_weak_links.md`, `kerry_kenningtons.md`, `newspapers_log.md`, `ancestry_sync.md`, `census_log.md`, `census_gaps.md`, `hints_log.md`, `confidence_review_23dec2026.md`, `TODO_later.md`, `README.md` (pipeline and row tracker), `HANDOVER_gen5_Carr.md` (older). `tools/checks/`: `page_test.py` (original site), `oak_test.py` (illustrated site), `apply_correction.py`.

Questions still open for John: Al's exact birth date; Lynn's dates; whether Chris and Kevin are adults.
