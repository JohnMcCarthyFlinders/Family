"""Draws media/essays/fenians-map.png, the sketch map for "Fenians and Volunteers".
Outline: Natural Earth 1:10m (public domain), from the npm package world-atlas@2, countries-10m.json.
Run from the repo root: python3 tools/essays/map_fenians.py PATH/TO/countries-10m.json
"""
import json, sys
import matplotlib; matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager as fm
from math import cos, radians
t = json.load(open(sys.argv[1])); sx, sy = t["transform"]["scale"]; tx, ty = t["transform"]["translate"]
def arc(i):
    a = t["arcs"][~i if i < 0 else i]; x = y = 0; o = []
    for dx, dy, *_ in a: x += dx; y += dy; o.append((x*sx+tx, y*sy+ty))
    return o[::-1] if i < 0 else o
g = next(q for q in t["objects"]["countries"]["geometries"] if q.get("id") == "372")
polys = g["arcs"] if g["type"] == "MultiPolygon" else [g["arcs"]]
import matplotlib.patheffects as pe
plt.rcParams["font.family"] = ["Lato", "PT Sans", "Liberation Sans", "DejaVu Sans"]
halo = [pe.withStroke(linewidth=3.5, foreground="#f4f0e4")]
fig, ax = plt.subplots(figsize=(9.6, 8.13), dpi=125); fig.patch.set_facecolor("#dfe8ea"); ax.set_facecolor("#dfe8ea")
for p in polys:
    r = [q for i in p[0] for q in arc(i)]; ax.fill(*zip(*r), fc="#f4f0e4", ec="#8a8672", lw=1)
G, R, B = "#2f4a3a", "#a4431f", "#2b5a7d"
P = [("Kilfinane", 52.3533, -8.4697, R, -8, 4, "right"), ("Kilmallock", 52.3997, -8.5767, R, -8, 4, "right"), ("Dromkeen", 52.554, -8.391, R, 8, 3, "left"),
     ("Ballylegan", 52.187, -8.356, R, -8, -10, "right"), ("Kilclooney Wood", 52.2836, -8.3827, B, 9, -3, "left"),
     ("Killeagh and Ballycarnane", 51.9428, -7.9928, B, -4, 10, "center"), ("Castlemartyr", 51.9125, -8.0531, B, -22, -21, "center"), ("Midleton", 51.9153, -8.1806, B, -8, 3, "right"),
     ("Ballymacoda", 51.8919, -7.9402, B, 10, -3, "left"), ("Mullinahone", 52.5126, -7.5051, G, 8, 3, "left"), ("Cahir", 52.3747, -7.9266, G, 8, 3, "left"),
     ("Kinsale", 51.7058, -8.5306, G, -9, 4, "right")]
for n, la, lo, c, dx, dy, ha in P:
    ax.plot(lo, la, "o", ms=8, mfc=c, mec="white", mew=1.4, zorder=3)
    ax.annotate(n, (lo, la), (dx, dy), textcoords="offset points", ha=ha, fontsize=13, color="#26302a", zorder=4, path_effects=halo)
for n, la, lo, h in [("Limerick", 52.664, -8.627, 1), ("Cork", 51.898, -8.473, -1), ("Waterford", 52.259, -7.11, -1)]:
    ax.plot(lo, la, "s", ms=5, color="#8a8672"); ax.annotate(n, (lo, la), (7*h, 3), textcoords="offset points", ha="left" if h > 0 else "right", fontsize=11.5, color="#6d6a58", path_effects=halo)
for c, l in [(B, "1867, the O'Neills"), (R, "1916 to 1921, Jack MacCarthy"), (G, "Other places in the story")]: ax.plot([], [], "o", ms=8, mfc=c, mec="white", label=l)
ax.legend(loc="lower right", fontsize=12, frameon=True, facecolor="white", edgecolor="none", framealpha=.9)
k = 1/(111.32*cos(radians(52.2))); x0 = -9.2; ax.plot([x0, x0+20*k], [51.6, 51.6], color="#26302a", lw=2); ax.text(x0+10*k, 51.615, "20 km", ha="center", fontsize=11.5)
ax.set_xlim(-9.3, -6.95); ax.set_ylim(51.52, 52.74); ax.set_aspect(1/cos(radians(52.2))); ax.axis("off"); fig.subplots_adjust(0, 0, 1, 1)
fig.savefig("media/essays/fenians-map.png", facecolor=fig.get_facecolor())
