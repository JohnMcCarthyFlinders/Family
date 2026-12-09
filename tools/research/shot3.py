import asyncio, sys
from playwright.async_api import async_playwright
D3 = open('/tmp/d3pkg/node_modules/d3/dist/d3.min.js').read()
LJ = open('/tmp/d3pkg/node_modules/leaflet/dist/leaflet.js').read()
LC = open('/tmp/d3pkg/node_modules/leaflet/dist/leaflet.css').read()
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={'width':1440,'height':900})
        errs=[]
        pg.on('pageerror', lambda e: errs.append(str(e)))
        pg.on('console', lambda m: m.type=='error' and 'ERR_' not in m.text and errs.append(m.text))
        async def route(r):
            u=r.request.url
            if 'd3.min.js' in u: await r.fulfill(body=D3, content_type='application/javascript')
            elif 'leaflet.min.js' in u: await r.fulfill(body=LJ, content_type='application/javascript')
            elif 'leaflet.min.css' in u: await r.fulfill(body=LC, content_type='text/css')
            elif 'localhost' in u: await r.continue_()
            else: await r.abort()
        await pg.route('**/*', route)
        for step in sys.argv[1:]:
            name, url, js = step.split('|')
            await pg.goto('http://localhost:8765/'+url); await pg.wait_for_timeout(900)
            if js: await pg.evaluate(js); await pg.wait_for_timeout(600)
            await pg.screenshot(path=f'/tmp/{name}.png')
        print('errors', errs)
        await b.close()
asyncio.run(main())
