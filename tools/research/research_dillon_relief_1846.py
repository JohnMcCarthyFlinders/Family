"""The Kilfinane Relief Fund subscription list, Limerick Chronicle, 23 May 1846, sent by John on
2 January 2027. "Mr. John Dillon" gave a pound. Run once from the repo root."""
import json

D = "IDILLONJOHN1834"
EID = "ev-dillon-kilfinane-relief-fund-1846"
LAB = ("Kilfinane Relief Fund subscription list, Limerick Chronicle, Saturday 23 May 1846, page 1: "
       "\u201cMr. John Dillon, \u00a31 0s 0d\u201d")

E = "data/evidence.json"
ev = json.load(open(E, encoding="utf-8"))
if not any(x["id"] == EID for x in ev):
    ev.append({
        "id": EID,
        "file": "media/evidence/dillon-kilfinane-relief-fund-1846.jpg",
        "thumb": "media/evidence/thumb/dillon-kilfinane-relief-fund-1846.jpg",
        "title": "Kilfinane Relief Fund subscription list, 23 May 1846",
        "cat": "newspaper",
        "date": "23 May 1846",
        "place": "Kilfinane, Limerick, Ireland",
        "desc": ("\u201cKilfinane Relief Fund. The Committee gratefully acknowledge the receipt of the "
                 "following sums\u201d, headed by the Misses Gascoigne with \u00a3100 and Trinity College, "
                 "Dublin. \u201cMr. John Dillon\u201d gave a pound, in the last lines of the column, among "
                 "the townspeople who gave a pound or ten shillings each. Michael and Jeremiah M\u2018Carthy "
                 "are in the same part of the list."),
        "year": 1846,
        "people": [D],
        "prim": [D],
        "w": 650,
        "h": 1757,
        "url": "",
        "via": ("Limerick Chronicle, Saturday 23 May 1846, page 1; the cutting John sent on 2 January 2027."),
    })
json.dump(ev, open(E, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

F = "data/research.json"
R = json.load(open(F, encoding="utf-8"))
r = R[D]
PARA = ("In May 1846, the first spring of the famine, the Kilfinane Relief Fund published what it had taken "
        "in, and \u201cMr. John Dillon\u201d is down for a pound. The list runs from the Misses Gascoigne's "
        "\u00a3100 and Trinity College, Dublin, at the head to the townspeople at the foot, giving a pound or "
        "ten shillings each, and that is where he appears. The \u201cMr.\u201d puts him among the shopkeepers "
        "and tradesmen rather than the gentry, which fits a man whose daughter married into the McCarthys' "
        "business in Main Street ten years later. No other John Dillon of the right age is known at Kilfinane "
        "then, his own son John being a boy of eight, so this is very probably him, though the list gives no "
        "address to prove it. A pound was a good week's wages for a labourer, and it was given in the months "
        "when the second failure of the potato was still to come.")
if PARA not in r["bio"]:
    r["bio"] = r["bio"].rstrip() + "\n\n" + PARA
if not any(x.get("label") == LAB for x in r["records"]):
    r["records"].append({"label": LAB, "url": ""})
for c in [
    "Read the rest of the Kilfinane Relief Fund lists in the Limerick Chronicle through 1846 and 1847: a "
    "second subscription, or a place on the committee, would settle which John Dillon this was and what he "
    "did in the town.",
    "Look for him in Griffith's Valuation of Kilfinane and in the tithe book: an address would tie the "
    "subscriber to the family in the parish register.",
]:
    if c not in r["checks"]:
        r["checks"].append(c)
json.dump(R, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)

T = "data/tree.json"
d = json.load(open(T, encoding="utf-8"))
p = d["people"][D]
NOTE = ("Limerick Chronicle, 23 May 1846: \u201cMr. John Dillon\u201d gave \u00a31 to the Kilfinane Relief "
        "Fund. Very probably this John Dillon, though the list gives no address.")
if not any(e.get("note") == NOTE for e in p["events"]):
    p["events"].append({"type": "EVEN", "label": "Gave to the Kilfinane Relief Fund", "date": "May 1846",
                        "sort": [1846, 5, 0], "place": "Kilfinane, Limerick, Ireland", "note": NOTE})
json.dump(d, open(T, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("done")
