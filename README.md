# McCarthy Family Tree

A bespoke viewer for the McCarthy Family Tree, exported from Ancestry as GEDCOM.

**Live site:** https://johnmccarthyflinders.github.io/Family/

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

## Updating the data
1. On Ancestry: Trees → Tree settings → Export tree → download the GEDCOM zip.
2. Unzip it and run:
   ```
   python3 tools/gedcom2json.py "McCarthy Family Tree.ged" data/tree.json
   ```
3. Commit and push `data/tree.json`.

Photos, attached media and notes are not included in Ancestry's GEDCOM export, so only media titles appear.
