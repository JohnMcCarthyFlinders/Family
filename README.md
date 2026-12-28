# McCarthy Family Tree

A bespoke viewer for the McCarthy Family Tree, exported from Ancestry as GEDCOM.

**Live site:** https://johnmccarthyflinders.github.io/Family/
**The illustrated site (same data, three addresses):**
- https://johnmccarthyflinders.github.io/Family/kennington/ : The Irish Kennington family tree
- https://johnmccarthyflinders.github.io/Family/mccarthy/ : The McCarthy family tree
- https://johnmccarthyflinders.github.io/Family/oak/ : both together (John's own)

## The illustrated site (`oak/`, `kennington/`, `mccarthy/`)
It has no data of its own: it reads `data/` and `media/`, so a correction shows on both sites after one publish. Same password and same `#/person/<id>` addresses as the original. The two families hardly know each other, so **each family's tree has its own name, opening, landscape, stories and data file, and does not mention the other**. `kennington/index.html` and `mccarthy/index.html` are one small page each that says which tree it is (`data-side`); everything else is shared in `oak/`. Links with `?side=` still work.

| File | What it does |
|---|---|
| `core.js` | the three trees' names, password gate, reading the data, relationships, places |
| `layout.js` | works out where each person goes on the oak, from the data |
| `lands.js` | the three landscapes and the home places in the opening (add or change a stop here) |
| `world.js`, `minis.js` | draw the land, sky, oak and small buildings (three.js) |
| `shade.js` | light, air and materials: sun, sky, cloud, water, stone, slate, thatch, bark, leaves |
| `post.js` | the camera's eye: focus, glow, sunbeams, film colour (dropped by itself on slow devices) |
| `weave.js` | the three-strand plait on the title cards and page header |
| `oak.js` | the opening film (plays by itself once a visit, with a Skip button), camera, labels, touch and mouse |
| `chart.js`, `tidy.js` | the simple tree (a plain chart, evenly spaced; also what a device without 3D gets). It fills the screen and moves like a map (`roam`): drag, wheel, pinch, arrow keys, overview; the page itself never scrolls there. Behind it is `land/knockroe.webp`, the Knockroe passage tomb darkened to dusk (Sarahwalshireland, Wikimedia Commons, CC BY-SA 4.0: keep the credit in the "Line colours" panel and at the foot). The boxes grow with "Larger text". And the spacing it shares with the roots |
| `app.js`, `style.css` | the pages, windows and look |
| `maps.js` | the old maps on people's pages (tiles from the National Library of Scotland, loaded by the visitor's browser) |
| `land/`, `audio/` | printed map, satellite picture and heights (made by `tools/land/bake.py`, then `tools/land/land.py`; the satellite pictures are EOxCloudless 2023, CC BY-NC-SA 4.0, so keep the site non-commercial and keep the credit at the foot of the page) and the opening music (written for the site: `tools/land/music.py`) |
| `initials.js` | dotted capitals, made by `tools/oak_initials.py` |

No build step. Text is never smaller than 12 pt (16 px). `lib/three.min.js` is three.js 0.188 cut down with esbuild to the parts `world.js` imports: to use another part, rebuild it.
**The map (`oak/atlas.js`, `#/map`, `#/map/<lat,lon>`, `#/map/<person id>` to follow one life).** The original map's records and rules, on the real shape of the land, drawn with MapLibre (`oak/lib/maplibre*`, 6.23.1, BSD). Everything it shows comes live from free services with no key: Sentinel-2 pictures (EOX), closer pictures from zoom 12 (Esri World Imagery; to do without them, delete the `near` source and layer), heights (AWS Terrain Tiles), old maps of the 1840s, 1900 and the 1940s (National Library of Scotland), townlands (Tailte Éireann) and archaeological monuments with the Survey's notes (National Monuments Service), the last two CC BY 4.0 and Republic of Ireland only. If a service is down the rest still works, and the list of places needs none of them. The original site's map is untouched.

`tools/publish.py` copies the folders and adds `oak/data/*.bin` (the data compressed, then encrypted).

## Views
- **Person** – life events with sources, parents, spouses, children, siblings, and relationship to the home person
- **Tree chart** – hourglass chart (ancestors left, descendants right); click to re-centre, drag/scroll to pan and zoom
- **Lifespans** – every person with a known birth year on a single time axis
- **Surnames**, **Places**, **Sources** – indexes into the tree

## Biographies and cards
- `data/research.json` – researched biographies for direct ancestors, with links to the original 1901/1911 census returns (National Archives of Ireland) and "worth checking" notes where the tree conflicts with records.
- `data/places.json` – places with short descriptions and credited Wikimedia Commons photographs.
- Everyone else gets a short summary written from the tree's own entries; people who may be living get none.
- Click a person in the chart or lifespans, ❐ on a family chip, or 📍 on a place to pin a card. Cards stay until closed (×), and can be tiled or lined up side by side.

## Family photographs
`media/` holds 94 photographs, portraits, headstones and document scans from the family's Ancestry gallery (resized to 1400 px, with thumbnails in `media/thumb/`), and `data/media.json` links each to the people it shows. `tools/media2json.py` builds them from an Ancestry media zip. It leaves out a Find a Grave photo, a church logo and two screenshots of other websites, and merges identical images attached to several people.

## Sharing one side of the family

The **Share a side** button in the header gives two extra links:

- `?side=paternal`: John's father's side (McCarthy, Kickham, Fitzgerald and their relatives)
- `?side=maternal`: John's mother's side (Kennington, Carr, Daniel and their relatives)

A side link loads filtered copies of the data from `data/paternal/` or `data/maternal/`, so the people, map, tree chart, sources and record captures all show that side only, and the share button is hidden. The plain address is the master link to the whole tree. These copies are a convenience for sharing, not a privacy barrier: the full data is still in this public repository.

Rebuild order after any change: `tools/gedcom2json.py`, then the research and evidence scripts, then `python3 tools/sides.py`.

## Visitors' information ("Add what you know")

Every person's entry has a button that opens a short form. It writes an email in the visitor's own mail app; the site itself sends and stores nothing. The address comes from the `CONTACT_EMAIL` repository secret, which `tools/publish.py` encrypts into the published copy, so it is never in this repository. Without the secret the button does not appear. To test locally, make `data/contact.json` with `{"email": "test@example.com"}`; git ignores it.

## Records seen (screen captures)

Some person pages have a **Records seen** section: screen captures of the index entries (FamilySearch, irishgenealogy.ie) that the biography rests on, each linked to the original record. They are kept in `media/evidence/` and listed in `data/evidence.json` (same fields as `data/media.json`, plus `url` and `via`).

## Map

The map colours places by religion by default (Church of Ireland / England, Catholic, both, or not known), with a switch back to surnames. Religion comes from `data/religion.json`, built by `tools/religion.py` when the tree is rebuilt. Each person is marked as recorded (census, church marriage, clergy post), inferred from close family, or assumed by period. Religion is never shown for people who may be living, and is only inferred for people born before the 1911 census.
`data/geo.json` holds coordinates for every place name in the tree (geocoded with OpenStreetMap's Photon and Nominatim services). Places that could only be located at parish or county level are marked approximate and drawn as dashed circles. Pinned people's life paths are drawn as numbered lines.

## Corrections
`tools/corrections.py` fixes errors in the Ancestry tree each time the data is rebuilt: merging duplicate people, removing a wrong parent link and a wrong marriage, detaching Australian records from an Irish couple, and dropping an impossible death date. Every change is listed on the affected person's page under "Tidied in this viewer". The Ancestry tree itself is unchanged.

## Updating the data
1. On Ancestry: Trees → Tree settings → Export tree → download the GEDCOM zip.
2. Unzip it and run:
   ```
   python3 tools/gedcom2json.py "McCarthy Family Tree.ged" data/tree.json
   python3 tools/media2json.py "McCarthy Family Tree.ged" photos.zip   # optional, rebuilds media/
   ```
3. Commit and push `data/tree.json`.

Photos, attached media and notes are not included in Ancestry's GEDCOM export, so only media titles appear.

## Family-held research used in the biographies

Some biographies and corrections draw on research held by the family. The documents themselves are not published here. Each is cited by title on the people it supports:

- F. Fitzsimons & R. Somerville-Woodward, *Report on the Kennington Family* (2005), and Tony Kennington, *The First Irish Kenningtons* (2025): the 17th–18th century Lincolnshire, Yorkshire and Kerry Kenningtons.
- Fiddown, Piltown and Clonmore parish register extracts and a typed Kennington chronology (1770s–1906): Piltown Kennington baptisms, marriages and burials. The dates in burial lists are burial dates.
- Valerie Daniels, *Descendants of James Daniel* (2023): the Daniel and Carr families of Kilmoganny.

Corrections based on these sources are listed under "Tidied in this viewer" on each person's page, and they are re-applied by `tools/register_fixes.py`.
