# Review of link confidence and map places, 23 Dec 2026

John asked for every parent-child link to be checked against the evidence added since the levels were set, and for the dashed map circles to be merged or placed properly.

## Links: what changed
| | Proven | Probable | Tentative |
|---|---|---|---|
| Before | 217 | 145 | 405 |
| After | 304 | 203 | 260 |

183 links went up, 31 went down. The decisions are in `tools/certainty.py`, in the block headed "Review of every link, 23 Dec 2026"; each has its reason, which the site shows on hover.

**Why they had drifted.** The automatic rules did not read the 1926 census, obituaries, or birth entries kept as notes. They also took a citation attached anywhere on a person (a burial, a marriage) as if it were a baptism naming the parents, and sometimes matched a relative's record. The rules now count only citations on the birth or baptism itself, and mark as tentative any link whose dates are impossible.

**Went down, and matter most (direct ancestors):**
- John McCarthy (1826-87) to Patrick McCarthy and Mary Frazer: now tentative. No baptism can prove it, because the Kilfinane Catholic registers begin in June 1832 (registers.nli.ie, parish 0858).
- Mary Teresa Gubbins to William Gubbins and Margaret Madden: tentative. The register entry cited is not her baptism.
- Thomas Kickham (husband of Ellen Neill) to Thomas Kickham and Mary Elliot: tentative. The sponsors of 1814 make him kin to Michael and Margaret Kickham; nothing names his parents. A judgement call: it had been "probable" since 10 Dec.
- Thomas Kennington, the minister, to Robert of Thornton Curtis: tentative. The Thomas baptised in 1623 was too young. Everything above him in Lincolnshire rests on this link.
- Margaret Lyndon to her mother Ellen: probable, not proven.

**Went up (direct ancestors):** James Kennington to Jane Gamble, Jane Gamble to Richard Gamble, Thomas Patrick McCarthy to John, Kate O'Neill to Edmund, and Henry Carr to the elder Henry are proven. Josias to the Rev. Thomas Kennington is probable.

## Violet and Ellen: settled
The Piltown burial list reads "Eleanor Violet Kennington (19 yrs), The Avenue", 30 March 1939. She is the Ellen of the 1926 census. The site now calls her Eleanor Violet. **Not yet changed on Ancestry.**

## Map: what changed
Dashed circles fell from 38 to 2 (0 after John's answers below), and 93 of the 95 places that had no position (among them "Ballyglassoon, Fiddown", with 28 events), and so were never drawn, now have one. `tools/research/geo_review_23dec2026.py` lists every decision. A circle is dashed now only when everything in it is approximate.
- Were in the wrong place: Newtown, Tipperary (near Nenagh; it is Castlejohn's census district), Comeragh (east of Tramore), Kilmore (Co. Cavan; William was a curate in Kerry), Dublin South (a registration district drawn at Tallaght).
- Registration districts and a few others are approximate too, but share a circle with a well-located place.
- Not drawn: "Ballin?" (illegible in the index) and Ballydavid, Tipperary (parish not identified).
- **When adding a place to the tree, add it to `data/geo.json` too, or it will not be drawn.** The script prints any that are missing.

## John's answers (23 Dec 2026, afternoon): all applied on the site
1. William Kennington (Middlesex, 1720) removed.
2. Eliza merged into Eliza Anne Fitzgerald, and Grace into Grace Agnes.
3. The "Eliza Anne" with no surname was the same Eliza Anne, sister of the younger Maurice, not his daughter: both entries had the marriage of 27 November 1867 (Hurley). Merged; the evidence is in her notes.
4. Ballinvrana is taken to be Ballinvana, by John's rule that these families stayed close together: four of Michael's brothers and sisters are recorded there.
5. Dunmore Upper placed from John's coordinates, rounded to two decimals because a living relative lives there and the repo is public.

People now 526; links 304 proven, 199 probable, 256 tentative. No circle is dashed on the map except where only a registration district or similar is known.

**Ancestry:** all done the same afternoon (see `ancestry_sync.md`). It also showed that Eliza Anne's husband was William Hurley, son of James, not James; the site is corrected. People now 527.

**Answered later the same day (see `newspapers_log.md`):** Moses of The Avenue and Richard the blacksmith, Munster Express, 21 April 1900. Earlier note: John asked which two Kennington brothers fought for 50 years. Nothing on file said. The only recorded quarrel is Moses of The Avenue (and his son James) against Richard the blacksmith, 1888-90, first cousins on the tree.
