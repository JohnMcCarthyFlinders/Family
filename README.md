# McCarthy Family Tree

A bespoke viewer for the McCarthy Family Tree, exported from Ancestry as GEDCOM.

**Live site:** https://johnmccarthyflinders.github.io/Family/

## Views
- **Person** – life events with sources, parents, spouses, children, siblings, and relationship to the home person
- **Tree chart** – hourglass chart (ancestors left, descendants right); click to re-centre, drag/scroll to pan and zoom
- **Lifespans** – every person with a known birth year on a single time axis
- **Surnames**, **Places**, **Sources** – indexes into the tree

## Updating the data
1. On Ancestry: Trees → Tree settings → Export tree → download the GEDCOM zip.
2. Unzip it and run:
   ```
   python3 tools/gedcom2json.py "McCarthy Family Tree.ged" data/tree.json
   ```
3. Commit and push `data/tree.json`.

Photos, attached media and notes are not included in Ancestry's GEDCOM export, so only media titles appear.
