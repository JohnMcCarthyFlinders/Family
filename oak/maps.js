/* The old Ordnance Survey maps, from the National Library of Scotland, and today's map from OpenStreetMap. */
import { T, geo, sheets, inIreland, placeFor, NLS, esc, commons } from "./core.js";
const css = u => new Promise(r => { if (document.querySelector(`link[href="${u}"]`)) return r(); const l = document.createElement("link"); l.rel = "stylesheet"; l.href = u; l.onload = l.onerror = r; document.head.append(l); });
const js = u => new Promise((r, x) => { if (window.L) return r(); const s = document.createElement("script"); s.src = u; s.onload = r; s.onerror = x; document.head.append(s); });
const CREDIT = `Map: <a href="https://maps.nls.uk/" target="_blank" rel="noopener">National Library of Scotland</a>`, OSM = `Map: © <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>`;
const ERAS = [["first", "First maps, 1840s on"], ["second", "Around 1900"], ["now", "Today"]];

export async function lifeMap(box, bar, stops, { born = null, path = true } = {}) {
  await Promise.all([css(new URL("lib/leaflet.css", import.meta.url).href), js(new URL("lib/leaflet.js", import.meta.url).href)]); if (!box.isConnected) return null;
  const L = window.L, irish = stops.filter(s => sheets(s.place).length), map = L.map(box, { zoomControl: true, scrollWheelZoom: false, maxZoom: 18, attributionControl: true }); map.attributionControl.setPrefix(false);
  const counties = [...new Set(stops.flatMap(s => sheets(s.place)))]; let layers = [], era = !irish.length ? "now" : born && born > 1875 ? "second" : "first";
  const lay = () => {
    layers.forEach(l => l.remove()); layers = [];
    const put = (u, o) => layers.push(L.tileLayer(u, { errorTileUrl: "", ...o }).addTo(map));
    if (era === "now") put("https://tile.openstreetmap.org/{z}/{x}/{y}.png", { attribution: OSM, maxZoom: 18 });
    else { // whole-country map for the wide view, then the townland sheets close up
      put(NLS + "ireland/bartholomew/{z}/{x}/{y}.png", { tms: true, maxZoom: 12, attribution: CREDIT }); put(NLS + "ireland/gsgs4136/{z}/{x}/{y}.png", { tms: true, minZoom: 13, maxNativeZoom: 14, maxZoom: 18, opacity: .55 });
      counties.forEach(c => put(`${NLS}os/${c}${era === "second" ? "_2nd" : ""}/{z}/{x}/{y}.png`, { minZoom: 13, maxNativeZoom: 17, maxZoom: 18 })); }
    bar.querySelectorAll("button").forEach(b => b.setAttribute("aria-pressed", b.dataset.e === era));
  };
  bar.innerHTML = (irish.length ? ERAS : []).map(([k, n]) => `<button type="button" data-e="${k}">${n}</button>`).join("") + (stops.length > 1 ? `<button type="button" data-all>All ${stops.length} places</button>` : "");
  bar.onclick = e => { const b = e.target.closest("button"); if (!b) return; if (b.dataset.e) { era = b.dataset.e; lay(); } else map.fitBounds(L.latLngBounds(stops.map(s => [s.g.lat, s.g.lon])), { padding: [50, 50], maxZoom: 15 }); };
  if (path && stops.length > 1) L.polyline(stops.map(s => [s.g.lat, s.g.lon]), { color: "#b23a2a", weight: 3, dashArray: "1 9", lineCap: "round" }).addTo(map);
  stops.forEach(s => { s.m = L.marker([s.g.lat, s.g.lon], { icon: L.divIcon({ className: "pin", html: `<span>${s.n}</span>`, iconSize: [38, 38] }), title: s.place, alt: s.place }).addTo(map).bindPopup(`<b>${esc(s.place)}</b>${s.evs.map(e => `<br>${esc(e.label)}${e.date ? `, ${esc(e.date)}` : ""}`).join("")}${s.g.approx ? "<br><i>Approximate position</i>" : ""}`); });
  const go = n => { const s = stops[n - 1]; if (!s) return; if (era !== "now" && !inIreland(s.g)) { era = "now"; lay(); } map.setView([s.g.lat, s.g.lon], era === "now" ? 13 : 15); s.m.openPopup(); if (innerWidth < 900) box.scrollIntoView({ block: "center", behavior: "smooth" }); };
  const a = irish[0] || stops[0]; map.setView([a.g.lat, a.g.lon], era === "now" ? 11 : 15); lay();
  return { go, destroy: () => map.remove() };
}

/* A round window on to the first Ordnance Survey map. Plain pictures, so it costs almost nothing. */
export function roundel(place, size) {
  const g = geo(place), sh = sheets(place)[0]; if (!g || !sh) return "";
  const z = 15, N = 2 ** z, x = (g.lon + 180) / 360 * N, y = (1 - Math.asinh(Math.tan(g.lat * Math.PI / 180)) / Math.PI) / 2 * N, n = [], h = size / 2 / 256;
  for (let i = Math.floor(x - h); i <= x + h; i++) for (let j = Math.floor(y - h); j <= y + h; j++) n.push(`<img loading="lazy" alt="" src="${NLS}os/${sh}/${z}/${i}/${j}.png" style="left:${Math.round((i - x) * 256 + size / 2)}px;top:${Math.round((j - y) * 256 + size / 2)}px" onerror="this.remove()">`);
  return `<span class="roundel" style="width:${size}px;height:${size}px" role="img" aria-label="First Ordnance Survey map of ${esc(place.split(",")[0])}">${n.join("")}</span>`;
}
export function topPlaces(k) {
  const c = new Map();
  for (const p of Object.values(T.P)) { if (p.living) continue; const done = new Set(); for (const e of p.events) { const pl = placeFor(e.place), g = geo(e.place); if (!pl || /^County /.test(pl.name) || !g || !sheets(e.place).length) continue; const r = c.get(pl.key) || { pl, n: 0, spots: {} }; c.set(pl.key, r); r.spots[e.place] = (r.spots[e.place] || 0) + (g.approx ? .1 : 1); if (!done.has(pl.key)) { done.add(pl.key); r.n++; } } }
  return [...c.values()].sort((a, b) => b.n - a.n).slice(0, k).map(r => ({ ...r, at: Object.entries(r.spots).sort((a, b) => b[1] - a[1])[0][0] }));
}
