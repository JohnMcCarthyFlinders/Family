# Census matching log

Source CSVs, exported from the NAI census site by John McCarthy on 20 Dec 2026, are in `sources/census/` (the image-link column has been removed). They were matched against `data/tree.json` household by household on name, age (±3 years, ±7 for people over 50) and surname.

## What the exports cover

| File | Rows | Coverage |
|---|---|---|
| Kenningtons, Kickhams, Lyndon, Gubbins | all | complete for 1901 and 1911 |
| Carr, Gamble | 1,000 (limit) | 1911 only; stops in Dublin, Down, Antrim, Donegal and Kerry. **No Kilkenny, Laois or Waterford, so they are no use yet.** |
| Ahern | 1,000 (limit) | 1911 only; Cork, Kerry, Dublin. **Youghal is not reached.** |
| McCarthy (Limerick) | 1,000 (limit) | 1911 only, 97 DEDs; Kilfinnane and Ardpatrick are included |
| Fitzgerald (Limerick) | 30 | one page of Limerick city; **no use** |

Re-export needed: Carr (Kilkenny + Laois), Gamble (Kilkenny + Waterford), Ahern (Cork, DED Youghal), Fitzgerald (Limerick, DEDs Kilfinnane / Ardpatrick / Particles / Kilflyn), and 1901 for all of these. The site caps an export at 1,000 rows, so filter by county or DED.

## Findings

### Kenningtons (Fiddown, Kilkenny)
- **1901, Ballyglassoon:** Moses Kennington, 72, widower, farmer, with son **James, 27**. This is James "The Ripper" (direct, b. 1873), so it fills his 1901 gap. It also shows Moses was a widower by 1901 (Jane Gamble d. 1884). *Confident.*
- **1911, Ballyglassoon:** **James, 37, Maggie, 33 (married 5 years, 2 children born, 1 living), and Moses, 4.** This is the direct-line couple; the tree had only "Fiddown". They married about 1906. *Confident.*
- **1901, Corloughan:** Ralph, 62, and Margaret, 60 (direct), with Lizzie 27, James 25, Maggie 22, Ellie 22, Ralph 20, and grandson "Ralphie", 1. The tree already has this household. New points:
  - **Lizzie was 27 in 1901 and 37 at Dowling in 1911, so she was born about 1874, not 1880 as in the tree.**
  - "Ralphie", 1, is almost certainly Ralph (b. 1900), son of John Kennington and Anne Hannah Power, staying with his grandparents. He is back with his parents in 1911.
- **1901, Ballygown:** John, 28, Hannah, 32, Margaret, 2, and Hannah, 0. Fills John and Anne Hannah Power's 1901 gap. *Confident.*
- **1911, Ballygowan:** Hannah, 42, head (married 13 years, 9 born, 7 living), with Margaret 11, Ralph 10, Michael 9, Hannah 8, Roseanna 7, Robert 6 and Richard 5. John was away on census night. Fills 1911 for the whole family. *Confident.*
- **1911, Corloughan:** James, 40, and Hannah, 26 (married 7 years, 4 born, 4 living), with **Ralph 6, Maggie 4, John 2 and Ellie 1**. This is James (son of Ralph) and Hannah Power. **Ralph (b. about 1905), Maggie (b. about 1907) and Ellie (b. about 1910) are not in the tree.** James's age of 40 doesn't fit his 1901 age of 25 (b. 1875); the census is the error here.
- **1911, Dowling:** Ellen Kennington, 31, sister-in-law, in Richard Daniel's household. This is Ellie (b. 1877), eight years before her own Daniel marriage. Fills her 1911 gap.
- **Unplaced Kennington households at Ballyglassoon**, the same townland as Moses:
  - 1901: Ralph, 57, with sister Catherine, 52.
  - 1901: Richard, 50, with son Ralph, 29.
  - 1911: Ralph, "72" (the 57-year-old of 1901; 1911 ages were often inflated for the pension).
  - 1911: Ralph, 40 (Richard's son).
  - Neither the older Ralph (b. about 1844) nor Richard (b. about 1851) is in the tree. They are probably cousins of Moses (b. 1832) and Ralph (b. 1837), possibly via another son of Moses Kennington and Rose Deacon. Unproven.
- Not found in Kilkenny in 1911: Ralph (b. 1878, son of Ralph). He may have emigrated.

### Kickhams (Castlejohn, Newtown, Tipperary)
- **1901:** John, 63, slate maker; Mary, 58, b. Kilkenny; Michael, 26; Mary, 19. Already in the tree.
- **1911:** **Mary Kickham, 72, head, b. Kilkenny, alone at Castlejohn.** This is Mary Walsh Kickham (direct), widowed in 1907, which fills her 1911 gap. *Confident.*
- **Next door, both years:** Catherine Kickham (56 in 1901, 69 in 1911), also b. Kilkenny, a widow, with son John (19, then 30). She is probably the widow of a brother of John Kickham. Kickham servants Thomas (36) and Martin (34) are at Castlejohn in 1911. Not in the tree.
- **Patrick Joseph Kickham (direct, b. 1878) is not found in 1901.** He is not at Castlejohn, and the other Patrick Kickhams have the wrong ages. He was probably working away under a variant spelling.
- **1911, Market Quay, Youghal:** Patrick, 32, son-in-law, book keeper, and Bridget, 28, daughter, married 0 years. Already in the tree. The head (an Ahern) is not in the Ahern export.

### McCarthys (Limerick)
- **1911, Main Street, Kilfinnane (house 29):** **Kate McCarthy, 73, widow, shopkeeper, b. Co. Limerick, head.** This is a strong candidate for Kate Dillon (direct, bap. 1836). She was "Mother" in the Kilfinnane household in 1901, and her son Thomas was a farmer and shopkeeper. *Probable*: the export lists only McCarthys, so anyone else in her house is not shown. The form image would settle it.
- Also on Main Street, Kilfinnane: Mary Anne McCarthy, 50, widow, shopkeeper, with sons Henry 28, Thomas 19, Daniel 14 and Patrick 10. She is possibly the widow of a son of Kate's (Patrick Joseph McCarthy has no dates in the tree). Speculative.
- **1911, Mortlestown:** Thomas and Nora's household is already in the tree. "Kate McCarthy, 64, mother-in-law, b. Cork" is Kate Byrane (Nora's mother), wrongly given the head's surname.
- **Rejected:** Ballynatona, Kilbeheny (Catherine, 73, with children born in Co. Cork). The ages fit, but the children don't match Kate Dillon's.

### Lyndons (Gortrush, Fiddown)
- **1901:** John Lyndon, 44, alone (already in tree). Next door: William Lyndon, 80, with Edmond 45, Ellen 42 and Stasia 40.
- **1911:** John, 54, and his sister Ann, 56 (already in tree). Next door: Edmond 60, Ellen 57 and Stasia 54. Also Sarah A. Lyndon, 67, "cousin", and John Lyndon, 67, lodger, both in Piltown.
- William (b. about 1821) and his children are not in the tree. They are probably a brother's family of John Lyndon (b. about 1814, father of Margaret).
- Ann Lyndon (b. 1855) is not found in 1901.

### Gubbins
- No confident match. None of the old generation (Robert, Fannie, Catherine, Edward, James Madden) appears in Limerick, Cork or Tipperary at the right ages. Joseph (b. 1863) may be the Joseph at Davis Street, Tipperary (35, boarder, 1901) and Nelson Street (46, 1911), but that is weak. The family was well off and may have been in Dublin or England.

### Second batch (20 Dec 2026, evening)
- **Gamble, Waterford: Cullenagh, Kilmeaden (complete for both years).**
  - 1901: Richard Gamble (b. 1812), 88, widower, with his son Richard, 40.
  - 1901 and 1911: George (b. 1839), 62 then 71, with his wife **Anne, b. Co. Tipperary (married about 1874, 14 children born, 9 living)** and their children Richard, Jane, Thomas, George, Sarah, Anne, Charles and Joseph Arthur.
  - 1911: Richard jr (b. 1860), head, with his wife **Margaret Louisa, 34, married 1 year**. The index misreads his age.
  - A third household, William Gamble (60 in 1901), is the Thomas/Stephen branch of the 1889 statement, not Richard's.
  - Ballycahane: nephews George and William Gamble. Not placed.
- **Gamble, Kilkenny:** only an RIC pensioner from Cavan. Not ours.
- **Carr, Kilkenny:**
  - The full 1901 Raheenarran household is there (already in the tree).
  - **James William Carr (b. 1893) is not in Kilkenny in 1911.**
  - John Carr, an RIC sergeant born in Queen's Co. about 1845 (Catholic), was at Thomastown in 1901 and 1911. Not linked to the tree; probably not ours given his religion.
- **Carr, Laois:** the file came back empty. The census county is probably named "Queen's Co."; search under that.
- **Ahern, Youghal Harbour, 1901:** a ship's return lists a Michael Ahern (no details) and Patrick Ahern, 26, mate. Michael Ahern of Market Quay already has 1901 evidence on land, so this is probably another man. Not used.
- **Ahern, Old Youghal Road:** a street in Cork city. Not relevant.

## Applied to the site (20 Dec 2026): `census_20dec2026()` in tools/corrections.py
Applied to data/tree.json directly, because the GEDCOM wasn't attached. certainty.py and sides.py were rerun. The function:
- Adds 1901/1911 residences, each with the household transcribed in the note, for:
  - Moses Kennington and James "The Ripper" (1901, Ballyglassoon).
  - James, Maggie and Moses jr (1911, Ballyglassoon; this replaces "Fiddown").
  - Ralph (b. 1900) with his grandparents (1901).
  - John Kennington's family (1901 and 1911, Ballygowan).
  - James and Hannah Power's family (1911, Corloughan).
  - Richard Daniel, Lizzie and Ellie (1911, Dowling).
  - Mary Walsh Kickham (1911) and her children Michael and Mary (1901), Castlejohn.
  - Kate Dillon (1911, Main Street, Kilfinnane; **probable**).
  - Richard Gamble sr and jr, and George Gamble (1901/1911, Cullenagh).
- Lizzie Kennington's birth: 1880 changed to about 1874.
- New people: Ralph (about 1905), Margaret "Maggie" (about 1907) and Ellen "Ellie" (about 1910), children of James Kennington and Hannah Power (F23).
- Notes on the unplaced neighbours:
  - the Kennington cousins at Ballyglassoon;
  - the widow Catherine Kickham at Castlejohn;
  - William Lyndon's family at Gortrush;
  - George Gamble's household;
  - Richard Gamble jr's marriage about 1910;
  - John Kennington (b. 1904), missing from 1911.

**Still to do on Ancestry (parity):** every item above. The census residences can go in as Residence facts with the household in the description. The three new children are added under James Kennington and Hannah Power. Lizzie's birth year needs changing. Kate Dillon's 1911 fact is marked PROBABLE.

### Fitzgerald, Kilfinnane DED (1901 only in the export; 20 Dec 2026)
Five households in Kilfinnane town: David (60, labourer) and Margaret; Mary (62, widow); Thomas FitzGerald (31, teacher, b. Tipperary) and Bridget; Kate (52, widowed assistant teacher) with John 14 and Hanna Mary 12; and Anne (15, servant). **None match the tree.** Kate Byrane was at Mortlestown in 1901. John reports no Fitzgerald results for the Ardpatrick or Particles DEDs, although the tree has William Fitzgerald (b. 1846) at Mortlestown in 1911, so that household must be indexed differently.

Next searches, worked out from where the tree places each person:
- **Townland Mortlestown, no surname** (all households): William, Mary Anne (Reardon) and children.
- Townland Ballinvreena: Thomas (b. 1831, d. there 1920).
- Clare, Kilkee: Robert (b. 1834) and Eliza Anne (b. 1835).
- Limerick, Manister: John (b. 1842).
- Tipperary, Ballygorteen: Ailey/Helen (b. 1855) and Mary Teresa (b. 1845).
- Dublin: Edward (b. 1848, d. Dublin South 1919).
- James Gubbins Fitzgerald died in Surrey in 1926, so he is probably in the English censuses, not the Irish ones.

### Carr, Queen's County (results page read by John; the export failed, 20 Dec 2026)
- **Haywood Demesne, Ballinakill** (the parish of Lisbigney):
  - 1901: George A. Carr, 33, b. Queen's Co.; Henrietta R., 33, b. Dublin; Francis L., 8, b. Westmeath; Mary Alice R., 7.
  - 1911: Henrietta R. (41), Frank (18) and Mary (16), with no George.
  - **Probably George Carr (b. 1868, Abbeyleix district), brother of William Warren Carr.** Applied as PROBABLE (`census_carr_20dec2026()`). The form image would confirm it and give his occupation.
- Julia Carr, 12, at Kilnashane, Ballinakill (1911). Possibly connected.
- Not ours or not placed:
  - Mountrath: Patrick 72, Michael and Anastasia.
  - Ballyduff, Kilmurry: William 46/63 and Jane.
  - Rathsaran Glebe: Elliott 82, b. Wexford, and family.
  - Abbeyleix: James 30, b. Dublin.
  - Mountmellick: Arthur Fredk, b. Cork.
  - Clonaslee: Lawrence, b. Meath.
- **John Thomas Carr (b. 1865): not found.**

### Third batch (20 Dec 2026, late)
- **Daniel, Kilkenny 1901:** see `census_daniel_ship_20dec2026()`.
  - **Dowling:** Richard (60) and Margaret (50, b. Tipperary), with Richard 23, Charlotte 20 and Margaret 19. Richard of Dowling (d. 1908) and his family are added to the site, along with Rebecca Elizabeth and her 1893 marriage to John William Power.
  - **Blackbog** (indexed as "Blackboy"): Thomas (61) and Eliza (57) with John 34, Robert 27 and Alice 25. All three are added as their children; Robert, who married Ellie Kennington in 1919, is marked PROBABLE.
  - **Raheenarran:**
    - George, 45, with Annie and six children.
    - **William Prior Daniel, 43**, with his wife Dora (b. Carlow) and Henry R. 2 and Elizabeth P. 1 (= the Harry and Elizabeth of 1911). His brother Michael, 63, lives with him, which **weakens the idea that George and William were sons of James.**
    - Elizabeth Daniel, 12, staying with the Carrs ("a friend ... wife's ...", partly illegible).
- **Ahern, Youghal Harbour, 1901 Form B3 shipping return.** The image is saved as `sources/census/youghal_harbour_1901_shipping_return_B3.jpg`.
  - Michael Ahern is the master or owner of row 10, the ketch *Skylark* (ON 92012, 28 tons, home trade, Youghal), with 2 crew ashore.
  - Row 11, the ketch *Gipsy* (ON 618?, 70 tons, Youghal), has **no master named**.
  - Patrick Ahern, 26, mate, is on the crew pages (Form A, nai000600292-98).
  - Added to Michael Ahern as a POSSIBLE occupation, with a full note.
- **Kickham:** two 1901 form images were checked for Patrick Joseph. Neither is him:
  - Tarsna, Crohane: Edward 62, Margaret 57, Laurence 22, **Patrick 18**, and Michael Shea 50, step-brother.
  - Kilnagrange, Kilmacthomas: **Patrick 58**, carpenter, Jane 60, Mary 23.
- **Fitzgerald:**
  - Ballinvreena 1901: Mary Fitzgerald, 22, servant to Richard Kinkead, **b. Co. Cork**. Not Maria (b. Mortlestown).
  - Ardpatrick townland: no Fitzgeralds. Kilkee: no results.
  - Edward in Dublin: no fit for a man born 1848 in Limerick. The nearest are a butler of 58 b. Kildare and a solicitor of 59 b. Co. Dublin.
  - William Fitzgerald's 1911 Mortlestown household was already in the tree (house 3). **1901 is still needed: search townland Mortlestown with no surname.**

## Direct access to the census search (20 Dec 2026)
The results page calls its own data endpoint:

```
https://api-census.nationalarchives.ie/census/query?<filters>&limit=100&offset=<n>
```

Filters are the same as the page's hash parameters (`surname__icontains`, `firstname__icontains`, `townland__icontains`, `ded__icontains`, `county`, `census_year`, `age__gte`, `birthplace__icontains`, `relation_to_head__icontains`, `image_group`). **`image_group=<n>` returns the whole household**, which the CSV export cannot do, and there is no 1,000-row cap. It must be called from a tab already on nationalarchives.ie (same origin). The workspace cannot reach the site; it works through Claude in Chrome.

### Found this way
- **Thomas Patrick McCarthy, 1901:** indexed as **MacCarthy**, Kilfinnane town house 109. Thomas P., 33, merchant; Nora, 28; **Kate, 55, his widowed mother**; John 4, "Kitty E" 3 (Kathleen, entered as a son in error), Maurice G. 1, Mary J. 0; a nurse, a servant and two women clerks.
- **Kate Dillon, 1911: confirmed.** 29 Main Street, Kilfinnane, 73, widow, shopkeeper, with three clerks and a servant. No longer "probable".
  - Her age of 55 in 1901 does not fit the 1836 baptism (she would be 65). Worth a look.
- **Mortlestown 1901, house 17:** "Catherine Fitzgerald", 50, widow, annuitant, b. Co. Cork = **Kate Byrane**, with her sister **Bridget Byrne, 42**, and granddaughter **Catherine (Kathleen) McCarthy, 3**, who appears in two households.
- **Mortlestown 1901, house 3:** William Fitzgerald, 50; Maryanne, 45; Mary Teresa 21, Eileen 20, Maggie May 15; **Willie, 15, nephew, b. Co. Clare**; two servants.
- **Michael Ahern:** Market Quay house 4 in both years. 1901: 63, draper, with wife **"Eleanor", 56**, and the twins Mary and Bridget, both 18, both drapers. 1911: 74, widower, shopkeeper. **The wife's name needs checking** against Catherine (Kate) O'Neill and Helena (Eleanor) Loughlin.
- **Robert Fitzgerald (b. 1834) was a priest:** parish priest of Kilkee, Co. Clare, in 1901 (64) and 1911 ("Robert Canon Fitzgerald", 74). That explains his death at Kilkee in 1912 and his sister Eliza Anne's there in 1915.
- **Hannah Power, 1901 (probable):** 16, Church of Ireland, at Tobernabrone, Fiddown, in a three-generation Power house (William 76, his son John 42 and John's wife Margaret). Whether her father was William or John needs her 1904 marriage register.
- **Ralph Kennington (b. 1878) is not the Ballyglassoon Ralph of 1911**, who is 40 and a blacksmith (= Richard's son).
- **Mary Walsh Kickham, 1911:** confirmed alone at Castlejohn house 4, "old age pensioner". Catherine Kickham, 69, is at house 20.

### Searched and not found
- Patrick Joseph Kickham in 1901, under any Kic- spelling.
- James William Carr (b. 1893) in 1911, outside Ulster.
- Ann Lyndon (b. 1855) in 1901.
- John Thomas Carr (b. 1865).
- Edward Fitzgerald (b. 1848) in Dublin; no fit for a Limerick birth.
- Ailey/Helen Fitzgerald: two Sisters of Mercy born in Co. Limerick are in Tipperary (Helena, 62, Nenagh 1901; Grace Mary Evangelist, 50, Clogheen 1911). Noted as guesses only; the religious sisters in this family need untangling.

## Systematic sweep of the gap list (20 Dec 2026)
Every person in the tree who should have been alive and in Ireland at a census but had no residence recorded was run through the endpoint (112 person-year targets), matching on surname stem, first three letters of the forename and age within 4 years (8 for the over-55s). Applied in `census_sweep_20dec2026()`.

### Added
- **Sarah (Sally) Gamble, Mrs Thompson:** a widow farming at Kealfoun, Fews, Co. Waterford, in 1901 (64) and 1911 (74).
- **Abraham Daniel (1857-1945):** Palmerston Road, Rathmines, Dublin. A Staff Officer in the Deeds Registry Office in 1901 and a civil servant in 1911, with his Manchester-born wife Melinda L., three children and her sister Olivia Robinson.
  - His son is **"Herbert McW."**, so the "McWilliam" in Herbert Carr's name comes from the Daniel side, not the Carrs.
- **James Daniel (b. 1869):** a cashier in the Bank of Ireland at Newtown, Kilculliheen, in 1901, with his wife Amy (b. Waterford City) and daughter Annie Eliza. **His widowed mother Anne Boyle, 70, was living with him**, which fills her 1901 gap too.
- **Rebecca Daniel and John William Power:** Coolfin (spelt Coollin in 1901), Kilmeaden, Co. Waterford, in both years. 1911 gives 18 years married, which matches the 1893 marriage exactly, and 4 children born with 2 living. Kilmeaden is the Gambles' own parish.
- **Robert James Cumming and Sarah Kennington:** Knocklofty Demesne, Tullaghmelan, Co. Tipperary, in both years, in his widowed mother Jane's house. **Four children not in the tree:** Robert (about 1898, b. Co. Waterford), Jane Elizabeth (1900), Rosanna Sarah (1902) and Ann Caroline (1906).
- **William Coman:** Clareen, Ardmayle, Co. Tipperary. Unmarried in his father's house in 1901; by 1911 head, with a **second wife Johanna** (married about 1905) and three children. Mary Teresa McCarthy died in 1892.
- **Mary Lyndon, Mrs Proctor:** "Maria", 65, at Ballytobin, Mallardstown, in 1911, married 31 years, 11 children born and 8 living.
- **Sarah Lyndon, Mrs Williams:** back at Gortrush in 1901 in her brother John's house, with **another married sister, Annie Keeffe, 46, who is not in the tree**, and a nephew Joseph Doherty.

### Searched and not found (1901 and 1911 both, unless noted)
Patrick Joseph Kickham (1901); Michael and Mary Kickham (1911, outside Castlejohn); James, Margaret, Catherine Kickham; Bridget Kickham (both); John Kickham (1901, aged 87); Richard Kennington (b. 1869); Ralph Kennington (b. 1878); John Kennington (1911, he was away from home); Anna Maria Daniel; Henry Daniel (1901); John Daniel (1911); Robert, Francis "Fannie", Catherine and Edward Gubbins; Joseph and Robert Gubbins; John Gamble; Ann, Thomas and Catherine Elizabeth Gamble; Susan Gamble/Johnston; Sarah Acheson; John Thomas Carr; George Carr (1911); James William Carr (1911); Ellen McCarthy; Ailey/Helen and Grace Fitzgerald; the Fitzgerald children of William and Mary Anne Reardon (1901 found, 1911 already held).

Several of these are likely in England or further afield, or married under names the tree does not hold. The remaining Gubbins and Gamble blanks are the most striking: both families had money and may have been away from home on census night.

# 1926 Census of the Irish Free State (20 Dec 2026)
Taken 18 April 1926 and released by the National Archives on 18 April 2026. It is a **separate database** from 1901/1911, with its own endpoint:

```
https://c26-api.nationalarchives.ie/api/census/query_c26a?<filters>&limit=100&offset=<n>
```

Page: `/collections/search-the-1926-census/search-results/#<filters>`. Filters: `surname__icontains`, `first_name__icontains`, `county__icontains`, `townland__icontains`, `ded__icontains`, `image_group`. **`image_group` again returns the whole household.**

Field names differ from 1901/1911: `first_name`, `updated_age`, `updated_sex`, `updated_marriage`, `updated_religion`, `relationship_to_head`, `years_married`, `children_born_alive`, `children_living`, `birthplace_county`, `categorised_personal_occupation`, `categorised_employment`, `irish_or_english`, `aform_name`. The transcription is rougher than 1901/1911: `years_married` and the children columns are often garbled ("3636", "YEURS", "88"), so read them with care. There is no street-level address beyond townland, and no exact ages for some people.

Applied in `census1926_20dec2026()`.

## Found
- **James "The Ripper" and Maggie Kennington, Ballyglassoon.** Married 20 years (1906 ✓), with Moses 19, Richard P. 13 (Percy), **"Jamie" 11 and Ellen 7 — both new**, and Margaret 10.
- **James Kennington (b. 1875) was dead by 1926.** His widow Hannah Power, 40, was head of the Corloughan farm with John (17) and Eily (16). **A May Kennington, 14, "father is dead", was at Tobernabrone that night** — probably another of their children, with her Power relatives. Added as probable.
- **John Kennington and Anne Hannah Power, Ballygowan**, married 28 years, with Robert (19, carpenter) and Richard (18).
- **Ralph Kennington the blacksmith, 56, of Ballyglassoon**, married 11 years to Maria with six children. Added but **not attached**: he is the Ralph of 1901 (29) and 1911 (40), son of the unplaced Richard.
- **Sarah Daniel, widow, running Raheenarran** with Arthur (27, married), William (21), **Olivia (18)** and three grandchildren.
- **Richard Daniel and Lizzie Kennington, Dowling.** Married 21 years, his sister Charlotte keeping house, and three daughters: Margaret B. 19, **Rose Ana 15 and Louisa M. 14, both new**.
- **Robert Daniel and Ellie Kennington, Blackbog**, married 6 years, no children. Blackbog was his father Thomas's farm, which all but settles his parentage.
- **George Daniels (74) and William Daniel (68) still at Raheenarran**, their households running straight through from 1901.
- **Three Gamble households at Cullenagh:** Richard jr (65) with Margaret Louisa and **a daughter Marjorie Christina, 8 — new**; the late George's four unmarried children Richard, George, Annie and Joseph; and William (76) with John and Sarah.
- **Sarah Gamble/Thompson had died** (1925). Kealfoun was held by Richard Thompson (61) and Francis (54), very probably her sons.
- **Robert James Cumming and Sarah Kennington, Knocklofty**, at last heads of the farm. **Two more children: William John 14 and James Joe 10.** Ann Caroline (20) was next door with her uncle Edward.
- **William Coman, Clareen**, married 21 years to Johanna, with four children.
- **John Lyndon, 70, alone at Gortrush.** His sister Ann had died.
- **Norah Fitzgerald kept two places going.** She is head on Main Street, Kilfinnane, with her daughters Nora (15) and Mary (14), while **her sons Thomas (20), Patrick J. (18, a law student) and Robert G. (17) were alone at Mortlestown**. Thomas is "assisting in mother's shop", so the Kilfinnane shop of 1901 was still running.
- **Maurice Michael Fitzgerald, 44, Physician and Surgeon, at Mortlestown**, with his sister Eily (45) keeping house. Norah's nephew, living beside her sons.
- **Patrick Joseph Kickham at Templeshannon, Enniscorthy**, 48, married 15 years (1911 ✓), with Ellen Nora 12, Lawrence 10 and "Mary" 9 (probably Rosemary).
- **Kate Dillon had died** before 1926.

## Not found in 1926
The Gubbins; the Carr brothers John Thomas and George; James William Carr; Ellen McCarthy; Anna Maria Daniel (but she has a 1926 residence at Mount Oliver, Rathsaran, from Ancestry); the Kickham siblings of Castlejohn apart from John (49, single, still there).

# Civil registers, following the census work (20 Dec 2026)
Searched through irishgenealogy.ie in Chrome (the workspace cannot reach the host). The search URL that works is:

```
https://www.irishgenealogy.ie/search?church-or-civil=civil&lastname=X&firstname=Y&event-marriage=1&yearStart=&yearEnd=&location=
```
Other fields: `event-birth`, `event-death`, `age-at-death`, `mothers-surname`, `exact-matches-only=1`. Results link to `/view?record_id=<id>`, and that page gives the image path under `/files/civil/...pdf`.

**Register images still have to be read by John.** Chrome renders these CCITT PDFs blank, and the auto-mode classifier blocked loading a PDF renderer into the page, so no image has been read in this session.

## The key unlock: the Raheenarran Daniels register in CALLAN
Earlier searches drew a blank because they were aimed at Carrick-on-Suir. Raheenarran is in the **Callan** district.
- **George Daniel m. Annie Switzer, 15 Oct 1891, Callan** (cima-2574805). Matches "19 years married" in 1911 and "34" in 1926.
  - The **Jane Switzer, 79, widow, b. Tipperary**, visiting George's house in 1911 is very probably Annie's mother. A **Jane Switzer died in Callan in 1912, aged 80** (cide-5233239).
- **William Prior Daniel m. Dora Millar, 25 Nov 1897, Carlow** (cima-2146387). Dora was born in Carlow; their children Harry and Elizabeth followed in 1899 and 1900.
- **William Daniel m. Hannah Quigley, 25 Mar 1908, Callan** (cima-2031445). Confirms the guess from the 1911 census, where her brother William Quigley lived with them.

Both men were born before civil registration began in 1864, so **no birth entries exist** and these marriage images are the only route to their father's name.

## Other finds
- **Arthur Carr m. Mary McCarthy, 9 Jul 1923, Kilkenny** (cima-1199566). This identifies the "Mary Carr, 26, daughter, married" of the 1926 Raheenarran return as his wife, and the three grandchildren as theirs.
- **Robert Daniel and Ellen Kennington are dated 26 November 1919** in the register (cima-1683203), a day before the 27th in the tree.
- **The two 1904 Kennington marriages share one register page.** Lizzie Kennington to Richard Daniel (6 Oct, cima-1950444) and Hannah Power to James Kennington (27 Oct, cima-1902997) both resolve to `marriages_1904/10218/5719615.pdf`. **One image gives four fathers.**
- **Kate Dillon**, two candidates in Kilmallock: 1920 aged 83 (cide-5771080) and 1922 aged 80 (cide-3343910). The 1920 one fits the 1836 baptism and her 1911 age of 73 best.
- **Ann Lyndon**: no death found in Carrick-on-Suir 1911-1932. An Anastasia Lyndon died there in 1923 aged 72, but that is more likely the Stasia of the neighbouring house.

## Images for John to read, in priority order
1. `marriage_returns/marriages_1904/10218/5719615.pdf` — **four fathers at once**: Richard Daniel, Lizzie Kennington, James Kennington, Hannah Power. Settles Hannah Power's father (William or John of Tobernabrone) and Richard Daniel's.
2. `marriage_returns/marriages_1891/10687/5894988.pdf` — George Daniel and Annie Switzer, 1891. Gives George's father.
3. `marriage_returns/marriages_1908/10048/5654774.pdf` — William Daniel and Hannah Quigley, 1908. Gives William's father.
4. `marriage_returns/marriages_1919/09697/5517520.pdf` — Robert Daniel and Ellen Kennington, 1919. Would make the Thomas Daniel link proven.
5. `birth_returns/births_1873/03194/2170975.pdf` — Richard Daniel, born 1873 Carrick-on-Suir. Fixes his birth year if the father is Richard of Dowling.
6. `marriage_returns/marriages_1898/10408/5790108a.pdf` — William Daniel and Dora Millar, 1897.
7. `marriage_returns/marriages_1923/09186/5322889.pdf` — Arthur Carr and Mary McCarthy, 1923.
8. `deaths_returns/deaths_1920/05120/4408685.pdf` and `deaths_returns/deaths_1922/05070/4390243.pdf` — the two Kate McCarthy candidates.

Prefix each with `https://www.irishgenealogy.ie/files/civil/`.

# Four marriage register images read (21 Dec 2026)
John supplied the images; they are saved in `tools/research/sources/registers/`. Applied in `registers_read_21dec2026()` with certainty overrides in `certainty.py`.

## 1904 Carrick-on-Suir register, page 205 — two entries, four fathers
Both at Piltown Church, parish of Fiddown.
- **Entry 17, 6 October 1904.** Richard Daniel, full age, bachelor, farmer, of **Dowling, Piltown**, son of **Richard Daniel, farmer**; Eliza Kennington, full age, spinster, of Corloughan, daughter of **Ralph Kennington, farmer**. Witnesses James and Maggie Kennington.
  - **Richard Daniel junior is PROVEN the son of Richard Daniel of Dowling.** His age is given only as "full", so his birth year is still open.
- **Entry 18, 27 October 1904.** James Kennington, full age, bachelor, farmer, of Corloughan, son of **Ralph Kennington, farmer**; Hannah Power, **aged 20**, spinster, of Tobernabrone, daughter of **JOHN POWER, farmer**. Witnesses John Lyndon and Ellie Kennington.
  - **Hannah Power was JOHN's daughter, not William's.** William Power, the 76-year-old head of the 1901 Tobernabrone house, was her grandfather. The enumerator's "daughter" column was the thing that misled us. Her age of 20 fits her birth on 13 July 1884 exactly.
  - John Power and Margaret, William Power, and a probable sister Annie have been added.

## 1919, Piltown — Robert Daniel
Entry 31, **26 November 1919** (a day earlier than the tree had): Robert Daniel, full age, bachelor, farmer, of **Blackbog**, son of **Thos. Daniel, farmer**; Ellen Kennington, of The Avenue, Piltown, daughter of Ralph Kennington. Witnesses **Henry H. Daniels** and M. G. Kennington.
- **Robert is PROVEN the son of Thomas Daniel of Blackbog.** The Henry H. Daniels witness is very probably George's son Henry A. of Raheenarran, so the two Daniel branches were still close.

## 1891, Ballingarry, Co. Tipperary (Callan district) — George Daniel
Entry 26, 15 October 1891: George Daniel, full age, bachelor, farmer, of **Kilmoganny**, son of **HENRY DANIEL, farmer**; Annie E. Switzer, spinster, daughter of **Philip Switzer, farmer**. Witnesses Thomas H. Brown and Hannah Switzer.
- **This overturns the working theory.** George of Raheenarran was **not** a son of James Daniel. He was a son of a Henry Daniel, and the only Henry of that generation in the tree is **Henry Daniel junior (b. about 1810, m. Eliza Deacon 1832, d. 1896)**, who had no children recorded. George is attached to that couple as probable.
- So the Raheenarran Daniels are a **separate branch farming beside James's daughter Sarah**, which fits the Henry Daniel junior DNA already noted on John Daniel of Raheen.
- William Prior Daniel and his brother Michael (b. about 1838) are now likely Henry's sons too, but no register has been read for them.
- Philip Switzer added. The Jane Switzer who visited in 1911 and died in Callan in 1912 aged 80 is probably his widow.

## The fourth image was the wrong one of two
**A record can carry more than one image, and the helper used on 20 Dec only captured the first.** Record cima-2031445 (William Daniel and Hannah Quigley) has **two**: `5654774.pdf` and `5654772.pdf`. The first was read and holds **John Quigley and Elizabeth Jane Ruck, 16 January 1908**, so the entry wanted is on the second.

Full image lists, re-checked 21 Dec 2026:

| Record | Images |
|---|---|
| cima-2031445 William Daniel & Hannah Quigley 1908 | `marriages_1908/10048/5654774.pdf` (John Quigley entry), `marriages_1908/10048/5654772.pdf` (the right one; both read) |
| cima-2146387 William Daniel & Dora Miller 1897 | four images; the entry is on **`marriages_1898/10408/5790112.pdf`** (read 21 Dec 2026) |
| cibi-10721001 Richard Daniel birth 1873 | `birth_returns/births_1873/03194/2170975.pdf` |
| cide-5771080 Kate McCarthy d. 1920 | `deaths_returns/deaths_1920/05120/4408685.pdf` |
| cide-3343910 Kate McCarthy d. 1922 | `deaths_returns/deaths_1922/05070/4390243.pdf` |
| cima-1199566 Arthur Carr & Mary McCarthy 1923 | `marriages_1923/09186/5322889.pdf` |

The three images that were read on 21 Dec (1904, 1891, 1919) each had only one, so those readings stand. Still useful: John Quigley, gardener of **Ballyquin, Carrick-on-Suir**, was a son of **James Quigley, farmer**, and a **Hannah Quigley witnessed**. Ballyquin is in Co. Waterford, matching Hannah's census birthplace, and her brother at Raheenarran was a William Quigley. So her father was probably James Quigley of Ballyquin.

## 1908, Clonegam, Co. Waterford — William Prior Daniel (read 21 Dec 2026, second image)
Entry 86, 25 March 1908, the parish church of Clonegam: **William Prior Daniel, full age, WIDOWER**, farmer, of **Raheenarran, Kilmaganny**, son of **HENRY DANIEL, farmer**; **Hannah Quigley**, spinster, of **Ballyquin, Portlaw**, daughter of **James Quigley, farmer**. By licence, by William W. Flemyng, rector. Witnesses Joseph W. Brown and Florence Gloria Garlick.
- **The same father as George.** George (1891) and William Prior (1908) were brothers, both sons of Henry Daniel, and Michael (63 in 1901) was a third. Both are now attached to Henry Daniel junior and Eliza Deacon.
- **Hannah Quigley is proven** the daughter of James Quigley of Ballyquin, exactly as the John Quigley entry suggested. James Quigley added.
- **Dora Millar was dead by March 1908**, since William is entered as a widower.
- The marriage was in **Waterford, in the bride's parish**, which is why searches of the Kilkenny and Carrick-on-Suir registers never found it.

## Register images are now on the site
All five are in `data/evidence.json` with the images under `media/evidence/`, each linked to the original PDF on irishgenealogy.ie, and attached to the people they name. `certainty.py` reads evidence.json, so they also feed the proven/probable levels.

## 1897, Bagenalstown, Co. Carlow — William Prior Daniel's first marriage (read 21 Dec 2026)
Entry 20, 25 November 1897, parish of Dunleckney: **Wm Prior Daniel, full age, BACHELOR**, farmer, of Raheenarran, Kilmoganny, son of **Henry Daniel, farmer**; **Dora Miller**, spinster, of Dunleckney parish, daughter of **David Miller, farmer**. By licence. Witnesses David Miller and Gertr. Eaton Brown.
- **A third register naming Henry Daniel**, after George's 1891 and William's 1908. The Henry identification no longer rests on a single entry.
- **Her surname is Miller in the register**, for both her and her father; the civil index spells it Millar. Corrected in the tree, with Millar kept as an alternative.
- **David Miller added**, proven as her father.
- William is a **bachelor** here, so 1897 was his first marriage and Dora his first wife.

## Reading register images directly (21 Dec 2026)
The images can now be read without John downloading them. Chrome's own PDF viewer shows these CCITT scans blank, but **pdf.js renders them fine**: load `pdfjs-dist` from a CDN into a page on irishgenealogy.ie, fetch the PDF with credentials, render page 1 to a canvas, scale the canvas to the viewport and screenshot it. Zooming on a row gives a clean, legible crop. This needs the user's approval, because loading a script into the page is blocked by default.

### Kate Dillon: death found
**10 April 1920 at Kilfinane, aged 83, widow, 'shopkeeper widow', of old age.** Entry 221, Kilfinane registrar's district, Kilmallock union. Informant Mary O'Dea (reading uncertain), her mark, present at death; registered 16 April. The occupation, place, age and widowhood all match the shopkeeper of 29 Main Street in 1911.
- **The 1922 candidate is ruled out.** The registrar's certificate at the foot of that page shows the entry belongs to the **Charleville district, Co. Cork**, not Kilfinane. The index's "Kilmallock" is the union, not the registrar's district, which is what misled the search.
- Her age of 55 in the 1901 census stays the odd one out, and is simply wrong.

### James "The Ripper" Kennington: birth confirmed from the original
Entry 375, Piltown register: born **20 March 1873 at Avenue**, son of **Moses Kennington**, farmer, and **Jane Kennington formerly Gamble**; his mother registered it on 18 April. Confirms the date already held, from an original naming both parents.

### The 1873 Richard Daniel is NOT ours
Entry 379 on the same page: Richard, born 15 April 1873 at **Graigavine**, son of **Patrick Daniel, labourer**, and **Kate Daniel formerly Dwyer** — a Roman Catholic labouring family, not the Church of Ireland farmers of Dowling. **Candidate cibi-10721001 is eliminated.** Richard junior's birth is still unfound; the censuses leave it between about 1873 and 1878.

## The Dowling Daniels, and Michael of Raheenarran (21 Dec 2026)
A second reading session, using the same pdf.js method, answered both of the questions left over. The index search that made it possible: there is no GET pagination on irishgenealogy.ie, so sweep **one year at a time** — each year returns under the ten-result page limit.

### Richard Daniel junior: born 22 July 1875 at Dowling
Entry 192, page 587 of the Piltown register. Father **Richard Daniel of Dowling, farmer**; mother **Margaret Daniel formerly LEADER**; informant Ellen Morchan (reading uncertain), her mark, present at birth, Rogerstown; registered 10 August.
- He was entered as 38 in 1911 when he was 35.
- Both other Carrick-on-Suir Richard Daniels of these years have now been read and ruled out: **1873** is the son of Patrick Daniel, labourer, of Graigavine; **1878** (cibi-11257628) the son of Samuel Daniel, labourer, of Avenue.

### Their marriage, and a whole new generation
**Richard Daniel and Margaret Leader, 8 January 1872, Church of Fiddown**, by licence, Church of Ireland, by William Gregory, Rector. Entry 76, page 649.
- Richard, **28** (so born about 1843), bachelor, farmer, of Dowling — **son of PATRICK DANIEL, farmer**.
- Margaret, full age, spinster, of Dowling — **daughter of JOHN NICHOLAS LEADER, DOCTOR**.
- Witnesses **Michael Power and Charlotte Power** — the Power family again, into which Rebecca married in 1893, and whose name Richard gave his daughter Charlotte.

**Patrick Daniel is therefore proven and added.** His death confirms him: entry 294, page 406 — died **19 December 1894 at Dowling, aged 84**, a widower and farmer, of decay and debility; informant **Margaret Daniel, granddaughter**, present at death. That granddaughter is Richard's youngest, born about 1882, so she was twelve. The age that had made the link look doubtful turns out to be exactly what happened.

**John Nicholas Leader, doctor**, is a lead worth following: a doctor's daughter marrying a Dowling farmer cuts across the social grain here, and Leader is a well-recorded Cork and Limerick name. Medical registers, Griffith's Valuation and the Fiddown vestry books are the next places to look.

### Michael Daniel of Raheenarran: the Henry attribution is now closed
**Michael Daniel and Sarah Richardson, 17 November 1860, Church of Fiddown**, entry 50, page 289.
- Michael, full age, bachelor, farmer, of **Raheenarran, parish of Kilmoganny** — **son of HENRY DANIEL, farmer**.
- Sarah, full age, **widow**, of Piltown — daughter of James Clayton, farmer.
- Witnesses **Ralph DEACON** and William Clayton.

All three Raheenarran brothers are now shown by original records to be Henry's sons, and the old idea that they were James Daniel's (1824–1893) can be dropped for good. The Deacon witness also puts that connection in place by 1860, before Henry junior's wife Eliza Deacon appears elsewhere in the tree.

## Still wanted
1. ~~William Daniel and Hannah Quigley~~ — **done 21 Dec 2026.** Would confirm William's father as Henry and settle the third Raheenarran brother.
1. **John Nicholas Leader, doctor** — Margaret's father. Medical registers, Griffith's Valuation, Fiddown vestry books.
2. **Patrick Daniel's wife**, who died before December 1894 and is not yet identified. His own marriage would predate civil registration (he was born about 1810), so the Fiddown parish registers are the route.
3. **Rebecca, Charlotte and Margaret Daniel's births** — none appears under Daniel at Carrick-on-Suir in the year-by-year sweep, so they may be registered under another spelling or in a neighbouring district.
4. **Sarah Richardson's first marriage**, and whether Michael and Sarah had children.

**Note on image URLs:** only the full file path works. The directory on its own, such as `.../marriages_1898/10408/`, returns 403; there is no index page.


## Henry McCarthy's line, Kilfinane (24 Dec 2026)
1911, 84 Main Street (image group 621076): Mary Anne, 50, widow, shopkeeper; sons Henry 28, Thomas 19, Daniel 14, Patrick 10; Birdie, 12, relative, b. Co. Cork. No son John at home. To find: which of the sons was father of the John McCarthy of 'John McCarthy & Sons', and when Thomas P.'s shop passed to that side. Also Ellen's surname: Delane in the tree, but Dillon as an alias and in the 1848 marriage picture. The census data address opens in the cloud browser.

Second look, same day (24 Dec 2026), 1901/1911/1926 indexes in the cloud browser:
- 1901, house 186 (image group 1492461): Ellen 70, widow, mother; Patrick H 51, merchant; Maryanne 40, b. Thomastown; Thomas H 46, brother, merchant, single; sons Henry 15, Thomas 10, Justin 7, Daniel 4; three servants.
- 1901, house 184 (1492459): Patrick J. McCarthy, 39, shopkeeper, and family. Not linked to anyone yet.
- 1926, Main Street (451036): Daniel P 29, Helena 28, mother Marianne 66, brother Patrick 24, daughters Mary 1 and Bridget 0. Thomas, 36, farmer, Bosnetstown (97661). Henry P, 41, boarder, Ballyroe Upper (67843). Justin H, 65, Ballyeagogue (49712).
- Jack MacCarthy's statement (WS 883) calls Justin and D. P. MacCarthy his cousins, so the link does not rest on names alone.
- **'John McCarthy & Sons' is probably the John who died in 1887**: the shop was 'John McCarthy and Son' in 1904 (ev-news-mccarthy-doyle-1904).
- Still to find: how the shop passed from Tom (left 1938) to its present owner, and who the owner's father was. Not Daniel's sons Donal, Liam, John or Justin, who were priests; his sons Tom or Pat are possible. Thomas E.'s son Tommy of Castle Farm (d. 2023) left a sister and a nephew.
- To read: Justin A. McCarthy's statement, WS 659 (could not be opened from here).
