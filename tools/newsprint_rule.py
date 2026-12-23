"""The 70-year rule for newspaper pictures (John McCarthy, 23 Dec 2026).

A picture of newsprint (a cutting or a press photograph) is shown on the site only if the paper is
at least 70 years old. A newer one keeps its entry, with the title, date, summary and link to the
page, but its picture is moved out of media/ into withheld/newsprint/, which is never published.

    python3 -I tools/newsprint_rule.py          apply the rule (also brings back pictures that have come of age)
    python3 -I tools/newsprint_rule.py --check  change nothing; fail if the rule is broken

Run it after adding a cutting, and before sides.py. Newsprint is any record whose id starts
ev-news- or ev-oih- (death notices republished by the Kilfinane society), or that has "newsprint": true.
"""
import datetime, json, os, shutil, sys

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CUT = datetime.date.today().year - 70          # in 2026, papers of 1956 and earlier may be shown
STORE = "withheld/newsprint"
is_news = lambda e: bool(e["id"].startswith(("ev-news-", "ev-oih-")) or e.get("newsprint"))
too_new = lambda e: is_news(e) and (e.get("year") or 9999) > CUT


def main():
    os.chdir(ROOT)
    raw = open("data/evidence.json", encoding="utf-8").read()
    E = json.loads(raw)
    if "--check" in sys.argv:
        bad = [e["id"] for e in E if too_new(e) and (not e.get("held") or os.path.exists(e["file"]) or os.path.exists(e["thumb"]))]
        if bad:
            sys.exit(f"Newspaper pictures less than 70 years old are still on show: {bad[:5]} (run tools/newsprint_rule.py)")
        print(f"newsprint rule: {sum(is_news(e) for e in E)} cuttings, {sum(bool(e.get('held')) for e in E)} withheld as newer than {CUT}")
        return
    n = back = 0
    for e in E:
        if not is_news(e):
            continue
        pairs = [(e["file"], f"{STORE}/{os.path.basename(e['file'])}"),
                 (e["thumb"], f"{STORE}/thumb/{os.path.basename(e['thumb'])}")]
        if too_new(e):
            for a, b in pairs:
                if os.path.exists(a):
                    os.makedirs(os.path.dirname(b), exist_ok=True); shutil.move(a, b)
            n += not e.get("held"); e["held"] = True
        elif e.get("held"):
            for a, b in pairs:
                if os.path.exists(b):
                    shutil.move(b, a)
            del e["held"]; back += 1
    json.dump(E, open("data/evidence.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1 if raw.startswith("[\n {") else None)
    print(f"withheld {n} newly, brought back {back}; showing newsprint up to {CUT}")


if __name__ == "__main__":
    main()
