"""Check a page of the site at desktop and phone width.

    python3 tools/checks/page_test.py "#/essays/with-cromwells-army" [more addresses]

Reports sideways overflow, pictures that fail to load, raw essay markup and page errors, and saves
screenshots in /tmp/pagetest. Starts and stops its own web server.
The workspace cannot reach the CDN, so D3 and Leaflet come from npm. Once per session:
    mkdir -p /tmp/w/node && cd /tmp/w/node && npm install d3@7.9.0 leaflet@1.9.4
"""
import functools, http.server, os, re, sys, threading
from playwright.sync_api import sync_playwright
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
NM = os.environ.get("PAGETEST_MODULES", "/tmp/w/node/node_modules") + "/"
OUT = "/tmp/pagetest"
class Quiet(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve(r):
    u = r.request.url
    if "d3" in u: return r.fulfill(path=NM + "d3/dist/d3.min.js", content_type="text/javascript")
    if "leaflet" in u and u.endswith(".js"): return r.fulfill(path=NM + "leaflet/dist/leaflet.js", content_type="text/javascript")
    if "leaflet" in u and u.endswith(".css"): return r.fulfill(path=NM + "leaflet/dist/leaflet.css", content_type="text/css")
    r.abort()
os.makedirs(OUT, exist_ok=True)
srv = http.server.ThreadingHTTPServer(("127.0.0.1", 0), functools.partial(Quiet, directory=ROOT))
threading.Thread(target=srv.serve_forever, daemon=True).start()
bad = 0
with sync_playwright() as p:
    b = p.chromium.launch()
    for i, addr in enumerate(sys.argv[1:] or ["#/essays"]):
        for w in (1100, 390):
            err = []
            pg = b.new_page(viewport={"width": w, "height": 900})
            pg.on("pageerror", lambda e: err.append(str(e)))
            pg.route(re.compile("googleapis|gstatic|openstreetmap|wikimedia"), lambda r: r.abort())
            pg.route(re.compile("cdnjs"), serve)
            pg.add_init_script("localStorage.setItem('fv-welcomed','1')")
            pg.goto(f"http://127.0.0.1:{srv.server_port}/{addr}"); pg.wait_for_timeout(1500)
            pg.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); pg.wait_for_timeout(1200)
            r = pg.evaluate(r"""({over: document.documentElement.scrollWidth - innerWidth,
              broken: [...document.images].filter(i => i.src.startsWith(location.origin) && !i.naturalWidth).length,
              raw: /\[\[|\{\d/.test(document.querySelector('.essay')?.innerText || '')})""")
            if r['broken']: print('   ', pg.evaluate("[...document.images].filter(i => i.src.startsWith(location.origin) && !i.naturalWidth).map(i => i.src).slice(0, 5)"))
            pg.screenshot(path=f"{OUT}/{i}-{w}.png", full_page=True)
            print(addr, w, r, err or "no page errors")
            bad += bool(err or r["broken"] or r["raw"] or r["over"] > 0)
            pg.close()
srv.shutdown(); sys.exit(1 if bad else 0)
