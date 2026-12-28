# Handover: next chat (written 25 Dec 2026)

Repo `JohnMcCarthyFlinders/Family`, clone at `/home/claude/family` (`add_repo` if missing). Ancestry: "McCarthy Family Tree", id 195534832, ancestry.com.au.

**John will bring a new challenge.** Everything below is finished and pushed; nothing is half done. Do not start on the leads in section 5 unless he asks.

## 1. State on 25 Dec 2026
- John published at 17:19 Adelaide time on 25 Dec. The live site held everything up to `7d62494`; only this handover and two helper scripts came after, so there is nothing to publish.
- 579 people, 162 families, 329 record images. Parent links: 346 proven, 237 probable, 264 tentative.
- Six essays, in this order: With Cromwell's Army; The Kenningtons in Ireland; of Indianapolis; of Kerry (all maternal); Fenians and Volunteers; The Sporting McCarthys (paternal).
- "Add what you know" is live: a button on each full entry opens the visitor's own email app, addressed to John, subject "Family site: ...". His address is only in the `CONTACT_EMAIL` secret. **Never commit it: the repo is public.** John was offered help going through the emails as they arrive.
- **The repo is public** and holds the data unencrypted; only the live site has the password. Whether to change that is John's decision. Making it private may stop GitHub Pages, depending on his plan.
- Offered and not answered: a check in mid-January of the Virtual Record Treasury (section 5). Nothing is scheduled.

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

## 4. The website
- One file, `index.html` (CSS, HTML, plain JavaScript, no build step); D3 7.9, Leaflet 1.9.4. Views are chosen by the address hash in `route()`.
- `publish.py` copies only `index.html`, `media/` and `data/**/*.json`. If CSS, JS or other files are added, teach it to copy them.
- Any redesign must keep: the password gate; `?side=paternal` and `?side=maternal`; `#/person/<id>`, `#/chart/<id>`, `#/essays/<id>` and merged ids; certainty colours (dark green proven, bright green probable, orange tentative, never red); the map showing only people linked to John; "Tidied in this viewer"; the "Add what you know" button; original photographs, not colourised.

**The illustrated site** (`oak/`, `kennington/`, `mccarthy/`; 25 Dec 2026) is a second site on the same data; the original stays. See `README.md`. John's brief: roots are ancestors, branches are cousins; **every generation the same distance apart, however old**, in the roots and in the Simple tree (`#/chart`); atmospheric, like the opening credits of Game of Thrones or The Rings of Power, with an Irish feel; pale vellum for reading; nothing under 12 pt; old maps; "Find yourself" with the note that most living relatives are not on the tree. **Each family's tree is its own ("The Irish Kennington family tree", "The McCarthy family tree"; John, 25 Dec: not "Irish McCarthy", since most McCarthys are Irish) and must not mention the other family.** The Kennington tree opens on Percy and Olivia, the McCarthy tree on Robert and Catherine. The opening plays by itself on arrival, once a visit, with a Skip button (John, 25 Dec); the camera must glide, never whip round (its whole path is averaged over time and its gaze is a direction, see `makeFilm` in `oak.js`), and the canvas must never be resized while it plays, because that shows as a black flash (quality is settled in `tune()` before it starts); all three tours pass Slievenamon (John asked for it; it is a landmark, not a family home, and no record of the family there is known), and the Kennington tour ends at Blackbog, modelled on the album photo, and the oak stands beside the house. On the model Raheenarran and Blackbog are each moved a kilometre or so, because they are too close together to show side by side. Not on it yet: whole-family map, lifespans, indexes.

**Entries that living relatives may read** (John's rule, 25 Dec 2026): for his parents' generation, and anyone whose children may be living, an entry may be short but never blunt or cold, and never only one or two negative facts. Lead with home, family, work and what they enjoyed. No "recorded as deceased", "died suddenly", "names no relatives", hospital names, causes of death or court fines in the text. `tools/research/gentler_entries.py` did the first review (20 entries); `kept_off_the_site.md` lists what was left out.

## 5. Open research
Full lists: `TODO_later.md` (Ireland trip; websites to recheck).
1. **Who was Ralph's father?** Ralph (d. 1767) is still the earliest proven Kennington ancestor. Josias is possible, unproved. Captain John's planters of 1651, probably at Waterford, Ross or Carrick, are a rival origin. Next: St Bride's, Dublin, registers of the 1680s, where Josias lived in Sir William Domvile's house. See `kennington_weak_links.md`.
2. **The Kerry account of about 1682.** Credited in print to Thomas Kennington, who died in 1673; very probably by Josias. The manuscript should be on the Virtual Record Treasury, whose pages were not loading on 25 Dec (cyber incident at Trinity). Check whether it gives a first name.
3. **"John Keneslon gent", Bennettsbridge, about 1659:** Kennington or another name? First to try: Walton's hearth money rolls article (Irish Genealogist 5).
4. **Ireland trip:** the 1657 Fermanagh lease (Westport Estate Papers) and O'Sullivan's 1971 article, both at the National Library. John cannot get either from Australia.
5. Kerry Kenningtons: no proven link to Thomas or Josias. See `kerry_kenningtons.md`.
6. Down when last tried: the National Archives tithe books and wills calendars (mid-December).

**28 Dec 2026:** the illustrated site has its own 3D map with townlands (`oak/atlas.js`, see `README.md`). Google was not used: it needs a billing account and a key that anyone could read in the page. The cloud browser has no 3D graphics, so the map can only be checked with stand-in pictures or on John's own machine. From relatives, the same day: Shayle Briscoe's full name, her marriage to Al (1963, St Paul's, Piltown), their son William (d. 1965), the Flood Memorial School, and Lynn McCarthy (d. about 2000), Rory's sister. The branch `map-test` holds no family data and can be deleted.

John placed the Blackbog marker himself, at 52.426626, -7.327160 (`data/geo.json`, five spellings), and the Grangemore one at 53.120871, -6.711444. Keep them there.

**Waiting: the Down Survey (1650s) on the 3D map.** John says he has cleared this with Trinity. On 28 Dec 2026 downsurvey.ie and the Virtual Treasury's maps were both down after the cyber incident on Trinity's network. When they are back: take the barony maps for the family's places (start with Iverk and Kells in Kilkenny, and Coshlea in Limerick), line them up by hand using churches, rivers and barony edges, and add them as a "1650s" button in `OLD` and `look()` in `oak/atlas.js`, with credit to Trinity and to the Bibliothèque nationale de France, which holds the originals. The 1940s map and the monuments were added the same day. John decided against the 25-inch maps.

## 6. Ancestry still to catch up
`ancestry_sync.md` lists what the site has and Ancestry does not, with boxes to tick. Mostly 24 Dec: the Barrys of Ballylegan, Tom McCarthy's facts and cuttings, and Henry McCarthy's Kilfinane descendants. The Indianapolis people added on 23 Dec should be checked against it too. John signs in himself, in his own Chrome.

## 7. Where things are
`HOWTO_sources.md` (reading the record sites), `kennington_weak_links.md`, `kerry_kenningtons.md`, `newspapers_log.md`, `ancestry_sync.md`, `census_log.md`, `census_gaps.md`, `hints_log.md`, `confidence_review_23dec2026.md`, `TODO_later.md`, `README.md` (pipeline and row tracker), `HANDOVER_gen5_Carr.md` (older).

Question still open for John: what was Al's exact birth date?
