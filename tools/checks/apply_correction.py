"""Run ONE new run-once function from tools/corrections.py on data/tree.json.

    python3 tools/checks/apply_correction.py henry_line_24dec2026

Adds any notes and log lines that are not there yet. Do not run an old function again: it has been applied.
"""
import json, os, sys
T = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, T)
import corrections as C
if len(sys.argv) != 2 or not callable(getattr(C, sys.argv[1], None)): sys.exit(__doc__)
F = os.path.join(os.path.dirname(T), "data", "tree.json")
d = json.load(open(F, encoding="utf-8"))
getattr(C, sys.argv[1])(d)
for k, v in C.NOTES.items():
    for n in v:
        if n not in d["notes"].setdefault(k, []): d["notes"][k].append(n)
d["corrections"] += [x for x in C.LOG if x not in d["corrections"]]
json.dump(d, open(F, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
