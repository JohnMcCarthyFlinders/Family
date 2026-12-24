"""Draws media/essays/cromwell-map.png, the campaign map for "With Cromwell's Army".
Outline: Natural Earth 1:10m (public domain), from the npm package world-atlas@2, countries-10m.json.
Run from the repo root: python3 tools/essays/map_cromwell.py PATH/TO/countries-10m.json
"""
import json, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt, matplotlib.patheffects as pe
from math import cos, radians
t = json.load(open(sys.argv[1])); sx, sy = t["transform"]["scale"]; tx, ty = t["transform"]["translate"]
def arc(i):
    a = t["arcs"][~i if i < 0 else i]; x = y = 0; o = []
    for dx, dy, *_ in a: x += dx; y += dy; o.append((x*sx+tx, y*sy+ty))
    return o[::-1] if i < 0 else o
plt.rcParams["font.family"] = ["Liberation Sans", "DejaVu Sans"]
halo = [pe.withStroke(linewidth=3.5, foreground="#f4f0e4")]
fig, ax = plt.subplots(figsize=(9.6, 9.4), dpi=125); fig.patch.set_facecolor("#dfe8ea"); ax.set_facecolor("#dfe8ea")
for g in t["objects"]["countries"]["geometries"]:
    if g.get("id") != "372": continue
    for q in (g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]):
        ax.fill(*zip(*[z for i in q[0] for z in arc(i)]), fc="#f4f0e4", ec="#8a8672", lw=1)
R, B, G = "#a4431f", "#2b5a7d", "#2f4a3a"
P = [("Kilkenny", "22–28 March 1650", 52.652, -7.252, R, -9, 3, "right"), ("Gowran", "21 March 1650", 52.629, -7.064, R, 9, 0, "left"),
     ("Leighlinbridge", "19 March 1650", 52.735, -6.976, R, 9, 0, "left"), ("Thomastown", "March 1650", 52.527, -7.137, R, 9, -4, "left"),
     ("Callan", "February 1650", 52.545, -7.391, R, -9, 0, "right"), ("Knocktopher", "November 1649", 52.484, -7.217, R, -9, -8, "right"),
     ("Clonmel", "27 April–18 May 1650", 52.355, -7.704, R, -9, 0, "right"), ("Wexford", "11 October 1649", 52.337, -6.463, R, -9, 0, "right"),
     ("New Ross", "19 October 1649; planters 1651", 52.396, -6.945, B, 9, 0, "left"), ("Carrick-on-Suir", "19 November 1649;\nplanters 1651", 52.346, -7.413, B, -9, 4, "right"),
     ("Waterford", "10 August 1650;\nplanters 1651", 52.259, -7.110, B, 9, -22, "left"), ("Granny Castle", "1650", 52.275, -7.17, R, 2, -22, "right"),
     ("Bennettsbridge", "'John Keneslon', 1659", 52.592, -7.185, G, -9, -4, "right"), ("Rathkieran", "from about 1725", 52.287, -7.235, G, -9, 4, "right")]
for n, d, la, lo, c, dx, dy, ha in P:
    ax.plot(lo, la, "o", ms=9, mfc=c, mec="white", mew=1.4, zorder=3)
    ax.annotate(n, (lo, la), (dx, dy), textcoords="offset points", ha=ha, va="bottom", fontsize=13, color="#26302a", zorder=5, path_effects=halo)
    ax.annotate(d, (lo, la), (dx, dy), textcoords="offset points", ha=ha, va="top", fontsize=10, color="#5d5a4a", zorder=4, path_effects=halo, linespacing=1.05)
for c, l in [(R, "Taken by Cromwell's army"), (B, "Taken, then named for planters in 1651"), (G, "Later places in this essay")]: ax.plot([], [], "o", ms=9, mfc=c, mec="white", label=l)
ax.legend(loc="upper right", fontsize=11.5, frameon=True, facecolor="white", edgecolor="none", framealpha=.9)
k = 1/(111.32*cos(radians(52.4))); x0 = -6.72; ax.plot([x0, x0+20*k], [52.10, 52.10], color="#26302a", lw=2); ax.text(x0+10*k, 52.107, "20 km", ha="center", fontsize=11)
ax.set_xlim(-8.02, -6.28); ax.set_ylim(52.03, 52.83); ax.set_aspect("auto"); ax.axis("off"); fig.subplots_adjust(0, 0, 1, 1)
W = (8.02-6.28)*cos(radians(52.4)); fig.set_size_inches(9.6*W/W, 9.6*(52.83-52.03)/W)
fig.savefig("media/essays/cromwell-map.png", facecolor=fig.get_facecolor())
