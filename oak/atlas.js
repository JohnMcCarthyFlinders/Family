/* The map page: every place in the family's records, on the real shape of the land.
   Drawn with MapLibre (oak/lib). The picture, the heights, the old maps and the townlands all come from free public
   services, listed in CREDITS; if one is down, the rest of the page still works, and the list never needs any of them.
   The records shown are exactly those of the original site's map: same people, same kinds of record, same rules. */
import { T, SIDE, esc, name, years, geo, sheets, placeFor, parentsOf, childrenOf, birthKey, mayBeLiving, NLS } from "./core.js";
const HERE = import.meta.url, calm = () => matchMedia("(prefers-reduced-motion: reduce)").matches, phone = () => innerWidth < 900, FONT = ["Alegreya Sans"];
const CREDITS = `Pictures from the air: <a href="https://cloudless.eox.at" target="_blank" rel="noopener">EOxCloudless</a> by EOX IT Services GmbH (contains modified Copernicus Sentinel data 2023), and close up Esri, Maxar, Earthstar Geographics and the GIS User Community. Heights: <a href="https://registry.opendata.aws/terrain-tiles/" target="_blank" rel="noopener">Terrain Tiles</a>, drawn half as high again as life. Old maps: Ordnance Survey of Ireland and John Bartholomew, from the <a href="https://maps.nls.uk/" target="_blank" rel="noopener">National Library of Scotland</a>. Townlands: © <a href="https://data.gov.ie/organization/tailte-eireann" target="_blank" rel="noopener">Tailte Éireann</a>, CC BY 4.0. Drawn with <a href="https://maplibre.org" target="_blank" rel="noopener">MapLibre</a>.`;

/* ---------- the records, by the original map's rules ---------- */
const KINDS = [["BIRT", "Births"], ["BAPM", "Baptisms"], ["MARR", "Marriages"], ["RESI", "Homes and census"], ["DEAT", "Deaths"], ["BURI", "Burials"]];
const state = { who: "all", colour: "rel", types: { BIRT: 1, BAPM: 1, MARR: 1, RESI: 1, DEAT: 1, BURI: 1, OCCU: 1 }, y0: 1400, y1: 2030, look: "air", lands: true };
const GROUP = { rc: "rc", coi: "prot", coe: "prot", mixed: "both" }, REL = { prot: ["#5fb0e8", "Church of Ireland or England"], rc: ["#e86a76", "Catholic"], both: ["#efc04c", "Both at one place, or a mixed marriage"], unk: ["#d6d0c0", "Not known"] };
const FAITH = { rc: "Catholic", coi: "Church of Ireland", coe: "Church of England", mixed: "Church of Ireland and Catholic" }, SUR = ["#5fb0e8", "#e86a76", "#efc04c", "#7cc68d", "#b99aeb", "#4fc4c4", "#ee9a5b", "#b7c65a"], OTHER = "#d6d0c0";
const relGroup = i => GROUP[T.REL[i]?.r] || "unk", spot = p => p ? T.GEO[p.trim()] : null;
function circle() {      // the home person's ancestors, and everyone descended from them; those related only by marriage are left off
  const anc = new Set([T.HOME]), q = [T.HOME]; while (q.length) for (const p of parentsOf(q.pop())) if (T.P[p] && !anc.has(p)) { anc.add(p); q.push(p); }
  const all = new Set(anc), r = [...anc]; while (r.length) for (const c of childrenOf(r.pop())) if (T.P[c] && !all.has(c)) { all.add(c); r.push(c); } return { anc, all };
}
let kin = null, vague = 0;
function records() {
  kin ??= circle(); vague = 0; const keep = i => (state.who === "all" ? kin.all : kin.anc).has(i), out = [], at = p => { const g = spot(p); if (g?.level === "country") { vague++; return null; } return g; };
  const exact = i => [...T.P[i].events, ...(T.P[i].fams || []).flatMap(f => T.F[f]?.events || [])].some(e => geo(e.place));
  for (const p of Object.values(T.P)) { if (!keep(p.id)) continue; const ok = exact(p.id); for (const e of p.events) { const g = at(e.place); if (g && state.types[e.type] && !(ok && g.level === "county")) out.push({ id: p.id, e, g }); } }
  for (const f of Object.values(T.F)) for (const e of f.events) { const g = at(e.place), who = [f.husb, f.wife].filter(x => x && T.P[x]).sort((a, b) => keep(b) - keep(a)); if (!who.length || !keep(who[0]) || (g?.level === "county" && who.every(exact))) continue; if (g && state.types[e.type]) out.push({ id: who[0], two: who[1], e, g }); }
  return out.filter(x => { const y = x.e.sort?.[0]; return y == null ? state.y0 <= 1700 : y >= state.y0 && y <= state.y1; });
}
const often = l => { const c = new Map(); l.forEach(x => c.set(x, (c.get(x) || 0) + 1)); return [...c].sort((a, b) => b[1] - a[1])[0]?.[0]; };
function groups() {
  const evs = records(), m = new Map(), sc = new Map(); evs.forEach(x => { const k = `${x.g.lat.toFixed(3)},${x.g.lon.toFixed(3)}`; (m.get(k) || m.set(k, []).get(k)).push(x); const s = T.P[x.id].surname || "?"; sc.set(s, (sc.get(s) || 0) + 1); });
  const top = [...sc].sort((a, b) => b[1] - a[1]).slice(0, SUR.length).map(x => x[0]), col = s => SUR[top.indexOf(s)] || OTHER, list = [];
  for (const [key, items] of m) {
    const g = (items.find(x => !x.g.approx) || items.find(x => !x.g.level) || items[0]).g, ids = [...new Set(items.flatMap(x => [x.id, x.two].filter(Boolean)))], n = new Set(items.map(x => x.id)).size, full = often(items.filter(x => x.g.q).map(x => x.g.q)) || items[0].e.place, parts = full.split(",").map(s => s.trim());
    let colour, faint = false; if (state.colour === "rel") { const k = [...new Set(ids.map(relGroup))].filter(x => x !== "unk"); colour = REL[k.includes("both") || (k.includes("rc") && k.includes("prot")) ? "both" : k[0] || "unk"][0]; faint = !ids.some(i => T.REL[i]?.b === "recorded"); } else colour = col(often(items.map(x => T.P[x.id].surname || "?")));
    items.sort((a, b) => (a.e.sort?.[0] ?? 9999) - (b.e.sort?.[0] ?? 9999)); const county = g.level === "county";
    list.push({ key, lat: g.lat, lon: g.lon, g, items, n, colour, faint, county, name: county ? `${g.area || parts[0]}` : parts[0], where: county ? "No town recorded" : parts.slice(1).filter(x => !/^(United )?Ireland$/.test(x)).join(", ") });
  }
  list.sort((a, b) => a.county - b.county || b.n - a.n || a.name.localeCompare(b.name)); list.top = top; list.col = col; return list;
}
/* one person's life, place by place */
export const lifeOf = id => { const p = T.P[id]; if (!p || mayBeLiving(p)) return []; const out = []; inOrder([...p.events, ...(p.fams || []).flatMap(f => T.F[f]?.events || [])].filter(e => geo(e.place) && e.type !== "PROB")).forEach(e => { const g = geo(e.place), l = out[out.length - 1]; if (l && l.lat === g.lat && l.lon === g.lon) l.evs.push(e); else out.push({ lat: g.lat, lon: g.lon, g, place: e.place, name: e.place.split(",")[0].trim(), evs: [e] }); }); return out; };
const key = e => e.sort ? e.sort[0] * 1e4 + (e.sort[1] || 0) * 100 + (e.sort[2] || 0) : /^(DEAT|BURI|PROB)$/.test(e.type) ? 1e9 : /^(BIRT|BAPM|CHR)$/.test(e.type) ? 0 : null;
/* an undated home belongs in the middle of a life, not after the burial */
const inOrder = l => { const s = l.filter(e => key(e) != null).sort((a, b) => key(a) - key(b)), i = s.findIndex(e => /^(DEAT|BURI)$/.test(e.type)), u = l.filter(e => key(e) == null); s.splice(i < 0 ? s.length : i, 0, ...u); return s; };

/* ---------- townlands ---------- */
const TOWN = "https://services-eu1.arcgis.com/FH5XCsx8rYXqnjF5/arcgis/rest/services/Townlands_OSi_National_Statutory_Boundaries___Generalised_20m/FeatureServer/0/query", tiles = new Map(), Z = 11;
const nice = s => (s || "").toLowerCase().replace(/(^|[\s(\-'’])(\p{L})/gu, (m, a, b) => a + b.toUpperCase()).replace(/\b(Or|And|Of|The|In)\b/g, x => x.toLowerCase()).replace(/\bMc(\p{L})/gu, (m, a) => "Mc" + a.toUpperCase());
const plain = s => (s || "").toLowerCase().replace(/\(.*?\)/g, "").replace(/[^a-z]/g, "");
const lonOf = x => x / 2 ** Z * 360 - 180, latOf = y => Math.atan(Math.sinh(Math.PI * (1 - 2 * y / 2 ** Z))) * 180 / Math.PI, xOf = lon => (lon + 180) / 360 * 2 ** Z, yOf = lat => (1 - Math.asinh(Math.tan(lat * Math.PI / 180)) / Math.PI) / 2 * 2 ** Z;
function townTile(x, y) {
  const k = `${x}/${y}`; if (tiles.has(k)) return tiles.get(k);
  const u = new URL(TOWN); for (const [a, b] of Object.entries({ where: "1=1", geometry: [lonOf(x), latOf(y + 1), lonOf(x + 1), latOf(y)].map(v => v.toFixed(5)).join(","), geometryType: "esriGeometryEnvelope", inSR: 4326, outSR: 4326, spatialRel: "esriSpatialRelIntersects", outFields: "TD_ID,ENGLISH,GAEILGE,COUNTY,AREA", geometryPrecision: 5, f: "geojson" })) u.searchParams.set(a, b);
  const p = fetch(u).then(r => r.ok ? r.json() : Promise.reject(new Error(r.status))).then(j => { if (!j.features) throw new Error(j.error?.message || "no townlands"); return j.features; }); tiles.set(k, p); p.catch(() => tiles.delete(k)); return p;
}

/* ---------- hills to look towards ---------- */
const HILLS = [[52.43, -7.563], [52.366, -8.18], [52.24, -7.516], [52.228, -7.916], [52.618, -6.78], [52.509, -6.975], [53.107, -6.68], [51.999, -9.743]];
const km = (a, b) => Math.hypot((a[0] - b[0]) * 111.2, (a[1] - b[1]) * 111.2 * Math.cos(a[0] * Math.PI / 180)), facing = (a, b) => { const r = Math.PI / 180, d = (b[1] - a[1]) * r, y = Math.sin(d) * Math.cos(b[0] * r), x = Math.cos(a[0] * r) * Math.sin(b[0] * r) - Math.sin(a[0] * r) * Math.cos(b[0] * r) * Math.cos(d); return Math.atan2(y, x) / r; };
const gaze = p => { const h = HILLS.map(q => [km(p, q), q]).filter(x => x[0] > 2.5 && x[0] < 42).sort((a, b) => a[0] - b[0])[0]; return h ? facing(p, h[1]) : -30; };

/* ---------- the page ---------- */
const OLD = [["air", "Today"], ["first", "1840s"], ["second", "About 1900"]];
export function atlasPage() {
  const tick = (a, b, on, t) => `<label class="ck"><input type="checkbox" data-${a}="${b}"${on ? " checked" : ""}> ${t}</label>`;
  return `<section class="atlas"><div class="amap"><div id="amap"></div><p class="aload" role="status">Opening the map…</p>
      <div class="abar"><div class="grp" role="group" aria-label="Which map">${OLD.map(([k, t]) => `<button type="button" data-look="${k}" aria-pressed="${state.look === k}">${t}</button>`).join("")}</div><button type="button" data-lands aria-pressed="${state.lands}">Townlands</button></div>
      <div class="aturn"><button type="button" data-m="left" aria-label="Turn left">↶</button><button type="button" data-m="right" aria-label="Turn right">↷</button><button type="button" data-m="in" aria-label="Closer">+</button><button type="button" data-m="out" aria-label="Further away">−</button><button type="button" data-m="flat" aria-label="Look straight down">Flat</button></div></div>
    <aside class="aside"><div id="apick"></div><div id="ahome"><h1>The family map</h1><p>Every place in the family’s records. Choose one to fly there.</p>
      <div class="row"><button class="btn" type="button" data-far="home">The home country</button><button class="btn" type="button" data-far="world">All the world</button><button class="btn" type="button" data-act="follow">Follow one life</button></div>
      <details class="afil"><summary>Choose what is shown</summary><label>Who <select id="aWho"><option value="all">Everyone in the family</option><option value="anc">Direct ancestors only</option></select></label><label>Colour by <select id="aCol"><option value="rel">Religion</option><option value="sur">Surname</option></select></label>
        <fieldset><legend>Records</legend>${KINDS.map(([k, t]) => tick("t", k, state.types[k], t)).join("")}</fieldset><div class="yrs2"><label>From <input id="aY0" type="number" min="1400" max="2030" step="10" value="${state.y0}"></label><label>to <input id="aY1" type="number" min="1400" max="2030" step="10" value="${state.y1}"></label></div></details>
      <ul class="akey" id="aKey"></ul><label class="afind">Find a place <input id="aFind" type="search" autocomplete="off"></label><ul class="alist" id="aList"></ul><p class="nt" id="aVague"></p></div><p class="nt acred">${CREDITS}</p></aside></section>`;
}

export async function mountAtlas(root, at) {
  const $ = s => root.querySelector(s); let map = null, ML = null, gone = false, list = groups(), pick = null, life = null, stop = 0, spin = 0, idle = 0, busy = 0;
  $("#aWho").value = state.who; $("#aCol").value = state.colour;

  /* ---- the side panel ---- */
  const row = p => `<li><button type="button" data-spot="${p.key}"><i style="--c:${p.colour}" class="${p.county ? "cty" : p.g.approx || p.faint ? "pale" : ""}"></i><span><b>${esc(p.name)}</b>${p.where ? ` <small>${esc(p.where)}</small>` : ""}</span><em>${p.n}</em></button></li>`;
  function fill() {
    const w = plainWords($("#aFind").value), l = list.filter(p => w.every(x => plainWords(`${p.name} ${p.where} ${p.items.map(i => i.e.place).join(" ")}`).join(" ").includes(x)));
    $("#aList").innerHTML = l.map(row).join("") || `<li class="nt">No place matches. Try fewer letters.</li>`;
    $("#aKey").innerHTML = (state.colour === "rel" ? Object.values(REL) : [...list.top.map(s => [list.col(s), s]), [OTHER, "Others"]]).map(([c, t]) => `<li><i style="--c:${c}"></i>${esc(t)}</li>`).join("") + (state.colour === "rel" ? `<li><i class="pale" style="--c:#fff"></i>Paler: religion inferred, or place approximate</li>` : `<li><i class="pale" style="--c:#fff"></i>Paler: place approximate</li>`);
    $("#aVague").textContent = vague ? `${vague} ${vague === 1 ? "record names" : "records name"} only a country or state, so ${vague === 1 ? "it is" : "they are"} not shown.` : "";
  }
  const plainWords = s => (s || "").toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").split(/[^a-z0-9]+/).filter(Boolean);
  const who = i => `<a href="#/person/${i}">${esc(name(i))}</a>`;
  function card() {
    const box = $("#apick"); $("#ahome").hidden = !!(pick || life);
    if (life) { const s = life.stops[stop]; box.innerHTML = `<button class="btn" type="button" data-far="back">All the places</button><h1>${esc(name(life.id))}</h1><p class="yrs">${esc(years(life.id))}</p>${life.stops.length ? `<div class="row"><button class="btn" type="button" data-step="-1"${stop ? "" : " disabled"}>Previous</button><button class="btn main" type="button" data-step="1"${stop < life.stops.length - 1 ? "" : " disabled"}>Next place</button></div><ol class="astops">${life.stops.map((x, i) => `<li><button type="button" data-at="${i}" aria-current="${i === stop}"><span class="num">${i + 1}</span><span><b>${esc(x.name)}</b>${x.evs.map(e => `<br>${esc(e.label)}${e.date ? `, ${esc(e.date)}` : ""}`).join("")}${x.g.approx ? "<br><i>Approximate position</i>" : ""}</span></button></li>`).join("")}</ol>` : `<p>No place on this person’s page can be put on the map yet.</p>`}<p><a class="btn" href="#/person/${life.id}">Read ${esc(name(life.id).split(" ")[0])}’s page</a></p>`; return; }
    if (!pick) { box.innerHTML = ""; return; }
    const p = pick, pl = placeFor(p.items[0].e.place), other = [...new Set(p.items.map(x => x.e.place))];
    box.innerHTML = `<button class="btn" type="button" data-far="back">All the places</button><h1>${esc(p.name)}</h1>${p.where ? `<p class="yrs">${esc(p.where)}</p>` : ""}${p.county ? `<p class="nt">Recorded only as ${esc(p.g.area || p.name)}, with no town or townland, so this is shown at the middle of the county. It appears only for people with no town recorded anywhere.</p>` : p.g.approx ? `<p class="nt">This is approximate: only ${esc(p.name)} could be found on the map.</p>` : ""}${pl && !p.county ? `<p><a href="#/place/${pl.key}">About ${esc(pl.name.split(",")[0])}</a></p>` : ""}
      <h2>${p.n} ${p.n === 1 ? "person" : "people"}</h2><ul class="arec">${p.items.map(x => `<li><span class="y">${x.e.sort?.[0] ?? "?"}</span><span>${esc(x.e.label)}: ${who(x.id)}${x.two ? ` and ${who(x.two)}` : ""}${other.length > 1 ? `<br><small>${esc(x.e.place.split(",")[0])}</small>` : ""}${state.colour === "rel" && T.REL[x.id] ? `<br><small>${esc(FAITH[T.REL[x.id].r])}${T.REL[x.id].b === "recorded" ? "" : ", inferred"}</small>` : ""}</span></li>`).join("")}</ul>`;
  }
  const say = h => history.replaceState(null, "", h);

  /* ---- moving about ---- */
  const still = () => { cancelAnimationFrame(spin); spin = 0; clearTimeout(idle); };
  const drift = () => { still(); if (calm() || !map) return; let t0 = performance.now(), t = t0; const go = n => { if (gone || document.hidden || n - t0 > 45000) return still(); map.setBearing(map.getBearing() + Math.min(60, n - t) * .0011 * Math.min(1, (n - t0) / 2500)); t = n; spin = requestAnimationFrame(go); }; spin = requestAnimationFrame(go); };
  function fly(p, zoom = 13.7) { if (!map) return; still(); const to = { center: [p.lon, p.lat], zoom, pitch: 66, bearing: gaze([p.lat, p.lon]) }; if (calm()) return map.jumpTo(to); const n = ++busy; map.flyTo({ ...to, curve: 1.35, speed: 1.1, maxDuration: 7000, essential: true }); map.once("moveend", () => { if (n === busy) idle = setTimeout(drift, 700); }); }
  function choose(k, move = true) { const p = list.find(x => x.key === k); if (!p) return; pick = p; life = null; say(`#/map/${k}`); card(); paint(); if (move) fly(p, p.county ? 9 : p.g.approx ? 12.6 : 13.7); if (phone()) root.querySelector(".atlas").scrollIntoView({ behavior: calm() ? "auto" : "smooth" }); else $(".aside").scrollTop = 0; }
  function step(i, first) { stop = Math.max(0, Math.min(life.stops.length - 1, i)); card(); paint(); if (life.stops[stop]) fly(life.stops[stop], life.stops[stop].g.approx ? 12.4 : 13.4); if (!first && phone()) root.querySelector(".atlas").scrollIntoView({ behavior: "smooth" }); }
  function back() { pick = life = null; say("#/map"); card(); paint(); }
  function far(k) {
    if (k === "back") return back(); if (!map) return; still(); busy++; const P = list.filter(p => !p.county), box = k === "world" ? P : P.filter(p => p.lat > 51.9 && p.lat < 52.75 && p.lon > -9 && p.lon < -6.8), to = k === "world" ? { center: [-20, 38], zoom: phone() ? .9 : 1.9, pitch: 0, bearing: 0 } : { center: HOME(), zoom: phone() ? 7.8 : 8.7, pitch: 58, bearing: -14 };
    calm() ? map.jumpTo(to) : map.flyTo({ ...to, curve: 1.3, maxDuration: 6000, essential: true });
  }
  const HOME = () => SIDE === "maternal" ? [-7.35, 52.36] : SIDE === "paternal" ? [-8.15, 52.3] : [-7.75, 52.33];

  /* ---- drawing ---- */
  const fc = f => ({ type: "FeatureCollection", features: f }), pt = (p, props) => ({ type: "Feature", properties: props, geometry: { type: "Point", coordinates: [p.lon, p.lat] } });
  function paint() {
    if (!map?.getSource("spots")) return;
    map.getSource("spots").setData(fc(life ? [] : list.map(p => pt(p, { key: p.key, name: p.name, ga: state.lands && p.ga || "", n: p.n, colour: p.colour, op: p.county ? 0 : p.g.approx ? .35 : p.faint ? .5 : .92, on: p === pick ? 1 : 0, cty: p.county ? 1 : 0 }))));
    const S = life?.stops || []; map.getSource("life").setData(fc([...(S.length > 1 ? [{ type: "Feature", properties: {}, geometry: { type: "LineString", coordinates: S.map(s => [s.lon, s.lat]) } }] : []), ...S.map((s, i) => ({ s, i })).filter(({ s, i }, _, all) => { const same = all.filter(x => x.s.lat === s.lat && x.s.lon === s.lon); return (same.find(x => x.i === stop) || same[0]).i === i; }).map(({ s, i }) => pt(s, { num: String(i + 1), name: s.name, on: i === stop ? 1 : 0, i }))]));
  }
  let sheetKey = "";
  function look() {      // lay the old maps for whichever counties the family's places near the view belong to
    root.querySelectorAll("[data-look]").forEach(b => b.setAttribute("aria-pressed", b.dataset.look === state.look)); root.querySelector("[data-lands]").setAttribute("aria-pressed", state.lands); if (!map?.getSource("spots")) return;
    const c = map.getCenter(), near = state.look === "air" ? [] : [...new Set([...list].filter(p => !p.county).map(p => [km([c.lat, c.lng], [p.lat, p.lon]), p]).filter(x => x[0] < 45).sort((a, b) => a[0] - b[0]).slice(0, 8).flatMap(x => sheets(x[1].items[0].e.place)))].slice(0, 3), k = `${state.look}:${near}`; if (k === sheetKey) return; sheetKey = k;
    for (const l of map.getStyle().layers) if (l.id.startsWith("old-")) map.removeLayer(l.id); for (const s in map.getStyle().sources) if (s.startsWith("old-")) map.removeSource(s);
    if (state.look === "air") return; const put = (id, url, o = {}, l = {}) => { map.addSource(`old-${id}`, { type: "raster", tiles: [url], tileSize: 256, ...o }); map.addLayer({ id: `old-${id}`, type: "raster", source: `old-${id}`, paint: { "raster-fade-duration": 200 }, ...l }, "shade"); }, box = [-10.8, 51.3, -5.3, 55.5];
    put("wide", `${NLS}ireland/bartholomew/{z}/{x}/{y}.png`, { scheme: "tms", maxzoom: 12, bounds: box }); near.forEach(n => put(n, `${NLS}os/${n}${state.look === "second" ? "_2nd" : ""}/{z}/{x}/{y}.png`, { minzoom: 12, maxzoom: 17, bounds: box }, { minzoom: 12 }));
  }
  let lands = 0; const shown = new Map(), GA = new Map();   // GA: Irish names, kept when the list is made again
  async function townlands() {
    if (!map?.getSource("towns")) return; const c = map.getCenter(), on = state.lands && map.getZoom() > 10.9 && c.lat > 51.3 && c.lat < 55.5 && c.lng > -10.8 && c.lng < -5.9; for (const l of ["town-family", "town-glow", "town-line", "town-name"]) map.setLayoutProperty(l, "visibility", on ? "visible" : "none"); if (on) map.setFilter("town-name", ["all", life ? ["!", ["in", ["get", "en"], ["literal", life.stops.map(s => s.name)]]] : ["==", ["get", "fam"], 0], ["<", ["distance", { type: "Point", coordinates: [c.lng, c.lat] }], 3400 * 2 ** (14 - map.getZoom())]]); /* far-off names would be too small to read */ if (!on) return;
    // the tile under the centre, its neighbours, and those the eye is looking towards
    const n = ++lands, b = map.getBearing() * Math.PI / 180, x = xOf(c.lng) - .5, y = yOf(c.lat) - .5, cells = new Map(); for (const f of [0, .7, 1.5]) for (const [i, j] of [[0, 0], [1, 0], [0, 1], [1, 1]]) { const X = Math.floor(x + Math.sin(b) * f) + i, Y = Math.floor(y - Math.cos(b) * f) + j; cells.set(`${X}/${Y}`, [X, Y]); }
    const fam = list.filter(p => !p.county).flatMap(p => [...new Set(p.items.map(i => plain(i.e.place.split(",")[0])))].filter(s => s.length > 3).map(s => [s, p]));
    await Promise.all([...cells.values()].map(([X, Y]) => townTile(X, Y).then(fs => fs.forEach(f => { const id = f.properties.TD_ID; if (shown.has(id) || !f.geometry) return; const r = f.geometry.type === "Polygon" ? f.geometry.coordinates[0] : f.geometry.coordinates.map(p => p[0]).sort((a, b) => b.length - a.length)[0], m = r.reduce((s, q) => [s[0] + q[0], s[1] + q[1]], [0, 0]).map(v => v / r.length), e = plain(f.properties.ENGLISH), hit = fam.find(([s, p]) => s === e && km([m[1], m[0]], [p.lat, p.lon]) < 9); if (hit) hit[1].ga = f.properties.GAEILGE || ""; shown.set(id, { type: "Feature", id: +id || undefined, geometry: f.geometry, properties: { en: nice(f.properties.ENGLISH), ga: f.properties.GAEILGE || "", county: nice(f.properties.COUNTY), ha: Math.round(f.properties.AREA / 1e4), fam: hit ? 1 : 0, spot: hit?.[1].key || "", x: m[0], y: m[1] } }); })).catch(() => {})));
    if (gone || n !== lands) return; const all = [...shown.values()]; list.forEach(p => p.ga ??= GA.get(p.key)); list.forEach(p => p.ga && GA.set(p.key, p.ga)); paint(); map.getSource("towns").setData(fc(all)); map.getSource("townnames").setData(fc(all.map(f => ({ type: "Feature", geometry: { type: "Point", coordinates: [f.properties.x, f.properties.y] }, properties: f.properties }))));
  }

  /* ---- the map itself ---- */
  fill(); card(); const asked = at && T.P[at] ? { life: at } : at ? { spot: at } : {};
  if (asked.life) { life = { id: asked.life, stops: lifeOf(asked.life) }; stop = 0; card(); } else if (asked.spot) { pick = list.find(x => x.key === asked.spot) || null; card(); }
  try {
    if (!document.createElement("canvas").getContext("webgl2")) throw new Error("no WebGL2");
    if (!document.querySelector("link[data-ml]")) { const l = Object.assign(document.createElement("link"), { rel: "stylesheet", href: new URL("lib/maplibre-gl.css", HERE).href }); l.dataset.ml = 1; document.head.append(l); await new Promise(r => { l.onload = l.onerror = r; }); }
    ML = await import("./lib/maplibre-gl.mjs"); await document.fonts?.load?.("500 18px 'Alegreya Sans'").catch(() => {}); if (gone) return { destroy() {} };
    ML.setWorkerUrl?.(new URL("lib/maplibre-gl-worker.mjs", HERE).href);
    const dem = { type: "raster-dem", tiles: ["https://elevation-tiles-prod.s3.amazonaws.com/terrarium/{z}/{x}/{y}.png"], tileSize: 256, encoding: "terrarium", maxzoom: 13 }, target = life?.stops[0] || pick;
    map = new ML.Map({ container: $("#amap"), attributionControl: false, maxPitch: 80, minZoom: .5, maxZoom: 17.4, pixelRatio: Math.min(devicePixelRatio || 1, phone() ? 1.6 : 2), center: HOME(), zoom: phone() ? 7.6 : 8.5, pitch: 58, bearing: -14, canvasContextAttributes: { antialias: true },
      style: { version: 8, projection: { type: "globe" }, terrain: { source: "dem", exaggeration: 1.5 },
        sky: { "sky-color": "#51789c", "horizon-color": "#f0c79d", "fog-color": "#d9b48f", "sky-horizon-blend": .75, "horizon-fog-blend": .55, "fog-ground-blend": .72, "atmosphere-blend": ["interpolate", ["linear"], ["zoom"], 3, 1, 8, .1] },
        sources: { dem, dem2: { ...dem }, eox: { type: "raster", tiles: ["https://tiles.maps.eox.at/wmts/1.0.0/s2cloudless-2023_3857/default/g/{z}/{y}/{x}.jpg"], tileSize: 256, maxzoom: 14 }, near: { type: "raster", tiles: ["https://server.arcgisonline.com/ArcGIS/rest/services/World_Imagery/MapServer/tile/{z}/{y}/{x}"], tileSize: 256, minzoom: 12, maxzoom: 17 },
          towns: { type: "geojson", data: fc([]) }, townnames: { type: "geojson", data: fc([]) }, spots: { type: "geojson", data: fc([]) }, life: { type: "geojson", data: fc([]) } },
        layers: [{ id: "sea", type: "background", paint: { "background-color": "#101c24" } }, { id: "eox", type: "raster", source: "eox", paint: { "raster-saturation": .12, "raster-contrast": .08, "raster-brightness-min": .05 } }, { id: "near", type: "raster", source: "near", minzoom: 12, paint: { "raster-opacity": ["interpolate", ["linear"], ["zoom"], 12.2, 0, 13.1, 1], "raster-saturation": .12, "raster-contrast": .1, "raster-brightness-min": .1 } },
          { id: "shade", type: "hillshade", source: "dem2", paint: { "hillshade-illumination-direction": 290, "hillshade-illumination-anchor": "map", "hillshade-exaggeration": .42, "hillshade-shadow-color": "#0c1226", "hillshade-highlight-color": "#ffdca6", "hillshade-accent-color": "#1c1a24" } },
          { id: "town-family", type: "fill", source: "towns", filter: ["==", ["get", "fam"], 1], paint: { "fill-color": "#ffc95a", "fill-opacity": .2 } }, { id: "town-glow", type: "line", source: "towns", paint: { "line-color": "#1a130a", "line-width": ["interpolate", ["linear"], ["zoom"], 11, 1.6, 15, 5], "line-opacity": .38, "line-blur": 1.5 } }, { id: "town-line", type: "line", source: "towns", layout: { "line-join": "round" }, paint: { "line-color": ["case", ["==", ["get", "fam"], 1], "#ffd36b", "#fff3d6"], "line-width": ["interpolate", ["linear"], ["zoom"], 11, .7, 15, 2.2], "line-opacity": .85 } },
          { id: "life-line", type: "line", source: "life", filter: ["==", ["geometry-type"], "LineString"], layout: { "line-cap": "round" }, paint: { "line-color": "#ffd36b", "line-width": 3.2, "line-dasharray": [.2, 2.2] } },
          { id: "spot-ring", type: "circle", source: "spots", filter: ["==", ["get", "on"], 1], paint: { "circle-radius": ["+", 12, ["*", 2.4, ["sqrt", ["get", "n"]]]], "circle-color": "#ffd36b", "circle-opacity": .28, "circle-stroke-color": "#ffe6a8", "circle-stroke-width": 2 } },
          { id: "spot", type: "circle", source: "spots", paint: { "circle-radius": ["interpolate", ["linear"], ["zoom"], 2, ["+", 2.5, ["*", .8, ["sqrt", ["get", "n"]]]], 9, ["+", 5, ["*", 1.8, ["sqrt", ["get", "n"]]]]], "circle-color": ["get", "colour"], "circle-opacity": ["get", "op"], "circle-stroke-color": ["case", ["==", ["get", "cty"], 1], ["get", "colour"], "#fffaf0"], "circle-stroke-width": 1.6 } },
          { id: "town-name", type: "symbol", source: "townnames", minzoom: 11.6, layout: { "text-field": ["format", ["get", "en"], {}, "\n", {}, ["get", "ga"], { "font-scale": .86 }], "text-font": FONT, "text-size": ["interpolate", ["linear"], ["zoom"], 11.6, 14, 15, 18], "text-max-width": 9, "symbol-sort-key": ["-", 0, ["+", ["*", 9999, ["get", "fam"]], ["get", "ha"]]], "text-padding": 10 }, paint: { "text-color": ["case", ["==", ["get", "fam"], 1], "#ffe19a", "#fff8e8"], "text-halo-color": "rgba(20,14,8,.85)", "text-halo-width": 1.6 } },
          { id: "spot-name", type: "symbol", source: "spots", layout: { "text-field": ["case", ["==", ["get", "ga"], ""], ["get", "name"], ["format", ["get", "name"], {}, "\n", {}, ["get", "ga"], { "font-scale": .86 }]], "text-font": FONT, "text-size": ["interpolate", ["linear"], ["get", "n"], 1, 16, 30, 21], "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 1.05, "text-justify": "auto", "symbol-sort-key": ["-", 0, ["+", ["*", 9999, ["get", "on"]], ["get", "n"]]], "text-padding": 6 }, paint: { "text-color": "#fff", "text-halo-color": "rgba(16,12,8,.9)", "text-halo-width": 1.8 } },
          { id: "life-dot", type: "circle", source: "life", filter: ["==", ["geometry-type"], "Point"], paint: { "circle-radius": ["case", ["==", ["get", "on"], 1], 17, 13], "circle-color": ["case", ["==", ["get", "on"], 1], "#ffd36b", "#fbf4e2"], "circle-stroke-color": "#3a2a10", "circle-stroke-width": 2 } }, { id: "life-num", type: "symbol", source: "life", filter: ["==", ["geometry-type"], "Point"], layout: { "text-field": ["get", "num"], "text-font": FONT, "text-size": 17, "text-allow-overlap": true }, paint: { "text-color": "#2b1d08" } }, { id: "life-name", type: "symbol", source: "life", filter: ["==", ["geometry-type"], "Point"], layout: { "text-field": ["get", "name"], "text-font": FONT, "text-size": 18, "text-variable-anchor": ["left", "right", "top", "bottom"], "text-radial-offset": 1.3 }, paint: { "text-color": "#fff", "text-halo-color": "rgba(16,12,8,.9)", "text-halo-width": 1.8 } }] } });
    map.on("error", e => { if (!/Failed to fetch|404|403|AJAX|NetworkError/i.test(e.error?.message || "")) console.warn("Map:", e.error?.message); });      // old map sheets have gaps, which is normal
    for (const t of ["mousedown", "touchstart", "wheel", "keydown"]) map.getCanvas().addEventListener(t, () => { busy++; still(); }, { passive: true });
    map.keyboard.enable(); map.on("sourcedata", e => { if (e.tile && e.sourceId === "eox") $(".aload")?.remove(); }); map.once("style.load", () => { if (gone) return; /* not "load", which waits for every picture */ paint(); look(); townlands(); if (target) life ? step(0, true) : fly(pick, pick.county ? 9 : pick.g.approx ? 12.6 : 13.7); });
    map.on("moveend", () => { look(); townlands(); });
    const under = p => map.queryRenderedFeatures([[p.x - 9, p.y - 9], [p.x + 9, p.y + 9]], { layers: ["life-dot", "spot", "spot-name"] })[0]; let pop = null;
    map.on("mousemove", e => { map.getCanvas().style.cursor = under(e.point) ? "pointer" : ""; });
    map.on("click", e => { const f = under(e.point); pop?.remove(); if (f?.properties.key) return choose(f.properties.key); if (f?.properties.num) return step(+f.properties.i); const t = state.lands && map.getLayoutProperty("town-line", "visibility") !== "none" && map.queryRenderedFeatures(e.point, { layers: ["town-hit"] })[0]?.properties; if (!t) return;
      pop = new ML.Popup({ closeButton: true, maxWidth: "20rem", className: "tpop" }).setLngLat(e.lngLat).setHTML(`<b>${esc(t.en)}</b>${t.ga ? `<br><i lang="ga">${esc(t.ga)}</i>` : ""}<br>Townland, Co. ${esc(t.county)}<br>${Number(t.ha).toLocaleString("en-GB")} hectares (${Math.round(t.ha * 2.471).toLocaleString("en-GB")} acres)${t.spot ? `<br><button class="btn" type="button" data-spot="${esc(t.spot)}">Family records here</button>` : ""}`).addTo(map); });
    map.on("styledata", () => { if (!map.getLayer("town-hit") && map.getSource("towns")) map.addLayer({ id: "town-hit", type: "fill", source: "towns", paint: { "fill-color": "#000", "fill-opacity": .001 } }, "town-family"); });
  } catch (e) { console.info("The map cannot be drawn here:", e.message); if (!gone) { root.querySelector(".atlas").classList.add("nomap"); $(".aload").textContent = "This device cannot draw the map in 3D. The list still shows every place and its records."; } }

  const redraw = () => { list = groups(); pick = pick && list.find(x => x.key === pick.key) || null; fill(); card(); paint(); };
  const onClick = e => { const b = e.target.closest("button"); if (!b) return; const d = b.dataset; if (d.spot) choose(d.spot); else if (d.far) far(d.far); else if (d.step) step(stop + +d.step); else if (d.at) step(+d.at); else if (d.look) { state.look = d.look; look(); } else if ("lands" in d) { state.lands = !state.lands; look(); paint(); townlands(); }
    else if (d.m && map) { busy++; still(); const o = { duration: calm() ? 0 : 700 }; if (d.m === "left") map.rotateTo(map.getBearing() - 40, o); if (d.m === "right") map.rotateTo(map.getBearing() + 40, o); if (d.m === "in") map.zoomIn(o); if (d.m === "out") map.zoomOut(o); if (d.m === "flat") { const f = map.getPitch() > 20; map.easeTo({ pitch: f ? 0 : 64, bearing: f ? 0 : map.getBearing(), ...o }); b.textContent = f ? "Tilt" : "Flat"; b.setAttribute("aria-label", f ? "Tilt the view" : "Look straight down"); } } };
  const onInput = e => { const t = e.target; if (t.id === "aFind") return fill(); if (t.id === "aWho") state.who = t.value; else if (t.id === "aCol") state.colour = t.value; else if (t.dataset.t) state.types[t.dataset.t] = t.checked ? 1 : 0; else if (t.id === "aY0" || t.id === "aY1") { state.y0 = +$("#aY0").value || 1400; state.y1 = +$("#aY1").value || 2030; } else return; redraw(); };
  root.addEventListener("click", onClick); root.addEventListener("input", onInput);
  const api = { get map() { return map; }, choose, step, far, destroy() { gone = true; still(); root.removeEventListener("click", onClick); root.removeEventListener("input", onInput); map?.remove(); map = null; } }; return api;
}
