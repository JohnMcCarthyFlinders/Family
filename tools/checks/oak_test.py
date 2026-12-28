"""See and test the illustrated site without the internet (the workspace cannot reach the map services).

  pip install --break-system-packages playwright numpy pillow     # and: playwright install chromium, if it is missing
  python3 tools/checks/oak_test.py look kennington 1500x900 "go:#/chart/IKENAL" "place:Blackbog" "tap:[data-sites]" "js:document.title"
  python3 tools/checks/oak_test.py tree          # the simple tree used with a mouse, keys and touch

`look` opens a tree (oak, kennington or mccarthy), takes each step in turn and saves a picture after it: /tmp/oak/<tree>-<n>.png.
Steps: go:<address hash>, tap:<selector>, js:<code>, type:<text>, place:<name> (chooses a place on the map page; go:#/map first).
The hills, aerial pictures and old maps are stand-ins; townlands and monuments are a few real ones around Blackbog.
Two 404s for data/*.enc or contact.json are normal: those files exist only on the published site."""
import functools, http.server, io, json, math, os, re, sys, threading
import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); OUT = "/tmp/oak"; os.makedirs(OUT, exist_ok=True)

class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
Quiet.extensions_map = {**Quiet.extensions_map, ".js": "text/javascript", ".mjs": "text/javascript"}
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT)); threading.Thread(target=srv.serve_forever, daemon=True).start(); URL = f"http://127.0.0.1:{srv.server_port}/"

def picture(a, kind="PNG"): b = io.BytesIO(); Image.fromarray(a.astype(np.uint8)).save(b, kind); return b.getvalue()
def ground(z, x, y):      # longitude and latitude of every pixel of a map tile
    u, v = np.meshgrid((x + (np.arange(256) + .5) / 256) / 2 ** z, (y + (np.arange(256) + .5) / 256) / 2 ** z); return u * 360 - 180, np.degrees(np.arctan(np.sinh(math.pi * (1 - 2 * v))))
def heights(z, x, y):
    lo, la = ground(z, x, y); h = 60 + 90 * (np.sin(lo * 40) * np.cos(la * 55) + 1) + 560 * np.exp(-((lo + 7.563) ** 2 * 900 + (la - 52.43) ** 2 * 2400)) + 32768; return picture(np.dstack([h // 256, h % 256, (h % 1) * 256]))
def fields(z, x, y, old=False):
    lo, la = ground(z, x, y); n = (np.floor(lo * 260) * 7 + np.floor(la * 420) * 13) % 5; edge = ((lo * 260) % 1 < .04) | ((la * 420) % 1 < .04)
    a = np.dstack([226 - n * 3, 208 - n * 3, 170 - n * 3]) if old else np.dstack([60 + n * 14, 98 + n * 9, 52 + n * 6]); a[edge] = (110, 92, 70) if old else (34, 52, 30); return picture(a)
TOWNS = [("90329", "BLACKBOG", "An Mhóin Dubh", 1721028, "6810,4195 6732,4183 6672,4233 6651,4259 6644,4287 6947,4250 6983,4174 6810,4195"), ("91321", "RAHEENARRAN", "Ráth an Fhearainn", 1657522, "6943,4258 6947,4250 6691,4284 6699,4319 6730,4351 6700,4357 6689,4366 6690,4390 6847,4371 6873,4351 6943,4258"), ("90381", "BROWNMOUNTAIN", "An Sliabh Donn", 541836, "6944,4122 6834,4137 6810,4195 6958,4178 6946,4161 6944,4122")]
SITES = [("KK035-016----", "RAHEENARRAN", "Moated site", -7.3173, 52.42866, "The Archaeological Survey of Ireland (ASI) is in the process of providing information on all monuments."), ("KK035-015----", "RAHEENARRAN", "Burnt mound", -7.31918, 52.4282, "Situated beside a small stream.\n\nCompiled by: Mary Tunney"), ("KK035-098----", "BLACKBOG", "Standing stone", -7.30819, 52.42524, "")]
def features(u):
    if "SMROpen" in u:
        one = "SMRS%3D" in u or "SMRS=" in u; return [{"type": "Feature", "geometry": None if one else {"type": "Point", "coordinates": [x, y]}, "properties": {"WEB_NOTES": n, "WEBSITE_LINK": "https://heritagedata.maps.arcgis.com/"} if one else {"SMRS": s, "TOWNLAND": t, "MONUMENT_CLASS": k}} for s, t, k, x, y, n in SITES if not one or s in u]
    return [{"type": "Feature", "properties": {"TD_ID": i, "ENGLISH": e, "GAEILGE": g, "COUNTY": "KILKENNY", "AREA": a}, "geometry": {"type": "Polygon", "coordinates": [[[int(c.split(",")[0]) / 1e4 - 8, int(c.split(",")[1]) / 1e4 + 52] for c in p.split()]]}} for i, e, g, a, p in TOWNS]
def net(r):
    u = r.request.url; H = {"Access-Control-Allow-Origin": "*"}; send = lambda b, t: r.fulfill(body=b, content_type=t, headers=H); n = lambda p: map(int, re.findall(p, u)[0])
    if "terrarium" in u: return send(heights(*n(r"/(\d+)/(\d+)/(\d+)\.png")), "image/png")
    if "s2cloudless" in u: z, y, x = n(r"/g/(\d+)/(\d+)/(\d+)\.jpg"); return send(fields(z, x, y), "image/png")
    if "World_Imagery" in u: z, y, x = n(r"/tile/(\d+)/(\d+)/(\d+)"); return send(fields(z, x, y), "image/png")
    if "FeatureServer" in u: return send(json.dumps({"type": "FeatureCollection", "features": features(u)}), "application/json")
    if "mapseries" in u: return send(fields(*n(r"/(\d+)/(\d+)/(\d+)\.png"), old=True), "image/png")
    r.abort()

def look(tree, size, steps):
    w, h = map(int, size.split("x"))
    with sync_playwright() as p:
        b = p.chromium.launch(args=["--use-gl=angle", "--use-angle=swiftshader", "--enable-unsafe-swiftshader"]); pg = b.new_context(viewport={"width": w, "height": h}, reduced_motion="reduce").new_page(); bad = []; pg.on("pageerror", lambda e: bad.append(str(e)[:300])); pg.route(re.compile("^https://"), net)
        pg.goto(f"{URL}{tree}/" + (steps.pop(0)[3:] if steps and steps[0].startswith("go:") else "")); pg.wait_for_selector(".stage,.chart,.atlas,article", timeout=30000)
        for i, s in enumerate(["", *steps]):
            k, _, v = s.partition(":")
            try:
                if k == "go": pg.evaluate("h => { location.hash = h }", v)
                elif k == "tap": pg.locator(v).first.click(timeout=8000)
                elif k == "js": print(pg.evaluate(v))
                elif k == "type": pg.keyboard.type(v)
                elif k == "place": pg.evaluate("n => [...document.querySelectorAll('#aList button')].find(b => b.textContent.startsWith(n)).click()", v)
            except Exception as e: bad.append(f"{s}: {str(e)[:160]}")
            pg.wait_for_timeout(5000); pg.screenshot(path=f"{OUT}/{tree}-{i}.png", timeout=90000)
        print("problems:", bad or "none", "| pictures:", OUT)

def tree():
    at = "() => { const a = __tree().at; return [Math.round(a.x), Math.round(a.y), +a.s.toFixed(3), scrollY] }"; ok = lambda what, yes: print("ok  " if yes else "FAIL", what)
    under = "([x, y]) => { const a = __tree().at, r = document.querySelector('.chart').getBoundingClientRect(); return [(x - r.left - a.x) / a.s, (y - r.top - 46 - a.y) / a.s] }"
    with sync_playwright() as p:
        b = p.chromium.launch(); pg = b.new_page(viewport={"width": 1366, "height": 768}); bad = []; pg.on("pageerror", lambda e: bad.append(str(e)[:200])); pg.route(re.compile("^https://"), lambda r: r.abort()); wait = pg.wait_for_timeout
        pg.goto(URL + "kennington/#/chart"); pg.wait_for_selector(".cbox"); wait(700); pg.mouse.move(800, 500); a, u = pg.evaluate(at), pg.evaluate(under, [800, 500]); pg.mouse.wheel(0, -240); wait(900); c, v = pg.evaluate(at), pg.evaluate(under, [800, 500])
        ok("the wheel zooms", c[2] > a[2]); ok("towards the pointer", max(abs(u[0] - v[0]), abs(u[1] - v[1])) < 2); ok("the page does not scroll", c[3] == 0 and pg.evaluate("document.documentElement.scrollHeight <= innerHeight"))
        pg.mouse.down(); pg.mouse.move(600, 400, steps=8); wait(120); pg.mouse.up(); wait(500); d = pg.evaluate(at); ok("dragging moves it", d[0] < c[0] - 150); ok("dragging opens nobody", not pg.evaluate("document.querySelector('#dlg').open"))
        pg.click("[data-tree=all]"); wait(1200); ok("whole tree fits", pg.evaluate(at)[2] < .5); pg.evaluate("__tree().reset()"); wait(1000); pg.locator(".cbox.me").first.click(); wait(400); ok("a click opens a person", pg.evaluate("document.querySelector('#dlg').open")); pg.keyboard.press("Escape")
        k = pg.evaluate(at); pg.evaluate("location.hash = '#/person/IKENAL'"); wait(800); ok("other pages still scroll", pg.evaluate("document.documentElement.scrollHeight > innerHeight")); pg.go_back(); wait(800); ok("coming back keeps the place", pg.evaluate(at) == k)
        q = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True).new_page(); q.route(re.compile("^https://"), lambda r: r.abort()); q.goto(URL + "mccarthy/#/chart"); q.wait_for_selector(".cbox"); q.wait_for_timeout(800); s = q.context.new_cdp_session(q); touch = lambda t, pts: s.send("Input.dispatchTouchEvent", {"type": t, "touchPoints": [{"x": x, "y": y, "id": i} for i, (x, y) in enumerate(pts)]}); a = q.evaluate(at)
        touch("touchStart", [(150, 450), (250, 450)]); [(touch("touchMove", [(150 + i * 4, 450), (250 - i * 4, 450)]), q.wait_for_timeout(16)) for i in range(1, 9)]; touch("touchEnd", []); q.wait_for_timeout(700); ok("pinching zooms", q.evaluate(at)[2] < a[2]); print("problems:", bad or "none")

if len(sys.argv) > 1 and sys.argv[1] == "tree": tree()
elif len(sys.argv) > 3 and sys.argv[1] == "look": look(sys.argv[2], sys.argv[3], sys.argv[4:])
else: print(__doc__)
srv.shutdown()
