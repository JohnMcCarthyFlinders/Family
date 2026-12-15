# Handover: next chat (Family Tree 5), written 15 Dec 2026

Repo: JohnMcCarthyFlinders/Family, cloned at `/home/claude/family` (add it with add_repo if the clone is missing). Ancestry tree: "McCarthy Family Tree", id 195534832, ancestry.com.au. Read `tools/research/README.md` first (pipeline, John's rules, row tracker, Ancestry notes), then `HANDOVER_gen5_Carr.md` (workflow and site tips that still apply) and `TODO_later.md` (Ireland-trip archive work and websites to recheck).

## First task: the AncestryDNA parent split has arrived (DONE 15 Dec 2026. The ThruLines check is done too: all 36 potential ancestors went through, and the results are in README under 'ThruLines check (15 Dec 2026)'. Nothing was added to the Ancestry tree, because nothing reached probable. The one new name worth chasing is Patrick Daniel, 1810-1894.)
John reports the "By parent" results (maternal/paternal, and possibly grandparent) are now available. Not yet looked at, and nothing about it is logged.
1. Open ancestry.com.au/dna, then the DNA summary and the "By parent" tab (DNA test id F4D95F27-8D5B-480C-8468-A9A002846DCF). Read the ethnicity regions per side; Origins was also being reprocessed with SideView, so the old figures (Leinster 47%, Munster 24%, 12 regions) may have changed.
2. Record the result in the README DNA-status line and in `tools/research/research_gen5.py` where useful. Do not record any DNA match names.
3. Use it as a sanity check on the paternal/maternal split in `tools/sides.py`. Treat it as a weak, regional signal, not proof of any link.
4. ThruLines: done on 15 Dec 2026, all 36 checked against records and against whether any match descends outside John's own line. See README. What is left from it: trace Patrick Daniel (1810-1894) in the Carrick-on-Suir and Callan civil registers, and read the Killeagh marriage register for Edmund O'Neill (TODO_later.md).

## Standing rules (unchanged)
- Commit as John McCarthy: `git -c user.name="John McCarthy" -c user.email="john.mccarthy@flinders.edu.au"`. `git pull --rebase` before pushing to main (`git -c push.negotiate=true push -q origin HEAD:main`). Do not republish gh-pages; John runs `publish.py` himself with the family password, so the online site only updates when he does.
- Never sign in or type passwords; no CAPTCHA workarounds; Ancestry at human pace; ask before deleting on Ancestry.
- The site and Ancestry must carry the same entries. Anything added to one goes to the other.
- Add record images to the relevant site entries (`data/evidence.json`, `media/evidence/` plus `thumb/`).
- Three certainty levels: proven (dark green), probable (bright green), tentative/needs verification (orange). Log every search in each person's `searched` list so nothing is repeated.
- Give John URLs plus specific details whenever he must check a record himself. He has no RootsIreland login, and the NAI wills calendar and the Abbeyleix CoI register are not available to him.
- Save in-person archive work for his possible Ireland trip in `TODO_later.md`.

## State at end of this chat
- Site certainty counts: proven 166, probable 94, tentative 333. Latest commit before this note: "DNA status and ThruLines note".
- Hint sweep done for direct ancestors (1,097 hints; only Rose Deacon's 1825 licence and the 1926 census for Robert Gerald McCarthy were new). Edmund O'Neill's parents (Philip O'Neill and Catherine Henebry, Ferry, Aghada, b. 30 Sep 1810) and Catherine Rice's (Richard Rice and Bridget Healy, Callan) are logged as leads only, not added as parents.
- Warren line: William Warren (father of Mary Carr née Warren) held Curraghacronacon and Stewartsgrove in 1842/1850. He is tentatively attached to John Warren of Lisbigny and Elizabeth Power (Le Poer) from Rev. Thomas Warren's 1902 genealogy; Thomas Warren is John's father (probable). Mary Warren's mother is still unknown.
- Daniel line: John Daniel d. 14 Feb 1864 at Raheen aged 82 (so b. about 1782); the link to Henry Daniel (b. about 1775) is tentative because of the age conflict. His wife is tentatively named Mary (d. 13 Aug 1864 Ballycahane, Portlaw district, aged 72).
- Boyle line: Edward Boyle, probably the Carrickshock sub-constable (probable); wife unknown. Waiting on John for the 1858 Boyle-Jaques marriage register image (Fiddown; father's occupation and witnesses).
- Carr mother (wife of Henry Carr sr) unknown; blocked on the Abbeyleix CoI register.
- Ancestry ids: O'Neill 262820606033, Byrne 262553311260, Fitzgerald 262553311972, Rice 262557481475, Quaid 262821483916, Mara 262820610814, Flyn 262822010693, William Warren 262820583710, John Daniel 262553837161.

## Next steps, in order
1. Parent split and ThruLines: both done 15 Dec 2026. Next from them: Patrick Daniel in the civil registers, then the Killeagh marriage register.
2. Look for Edmund O'Neill's (Aghada, about 1810) and Catherine Rice's (Callan, about 1806) baptisms in the National Library parish registers (registers.nli.ie).
3. Start the 4x great-grandparent row, or return to the blocked mothers (Carr, Warren, Daniel, Boyle) once a new source is available.
4. Optional: add Edward Boyle's Roll of Honour link to Ancestry for parity; upload record images to the Ancestry gallery (offered, not done).
5. Remind John to run `publish.py` when he wants the live site updated.

## Practical notes
- Claude in Chrome: new tab each session; load the tools in one ToolSearch call. irishgenealogy.ie death PDFs render blank, so ask John for screenshots. Don't loop `fetch()` over many Ancestry pages.
- Regenerate after data changes: `python3 tools/research/research_gen5.py` (prints "applied"), `python3 tools/certainty.py`, `python3 tools/sides.py`.
