"""Make oak/initials.js: the shape of each capital in Uncial Antiqua, and the ring of red dots round it.

Run only if the lettering changes:  pip install fonttools brotli shapely;  python3 tools/oak_initials.py
"""
import json, os
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from shapely.geometry import Polygon
from shapely.ops import unary_union

O = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "oak")
f = TTFont(O + "/fonts/uncial-antiqua-latin-400-normal.woff2")
gs, cmap, upm = f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm
K, OFF, STEP = 100 / upm, 7.5, 5.6


def rings(glyph):
    pen = DecomposingRecordingPen(gs); glyph.draw(pen); out, cur, at = [], [], (0, 0)
    for op, a in pen.value:
        if op == "moveTo": cur = [a[0]]
        elif op == "lineTo": cur.append(a[0])
        elif op == "qCurveTo":
            pts, p0 = list(a), cur[-1]
            for i in range(len(pts) - 1):
                c = pts[i]; e = pts[-1] if i == len(pts) - 2 else ((c[0] + pts[i + 1][0]) / 2, (c[1] + pts[i + 1][1]) / 2)
                cur += [((1 - t) ** 2 * p0[0] + 2 * t * (1 - t) * c[0] + t * t * e[0], (1 - t) ** 2 * p0[1] + 2 * t * (1 - t) * c[1] + t * t * e[1]) for t in [k / 8 for k in range(1, 9)]]; p0 = e
        elif op == "curveTo":
            p0, (b, c, e) = cur[-1], a
            cur += [tuple((1 - t) ** 3 * p0[j] + 3 * t * (1 - t) ** 2 * b[j] + 3 * t * t * (1 - t) * c[j] + t ** 3 * e[j] for j in (0, 1)) for t in [k / 10 for k in range(1, 11)]]
        elif op in ("closePath", "endPath") and len(cur) > 2: out.append([(x * K, -y * K) for x, y in cur])
    return out


res = {}
for ch in "ABCDEFGHIJKLMNOPQRSTUVWXYZ":
    g = gs[cmap[ord(ch)]]
    sp = SVGPathPen(gs, ntos=lambda v: f"{v:.1f}".rstrip("0").rstrip(".")); g.draw(TransformPen(sp, (K, 0, 0, -K, 0, 0)))
    ring = unary_union([Polygon(r).buffer(0) for r in rings(g)]).buffer(OFF).simplify(.15)
    dots = []
    for poly in getattr(ring, "geoms", [ring]):
        e = poly.exterior; n = max(8, round(e.length / STEP)); dots += [[round(v, 1) for v in e.interpolate(i / n, normalized=True).coords[0]] for i in range(n)]
    x0, y0, x1, y1 = ring.bounds
    res[ch] = {"d": sp.getCommands(), "o": dots, "b": [round(v, 1) for v in (x0 - 2, y0 - 2, x1 - x0 + 4, y1 - y0 + 4)]}
open(O + "/initials.js", "w").write("/* Made by tools/oak_initials.py */\nexport const INITIALS = " + json.dumps(res, separators=(",", ":")) + ";\n")
print(os.path.getsize(O + "/initials.js"), "bytes")
