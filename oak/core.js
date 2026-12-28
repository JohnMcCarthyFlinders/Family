/* Data, the password gate and the family rules shared by every page.
   Nothing here holds family data: it is all read from ../data, the same files the original site uses. */
export const T = {};                       // P people, F families, S sources, HOME, R research, ...
/* Three trees, one set of files. Each address (../kennington/, ../mccarthy/, ../oak/) says which it is, and a
   family's own tree never mentions the other. */
export const TREE = {
  maternal: { side: "maternal", land: "kennington", dir: "kennington", brand: "Kennington", a: "The Irish", big: "Kennington", b: "family tree" },
  paternal: { side: "paternal", land: "mccarthy", dir: "mccarthy", brand: "McCarthy", a: "The", big: "McCarthy", b: "family tree" },
  "": { side: "", land: "both", dir: "oak", brand: "Our family", a: "The", big: "Kennington and McCarthy", b: "family tree" },
}[document.documentElement.dataset.side || ""];
export const SIDE = TREE.side;
export const TITLE = `${TREE.a} ${TREE.big} ${TREE.b}`;
export const title = () => `<i>${TREE.a}</i><b${SIDE ? "" : ' class="long"'}>${TREE.big}</b><i>${TREE.b}</i>`;
export const esc = s => String(s ?? "").replace(/[&<>"']/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));
export const store = { get(k, d) { try { return JSON.parse(localStorage.getItem(k)) ?? d; } catch (e) { return d; } }, set(k, v) { try { localStorage.setItem(k, JSON.stringify(v)); } catch (e) {} } };

/* ---- reading the data (the published copy is encrypted; a local copy is not) ---- */
let KEY = null;
const b64d = s => Uint8Array.from(atob(s), c => c.charCodeAt(0)), b64e = b => btoa(String.fromCharCode(...new Uint8Array(b)));
const get = async u => { const r = await fetch(u, { cache: "no-cache" }); if (!r.ok) throw new Error(`${u}: ${r.status}`); return r; };
const open = async buf => { const u = new Uint8Array(buf); return crypto.subtle.decrypt({ name: "AES-GCM", iv: u.slice(0, 12) }, KEY, u.slice(12)); };
async function unlock() {
  let cfg; try { cfg = await (await get("../data/crypt.json")).json(); } catch (e) { return; }
  const check = await (await get("../data/check.enc")).arrayBuffer();
  const attempt = async raw => { try { KEY = await crypto.subtle.importKey("raw", b64d(raw), { name: "AES-GCM" }, true, ["decrypt"]); await open(check); return true; } catch (e) { KEY = null; return false; } };
  let saved = null; try { saved = localStorage.getItem("ftKey") || sessionStorage.getItem("ftKey"); } catch (e) {}   // the same key as the original site, so one password opens both
  if (saved && await attempt(saved)) return;
  const main = document.getElementById("main"); document.body.classList.add("locked");
  main.innerHTML = `<form class="gate"><h1>${TITLE}</h1><p>This site is for the family. Please enter the password.</p>
    <label for="pw">Family password</label><input id="pw" type="password" autocomplete="current-password">
    <label class="ck"><input type="checkbox" id="keep" checked> Remember it on this device</label>
    <button class="btn main">Open the tree</button><p class="err" role="alert"></p></form>`;
  const f = main.querySelector("form"), pw = f.querySelector("#pw"), err = f.querySelector(".err"); pw.focus();
  await new Promise(done => f.onsubmit = async e => { e.preventDefault(); err.textContent = "Checking…";
    const base = await crypto.subtle.importKey("raw", new TextEncoder().encode(pw.value.trim()), "PBKDF2", false, ["deriveKey"]);
    const k = await crypto.subtle.deriveKey({ name: "PBKDF2", salt: b64d(cfg.salt), iterations: cfg.iter, hash: "SHA-256" }, base, { name: "AES-GCM", length: 256 }, true, ["decrypt"]);
    const raw = b64e(await crypto.subtle.exportKey("raw", k));
    if (await attempt(raw)) { try { (f.querySelector("#keep").checked ? localStorage : sessionStorage).setItem("ftKey", raw); } catch (e) {} document.body.classList.remove("locked"); main.innerHTML = `<p class="loading">Opening the family tree…</p>`; done(); }
    else { err.textContent = "That password is not right. Please try again."; pw.select(); } });
}
const json = async u => { if (!KEY) return (await get(u)).json(); return JSON.parse(new TextDecoder().decode(await open(await (await get(u + ".enc")).arrayBuffer()))); };
const SIDED = ["tree", "research", "media", "religion", "evidence", "pics", "certainty"], WHOLE = ["places", "geo", "essays"];
async function all() {
  if (KEY && "DecompressionStream" in window) try {          // one small compressed file, made by tools/publish.py
    const plain = await open(await (await get(new URL(`data/${SIDE || "all"}.bin`, import.meta.url))).arrayBuffer());
    return await new Response(new Blob([plain]).stream().pipeThrough(new DecompressionStream("gzip"))).json();
  } catch (e) { console.warn("Reading the separate files instead:", e.message); }
  const dir = SIDE ? `../data/${SIDE}/` : "../data/", out = {};
  await Promise.all([...SIDED.map(n => [n, dir]), ...WHOLE.map(n => [n, "../data/"])].map(async ([n, d]) => { out[n] = await json(`${d}${n}.json`).catch(e => { if (n === "tree") throw e; return /media|evidence|places|essays/.test(n) ? [] : {}; }); }));
  return out;
}
export async function load() {
  await unlock();
  const [d, contact] = await Promise.all([all(), json("../data/contact.json").catch(() => null)]);
  const t = d.tree;
  Object.assign(T, { D: t, P: t.people, F: t.families, S: t.sources || {}, HOME: t.home, R: d.research, PL: d.places, GEO: d.geo, REL: d.religion || {}, PICS: d.pics || {}, CERT: d.certainty || {},
    ESSAYS: (d.essays || []).filter(e => !SIDE || !e.side || e.side === SIDE), CONTACT: /^[^\s@?&]+@[^\s@?&]+$/.test(contact?.email || "") ? contact.email : "", MEDIA: {}, MBY: {} });
  [...(d.media || []), ...(d.evidence || [])].forEach(m => { T.MEDIA[m.id] = m; (m.people || []).forEach(p => (T.MBY[p] ??= []).push(m)); });
  const rank = m => m.cat === "photo" || m.cat === "portrait" ? 0 : m.cat === "headstone" ? 1 : m.cat === "record" ? 3 : 2;
  Object.values(T.MBY).forEach(a => a.sort((x, y) => rank(x) - rank(y) || (x.year || 9999) - (y.year || 9999)));
  recentRelatives();
  // A family's own tree opens on the couple its living relatives share: Percy and Olivia, or Robert and Catherine.
  const pa = parentsOf(T.HOME)[0]; T.START = SIDE ? P()[pa].famc[0] : T.HOME;
}

/* ---- people (and couples, whose id is their family's) ---- */
const P = () => T.P, F = () => T.F;
export const resolve = id => P()[id] ? id : T.D.merged?.[id] && P()[T.D.merged[id]] ? T.D.merged[id] : null;
export const name = id => { const p = P()[id]; return p ? [p.given, p.surname].filter(Boolean).join(" ") || "Name unknown" : "Name unknown"; };
export const couple = f => [T.F[f]?.husb, T.F[f]?.wife].filter(x => x && T.P[x]);
export const nameOf = id => T.P[id] ? name(id) : `${couple(id).map(short).join(" and ")} ${T.P[couple(id)[0]]?.surname || ""}`;
export const birthGeo = id => { const p = T.P[id]; if (!p || p.living) return null; const e = [birthEv(p), ...p.events].find(e => geo(e?.place)); return e ? geo(e.place) : null; };
export const familyPeople = lay => lay.nodes.filter(n => T.P[n.id]).length;
export const short = id => /\((\w+)\)/.exec(P()[id]?.given || "")?.[1] || (P()[id]?.given || "").split(" ")[0] || name(id);
export const ev = (p, t) => p.events.find(e => e.type === t);
export const birthEv = p => ev(p, "BIRT") || ev(p, "BAPM") || ev(p, "CHR");
export const deathEv = p => ev(p, "DEAT") || ev(p, "BURI");
export const yr = e => e?.sort ? e.sort[0] : null;
const yl = e => { const m = /^(bef|aft)\.?\s*(?:\S+\s+)*?(\d{4})/i.exec(e?.date || ""); return m && e.sort ? `${m[1].toLowerCase() === "bef" ? "before" : "after"} ${m[2]}` : yr(e); };
export function years(id) {
  const p = P()[id]; if (!p) return ""; if (p.living) return "Living";
  const b = yl(birthEv(p)), d = yl(deathEv(p)), dead = deathEv(p);
  if (b == null && d == null) return ""; if (b == null) return `Died ${/^(abt|about|est|cal)/i.test(dead.date || "") ? "about " : ""}${d}`; if (d == null) return dead ? `Born ${b}` : `Born ${b}`; return `${b} to ${d}`;
}
export const parentsOf = id => [...new Set((P()[id]?.famc || []).flatMap(f => F()[f] ? [F()[f].husb, F()[f].wife] : []))].filter(x => x && P()[x]);
export const childrenOf = id => [...new Set((P()[id]?.fams || []).flatMap(f => F()[f]?.chil || []))].filter(x => P()[x]);
export const birthKey = id => { const e = birthEv(P()[id]); return e?.sort ? e.sort[0] * 1e4 + e.sort[1] * 100 + e.sort[2] : 1e9; };
export const byBirth = (a, b) => birthKey(a) - birthKey(b);
export const siblingsOf = id => [...new Set((P()[id]?.famc || []).flatMap(f => F()[f]?.chil || []))].filter(x => x !== id && P()[x]).sort(byBirth);
/* children of one parent but not the other, where both couples are known */
const coupleKnown = id => P()[id].famc.some(f => F()[f] && (F()[f].apart || (F()[f].husb && F()[f].wife)));
export const halfOf = id => { const full = new Set(siblingsOf(id)); return !coupleKnown(id) ? [] : [...new Set(parentsOf(id).flatMap(childrenOf))].filter(x => x !== id && !full.has(x) && coupleKnown(x)).sort(byBirth); };
export const spouseIn = (f, id) => { const o = F()[f] && (F()[f].husb === id ? F()[f].wife : F()[f].husb); return P()[o] ? o : null; };
export const portraitOf = id => { const a = T.MBY[id] || []; return a.find(m => m.prim?.includes(id) && m.cat !== "document" && m.cat !== "record") || a.find(m => m.cat === "photo" || m.cat === "portrait"); };
export const mayBeLiving = p => p.living || (!deathEv(p) && (yr(birthEv(p)) ?? 0) > 1925);

/* ---- how two people are related ---- */
const ancMemo = {};
export function ancestors(id) { if (ancMemo[id]) return ancMemo[id]; const m = new Map([[id, 0]]), q = [id]; while (q.length) { const c = q.shift(); for (const p of parentsOf(c)) if (!m.has(p)) { m.set(p, m.get(c) + 1); q.push(p); } } return ancMemo[id] = m; }
const greats = n => n <= 0 ? "" : n === 1 ? "great-" : `${n}× great-`;
const ordinal = n => ["", "first", "second", "third", "fourth", "fifth", "sixth", "seventh", "eighth", "ninth", "tenth"][n] || `${n}th`;
export function blood(from, id) {
  if (from === id) return "self";
  const t = ancestors(id), h = ancestors(from); let best = null;
  for (const [c, a] of h) if (t.has(c)) { const b = t.get(c); if (!best || a + b < best[0] + best[1]) best = [a, b]; }
  if (!best) return null;
  const [a, b] = best, sx = P()[id].sex, g = (m, f, u) => sx === "M" ? m : sx === "F" ? f : u;
  if (a === 0) return b === 1 ? g("son", "daughter", "child") : greats(b - 2) + g("grandson", "granddaughter", "grandchild");
  if (b === 0) return a === 1 ? g("father", "mother", "parent") : greats(a - 2) + g("grandfather", "grandmother", "grandparent");
  if (a === 1 && b === 1) return (halfOf(from).includes(id) ? "half-" : "") + g("brother", "sister", "sibling");
  if (a === 1) return (b === 2 ? "" : b === 3 ? "grand-" : greats(b - 3) + "grand-") + g("nephew", "niece", "niece or nephew");
  if (b === 1) return (a === 2 ? "" : greats(a - 2)) + g("uncle", "aunt", "aunt or uncle");
  const r = Math.abs(a - b); return `${ordinal(Math.min(a, b) - 1)} cousin${r ? ` ${r === 1 ? "once" : r === 2 ? "twice" : r + " times"} removed` : ""}`;
}
export function relation(from, id) {
  if (T.F[from]) { const from0 = from, c = couple(from), r = c.map(x => blood(x, id)); if (r.includes("self")) return ""; if (r[0] && r[0] === r[1]) return `${r[0]} of ${nameOf(from)}`; const i = r.findIndex(Boolean); if (i >= 0) return `${r[i]} of ${name(c[i])}`; from = c[0]; for (const f of P()[id].fams) { const s = spouseIn(f, id); if (s && c.some(x => blood(x, s))) return `married to ${name(s)}, ${relation(from0, s)}`; } return "related by marriage"; }
  let r = blood(from, id); if (r) return r === "self" ? "" : `${r} of ${name(from)}`;
  for (const f of P()[id].fams) { const s = spouseIn(f, id); if (s) { r = blood(from, s); if (r) return r === "self" ? `partner of ${name(from)}` : `married to ${name(s)}, ${r} of ${name(from)}`; } }
  return "related by marriage";
}
/* John's parents, grandparents and all their descendants, with partners: their pages say the work on them is still to come. */
function recentRelatives() {
  const set = new Set(), gp = parentsOf(T.HOME).flatMap(parentsOf), down = id => { if (set.has(id)) return; set.add(id); P()[id].fams.forEach(f => { const s = spouseIn(f, id); if (s) set.add(s); }); childrenOf(id).forEach(down); };
  gp.forEach(g => { if (set.has(g)) set.delete(g); down(g); }); parentsOf(T.HOME).forEach(p => set.add(p)); set.add(T.HOME); T.RECENT = set;
}

/* ---- certainty of a parent link: colours fixed by John (never red) ---- */
export const LEVELS = { proven: ["Proven", "A record names the parent, or the family knows it first-hand"], probable: ["Probable", "Good evidence, not yet proved from an original record"], tentative: ["Tentative", "Needs more research before it is relied on"] };
export const certOf = (c, p) => { const x = T.CERT[`${c}>${p}`]; return x ? { lv: x[0], why: x[1] } : null; };

/* ---- places ---- */
export const geo = pl => { const g = pl ? T.GEO[pl.trim()] : null; return g && !g.level ? g : null; };
export const placeFor = s => s ? T.PL.find(p => p.match.some(m => s.toLowerCase().includes(m))) || null : null;
const SLUG = { laois: "queens", offaly: "kings", derry: "londonderry" };
const COUNTY = /\b(antrim|armagh|carlow|cavan|clare|cork|derry|londonderry|donegal|down|dublin|fermanagh|galway|kerry|kildare|kilkenny|laois|leitrim|limerick|longford|louth|mayo|meath|monaghan|offaly|roscommon|sligo|tipperary|tyrone|waterford|westmeath|wexford|wicklow)\b/g;
export const inIreland = g => g && g.lat > 51.3 && g.lat < 55.5 && g.lon > -10.8 && g.lon < -5.4;
/* which county map sheets to lay down for a place */
export function sheets(pl) { const g = geo(pl); if (!inIreland(g)) return []; const m = `${pl} ${g.q || ""}`.toLowerCase().match(COUNTY) || []; if (/carrick-on-suir|carrick on suir/i.test(pl)) m.push("tipperary", "waterford", "kilkenny"); return [...new Set(m.map(c => SLUG[c] || c))]; }
export const NLS = "https://mapseries-tilesets.s3.amazonaws.com/";
export const commons = (f, w = 640) => `https://commons.wikimedia.org/wiki/Special:FilePath/${encodeURIComponent(f)}?width=${w}`;
export const commonsPage = f => `https://commons.wikimedia.org/wiki/File:${encodeURIComponent(f.replace(/ /g, "_"))}`;
export const safeUrl = u => /^https?:\/\//i.test(u) ? u : "#";
export const media = f => /^https?:/.test(f) ? f : "../" + f;      // pictures are the original site's own files
