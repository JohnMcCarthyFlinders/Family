import { T, groundFor, SIDE, SIDE_NAME, load, esc, store, resolve, name, short, years, ev, birthEv, deathEv, yr, parentsOf, childrenOf, siblingsOf, spouseIn, byBirth, birthKey, portraitOf, mayBeLiving, relation, blood, LEVELS, certOf, geo, placeFor, commons, commonsPage, safeUrl, media } from "./core.js";
import { INITIALS } from "./initials.js";
import { mountOak } from "./oak.js";
import { lifeMap, roundel, topPlaces } from "./maps.js";
const $ = (s, e = document) => e.querySelector(s), main = $("#main"), dlg = $("#dlg");
const cap = s => s ? s[0].toUpperCase() + s.slice(1) : s, plural = (n, a, b) => `${n} ${n === 1 ? a : b || a + "s"}`;
const oldSite = h => `../${SIDE ? `?side=${SIDE}` : ""}${h}`;
let focus, oak = null, lifemap = null;

/* ---------- small pieces ---------- */
const person = (id, note = "") => { const pt = portraitOf(id); return `<a class="who" href="#/person/${id}">${pt && !pt.held ? `<img src="${esc(media(pt.thumb || pt.file))}" alt="" loading="lazy">` : `<span class="ini" aria-hidden="true">${esc((T.P[id].given || "?")[0])}</span>`}<span><b>${esc(name(id))}</b><small>${esc(years(id) || "Dates not known")}</small>${note}</span></a>`; };
const cert = (c, p) => { const x = certOf(c, p); return x ? `<small class="cert ${x.lv}">${LEVELS[x.lv][0]} link</small>` : ""; };
/* Bold and lists, as used in data/research.json */
const fmt = s => esc(s).replace(/\*\*(.+?)\*\*/g, "<b>$1</b>");
const NOTE = /^\*\*(What changed|Where the confusion came from)\.\*\*/;
function prose(t) { const ls = t.trim().split("\n"), li = ls.filter(l => /^- /.test(l)); if (!li.length) return `<p>${fmt(t)}</p>`; const lead = ls.filter(l => !/^- /.test(l)).join(" "); return (lead ? `<p>${fmt(lead)}</p>` : "") + `<ul>${li.map(l => `<li>${fmt(l.slice(2))}</li>`).join("")}</ul>`; }
function initial(ch) {
  const g = INITIALS[ch.normalize("NFD")[0].toUpperCase()]; if (!g) return `<span class="initial plain">${esc(ch)}</span>`;
  return `<svg class="initial" viewBox="${g.b.join(" ")}" style="width:${(g.b[2] * .043).toFixed(2)}em;height:${(g.b[3] * .043).toFixed(2)}em"><path d="${g.d}"/>${g.o.map(o => `<circle cx="${o[0]}" cy="${o[1]}" r="1.35"/>`).join("")}</svg>`;
}
/* A paragraph opening in the manner of the Irish manuscripts: a large initial ringed with red dots,
   then letters that shrink step by step to the size of the text. */
function opening(t) {
  const m = /^([A-Za-zÀ-ž])([^\s*]*(?:\s[^\s*]+){0,2})([\s\S]*)$/.exec(t.trim()); if (!m || /\n- /.test(t)) return prose(t);
  const run = [...m[2]].slice(0, 16), rest = [...m[2]].slice(16).join(""), n = run.length;
  const small = run.map((c, i) => `<i style="font-size:${(1.75 - .7 * (i + 1) / n).toFixed(2)}em">${esc(c)}</i>`).join("");
  return `<p class="opening"><span class="sr">${esc(m[1] + m[2])}</span><span aria-hidden="true">${initial(m[1])}<span class="dim">${small}</span>${esc(rest)}</span>${fmt(m[3])}</p>`;
}
const at = e => e.place ? `${/^\d/.test(e.place) ? " at " : " in "}${e.place}` : "";
const on = e => !e.date ? "" : /^\d{1,2}\s/.test(e.date) ? ` on ${e.date}` : /^(abt|about|bef|aft|est|c\.?\s?\d|between|from)/i.test(e.date) ? ` ${e.date.replace(/^abt\.?/i, "about").replace(/^bef\.?/i, "before").replace(/^aft\.?/i, "after").replace(/^est\.?/i, "about")}` : ` in ${e.date}`;
function summary(id) {                          // for anyone without a researched biography
  const p = T.P[id]; if (mayBeLiving(p)) return "";
  const he = p.sex === "F" ? "She" : p.sex === "M" ? "He" : "They", b = birthEv(p), d = ev(p, "DEAT"), bu = ev(p, "BURI"), par = parentsOf(id), out = [];
  let s = name(id) + (b ? ` was ${b.type === "BIRT" ? "born" : "baptised"}${on(b)}${at(b)}` : " is on the tree without a recorded birth");
  if (par.length) s += `, ${p.sex === "F" ? "daughter" : p.sex === "M" ? "son" : "child"} of ${par.map(name).join(" and ")}`; out.push(s + ".");
  const oc = ev(p, "OCCU"); if (oc) out.push(`Occupation: ${(oc.value || oc.label || "").toLowerCase()}.`);
  p.fams.forEach(f => { const sp = spouseIn(f, id), m = T.F[f].events.find(e => e.type === "MARR"), k = T.F[f].chil.filter(c => T.P[c]); if (sp) out.push(`${he} married ${name(sp)}${m ? on(m) + at(m) : ""}.`); if (k.length) out.push(`${plural(k.length, "child is", "children are")} recorded.`); });
  if (d && (d.date || d.place)) out.push(`${he} died${on(d)}${at(d)}.`); if (bu && (bu.date || bu.place)) out.push(`${he} was buried${at(bu)}.`);
  return out.join(" ");
}

/* ---------- the opening page ---------- */
function key() {
  return `<div class="key"><h2>What the leaf colours mean</h2><ul>${Object.entries(LEVELS).map(([k, v]) => `<li><i class="${k}"></i><span><b>${v[0]}</b> ${esc(v[1].charAt(0).toLowerCase() + v[1].slice(1))}</span></li>`).join("")}<li><i class="marriage"></i><span><b>Married in</b> a husband, wife or partner</span></li></ul></div>`;
}
function homeText() {
  const n = oak?.layout ? ` ${oak.layout.count} people are shown here.` : "";
  return `<h1>The McCarthy family oak${SIDE ? `<span class="sub">${SIDE_NAME[SIDE]}</span>` : ""}</h1>
    <p>The roots are ancestors. The branches are cousins and their families. Each spray of leaves is one person: choose one to read about them.<span class="cnt">${n}</span></p>
    <div class="centre"><p>The tree is centred on <b>${esc(name(focus))}</b>.</p>
      <button class="btn main" data-act="self">Find yourself</button>${focus !== T.HOME ? `<button class="btn" data-act="home">Centre on ${esc(name(T.HOME))}</button>` : ""}</div>${key()}`;
}
function pickText(id) {
  const pt = portraitOf(id), b = birthEv(T.P[id]), pl = b?.place || T.P[id].events.find(e => e.place)?.place, g = !T.P[id].living && geo(pl), bio = T.R[id]?.bio?.split(/\n\s*\n/)[0], rel = relation(focus, id);
  return `<button class="btn back" data-act="unpick">Back to the introduction</button>
    <div class="card" aria-live="polite">${pt && !pt.held ? `<img class="face" src="${esc(media(pt.file))}" alt="${esc(pt.title)}">` : g ? roundel(pl, 190) : ""}
    <h1 class="nm">${esc(name(id))}</h1><p class="yrs">${esc(years(id))}</p>${rel ? `<p class="rel">${esc(cap(rel))}</p>` : ""}
    ${pl ? `<p class="where">${esc(pl.replace(/, (United )?Ireland$/, ""))}</p>` : ""}${bio && !mayBeLiving(T.P[id]) ? `<p>${fmt(bio.length > 240 ? bio.slice(0, bio.lastIndexOf(" ", 240)) + "…" : bio)}</p>` : ""}
    <a class="btn main" href="#/person/${id}">Read ${esc(short(id))}’s page</a>${id !== focus ? `<button class="btn" data-act="centre" data-id="${id}">Centre the tree here</button>` : ""}</div>`;
}
async function viewOak(id) {
  if (id && id !== focus) { focus = id; store.set("oak-focus", id); }
  document.title = SIDE ? `The McCarthy family oak: ${SIDE_NAME[SIDE].toLowerCase()}` : "The McCarthy family oak";
  main.innerHTML = `<section class="hero"><div class="intro" id="intro">${homeText()}</div>
    <div class="stage"><div id="oak"></div>
      <div class="views" role="group" aria-label="Move around the tree"><button data-v3="whole" aria-pressed="true">Whole tree</button><button data-v3="roots" aria-pressed="false">Roots</button><button data-v3="branches" aria-pressed="false">Branches</button><button data-v3="ground" aria-pressed="false">Old map</button>
        <span class="turn"><button data-turn="-1" aria-label="Turn left">↶</button><button data-turn="1" aria-label="Turn right">↷</button><button data-zoom=".8" aria-label="Closer">+</button><button data-zoom="1.25" aria-label="Further away">−</button></span></div>
    </div></section>
    <section class="ground"><h2>The ground they grew in</h2><p class="lead">${groundFor(focus) !== "both" ? `The oak stands on the first six-inch Ordnance Survey map of ${groundFor(focus) === "paternal" ? "Kilfinane, Co. Limerick" : "Piltown, Co. Kilkenny"}.` : "The oak stands on two pieces of the first six-inch Ordnance Survey maps of Ireland, begun before the Famine: Kilfinane for the McCarthys and Piltown for the Kenningtons."} Below are the places with the most people on the tree.</p>
      <div class="places">${topPlaces(6).map(x => `<a href="#/place/${x.pl.key}">${roundel(x.at, 250)}<b>${esc(x.pl.name)}</b><small>${plural(x.n, "person", "people")}</small></a>`).join("")}</div></section>`;
  oak = await mountOak($("#oak"), { focus, onPick: i => { $("#intro").innerHTML = pickText(i); $("#intro").classList.add("picked"); if (innerWidth < 900) $("#intro").scrollIntoView({ behavior: "smooth", block: "start" }); } });
  if (!oak || !$("#oak")) return;
  $("#intro .cnt") && ($("#intro .cnt").textContent = ` ${oak.layout.count} people are shown here.`);
  if (oak.kind === "flat") document.querySelectorAll("[data-v3=ground]").forEach(b => b.remove());
  $("#foot .flat")?.remove(); $("#foot").insertAdjacentHTML("afterbegin", `<p class="flat"><button class="btn" data-act="flat">${oak.kind === "3d" ? "Show the tree flat" : "Show the tree in 3D"}</button></p>`);
}

/* ---------- a person's page ---------- */
const HIDE = new Set(["CREM"]);
function viewPerson(id) {
  const p = T.P[id], r = T.R[id], living = mayBeLiving(p), pt = portraitOf(id), rel = relation(focus, id), first = short(id);
  document.title = `${name(id)}: the McCarthy family oak`;
  const cites = [], cite = l => (l || []).map(c => { const k = c.s + "|" + (c.page || ""); let i = cites.findIndex(x => x.k === k); if (i < 0) { cites.push({ ...c, k }); i = cites.length - 1; } return i + 1; });
  const sup = l => l?.length ? `<sup>${cite(l).map(n => `<a href="#cite-${n}" data-cite="${n}" aria-label="Source ${n}">${n}</a>`).join(" ")}</sup>` : "";
  const nameSup = sup(p.cites);
  // the life, in order; anything with a known spot on the map gets a number
  const evs = p.events.filter(e => !HIDE.has(e.type)).map(e => ({ ...e })); p.fams.forEach(f => (T.F[f]?.events || []).forEach(e => evs.push({ ...e, spouse: spouseIn(f, id) })));
  const k = e => e.sort ? e.sort[0] * 1e4 + e.sort[1] * 100 + e.sort[2] : 1e9; evs.sort((a, b) => k(a) - k(b));
  const stops = []; if (!living) evs.forEach(e => { const g = geo(e.place); if (!g) return; let s = stops.find(x => x.g.lat === g.lat && x.g.lon === g.lon); if (!s) stops.push(s = { g, place: e.place, n: stops.length + 1, evs: [] }); s.evs.push(e); e.stop = s.n; });
  const life = evs.map(e => `<li>${e.stop ? `<button class="stop" data-stop="${e.stop}" aria-label="Show place ${e.stop} on the map">${e.stop}</button>` : `<span class="stop none" aria-hidden="true"></span>`}<div><b>${esc(e.label)}${e.spouse ? ` to <a href="#/person/${e.spouse}">${esc(name(e.spouse))}</a>` : ""}</b>${e.date ? ` <span class="date">${esc(e.date)}</span>` : ""}${sup(e.cites)}${e.place ? `<br>${esc(e.place)}` : ""}${[e.value, e.desc, e.note].filter(Boolean).map(x => `<br><span class="nt">${esc(x)}</span>`).join("")}</div></li>`).join("");
  const paras = r?.bio?.trim() ? r.bio.split(/\n\s*\n/).filter(t => !NOTE.test(t.trim())) : [];
  const bio = paras.length ? opening(paras[0]) + paras.slice(1).map(prose).join("") : living ? `<p>To protect ${esc(first)}’s privacy, only name, family links and home town are shown here.</p>` : opening(summary(id)) + `<p class="nt">This is a short summary of what the tree records. A fuller account has not been written yet.</p>`;
  const place = !living && placeFor(birthEv(p)?.place || stops[0]?.place), pics = T.PICS[id] || [];
  const fig = pt && !pt.held ? `<figure class="portrait"><button data-img="${esc(pt.id)}" aria-label="Enlarge the picture"><img src="${esc(media(pt.file))}" alt="${esc(pt.title)}"></button><figcaption>${esc(pt.title)}</figcaption></figure>` : "";
  const all = (T.MBY[id] || []).filter(m => m !== pt), ph = all.filter(m => m.cat !== "record"), rc = all.filter(m => m.cat === "record");
  const thumbs = l => `<div class="thumbs">${l.map(m => `<button data-img="${esc(m.id)}">${m.held ? `<span class="held">Newspaper of ${esc(m.year)}: summary only</span>` : `<img loading="lazy" src="${esc(media(m.thumb || m.file))}" alt="">`}<span>${esc(m.title)}</span></button>`).join("")}</div>`;
  const par = parentsOf(id), sib = siblingsOf(id), why = [...new Map(par.map(x => certOf(id, x)).filter(Boolean).map(c => [c.why, c])).values()];
  const fams = p.fams.map(f => { const s = spouseIn(f, id), kids = T.F[f].chil.filter(c => T.P[c]).sort(byBirth); return `<div class="union">${s ? person(s) : ""}${kids.length ? `<p class="kl">${s ? "Their children" : "Children"}</p><div class="kids">${kids.map(c => person(c, cert(c, id))).join("")}</div>` : ""}</div>`; }).join("");
  const link = x => x.url ? `<li><a href="${esc(safeUrl(x.url))}" target="_blank" rel="noopener">${esc(x.label)}</a></li>` : `<li>${esc(x.label)}</li>`;
  const extra = r ? r.bio.split(/\n\s*\n/).filter(t => NOTE.test(t.trim())) : [], fx = T.D.notes?.[id] || [], nNotes = (r?.checks?.length || 0) + (r?.searched?.length || 0) + fx.length + extra.length;
  const essays = T.ESSAYS.filter(e => JSON.stringify(e.blocks).includes(`[[${id}|`));
  main.innerHTML = `<article class="page person">
    <header class="ph"><p class="crumb"><a href="#/">Back to the oak</a></p><h1>${esc(name(id))}</h1><p class="yrs">${esc(years(id))}${nameSup}</p>${rel ? `<p class="rel">${esc(cap(rel))}</p>` : ""}
      ${p.aka?.length ? `<p class="aka">Also recorded as ${p.aka.map(esc).join("; ")}</p>` : ""}${p.placeholder ? `<p class="aka">The name of this ancestor is not known yet. The page keeps the research done so far.</p>` : ""}</header>
    <div class="top ${fig ? "" : "one"}"><div class="bio">${bio}${essays.map(e => `<p>There is more in the essay <a href="${esc(oldSite(`#/essays/${e.id}`))}">${esc(e.title)}</a>.</p>`).join("")}
      ${T.RECENT.has(id) ? `<aside class="recent"><p>So far this work has concentrated on the older generations. More will be done on recent relatives in future. If there is anything you would like included here, please email it in. There is only room for a few photos on each entry.</p>${T.CONTACT ? `<button class="btn main" data-act="tell" data-id="${id}">Add what you know</button>` : ""}</aside>` : T.CONTACT && !p.placeholder ? `<p><button class="btn" data-act="tell" data-id="${id}">Add what you know</button></p>` : ""}</div>${fig}</div>
    ${stops.length ? `<section class="life"><h2>${esc(first)}’s places</h2><div class="maprow"><div class="mapbox"><div class="eras" role="group" aria-label="Choose the map"></div><div id="map"></div></div><ol class="events">${life}</ol></div></section>`
      : !living && life ? `<section><h2>${esc(first)}’s life</h2><ol class="events wide">${life}</ol></section>` : ""}
    <section class="fam"><h2>Family</h2><div class="famgrid"><div><h3>Parents</h3>${par.length ? par.map(x => person(x, cert(id, x))).join("") + why.map(c => `<p class="why ${c.lv}">${esc(c.why.replace(/^probable[,:.]?\s*(parents added:\s*)?/i, ""))}</p>`).join("") : `<p class="nt">Not known yet</p>`}
      ${sib.length ? `<h3>Brothers and sisters</h3>${sib.map(x => person(x)).join("")}` : ""}</div><div><h3>${p.fams.length > 1 ? "Marriages and children" : "Husband, wife and children".replace("Husband, wife", p.sex === "M" ? "Wife" : p.sex === "F" ? "Husband" : "Partner")}</h3>${fams || `<p class="nt">None recorded</p>`}</div></div>
      <p><button class="btn" data-act="centre" data-id="${id}">See ${esc(first)} at the centre of the oak</button></p></section>
    ${ph.length ? `<section><h2>Photographs and documents</h2>${thumbs(ph)}</section>` : ""}
    ${rc.length ? `<section><h2>Records seen</h2><p class="lead">Pictures of the records this page relies on. Choose one to enlarge it.</p>${thumbs(rc)}</section>` : ""}
    ${pics.length ? `<section><h2>Places and times</h2><div class="views2">${pics.map(q => `<figure><a href="${esc(commonsPage(q.file))}" target="_blank" rel="noopener"><img loading="lazy" src="${esc(commons(q.file, 520))}" alt="${esc(q.title)}"></a><figcaption>${esc(q.title)}<small>${esc(q.author)}, ${esc(q.licence)}, Wikimedia Commons</small></figcaption></figure>`).join("")}</div></section>` : ""}
    ${place ? `<p class="toplace"><a href="#/place/${place.key}">More of the family in ${esc(place.name.split(",")[0])}</a></p>` : ""}
    ${r?.records?.length || r?.refs?.length || cites.length ? `<details class="fold"><summary>Sources and records</summary><div>${r?.records?.length ? `<h3>Records</h3><ul>${r.records.map(link).join("")}</ul>` : ""}${r?.refs?.length ? `<h3>Further reading</h3><ul>${r.refs.map(link).join("")}</ul>` : ""}${cites.length ? `<h3>Sources in the tree</h3><ol>${cites.map((c, i) => `<li id="cite-${i + 1}">${esc(T.S[c.s]?.title || "Source")}${c.page ? `. ${esc(c.page)}` : ""}${c.url ? ` <a href="${esc(safeUrl(c.url))}" target="_blank" rel="noopener">View the original record</a>` : ""}</li>`).join("")}</ol>` : ""}</div></details>` : ""}
    ${nNotes ? `<details class="fold"><summary>Research notes</summary><div>${extra.map(prose).join("")}${r?.checks?.length ? `<h3>Open questions and leads</h3><ul>${r.checks.map(c => `<li>${esc(c)}</li>`).join("")}</ul>` : ""}${r?.searched?.length ? `<h3>Searches already made</h3><ul>${[...r.searched].sort((a, b) => (b.date || "").localeCompare(a.date || "")).map(x => `<li><b>${x.url ? `<a href="${esc(safeUrl(x.url))}" target="_blank" rel="noopener">${esc(x.where)}</a>` : esc(x.where)}</b> (${esc(x.date)}): ${esc(x.what)} <br>${esc(x.found)}</li>`).join("")}</ul>` : ""}${fx.length ? `<h3>Tidied in this viewer</h3><ul>${fx.map(c => `<li>${esc(c)}</li>`).join("")}</ul>` : ""}</div></details>` : ""}
  </article>`;
  if (stops.length) lifeMap($("#map"), $(".eras"), stops, { born: yr(birthEv(p)) }).then(m => lifemap = m).catch(e => { console.warn(e); $(".mapbox").innerHTML = `<p class="nt">The map could not be loaded. Check your internet connection and open the page again.</p>`; });
}

/* ---------- a place ---------- */
function viewPlace(key) {
  const pl = T.PL.find(x => x.key === key); if (!pl) return viewOak();
  const who = Object.keys(T.P).filter(i => !T.P[i].living && T.P[i].events.some(e => placeFor(e.place) === pl)).sort(byBirth);
  const spots = new Map(); who.forEach(i => T.P[i].events.forEach(e => { const g = geo(e.place); if (g && placeFor(e.place) === pl) { const k = `${g.lat},${g.lon}`; if (!spots.has(k)) spots.set(k, { g, place: e.place, n: spots.size + 1, evs: [] }); } }));
  document.title = `${pl.name}: the McCarthy family oak`;
  main.innerHTML = `<article class="page"><header class="ph"><p class="crumb"><a href="#/">Back to the oak</a></p><h1>${esc(pl.name.split(",")[0])}</h1><p class="yrs">${esc(pl.name.split(",").slice(1).join(",").trim())}</p></header>
    <div class="top ${pl.img ? "" : "one"}"><div class="bio">${opening(pl.blurb || pl.name)}</div>${pl.img ? `<figure class="portrait"><img src="${esc(commons(pl.img.file, 640))}" alt="${esc(pl.name)}"><figcaption>${esc(pl.name)}<small>${esc(pl.img.author)}, ${esc(pl.img.licence)}, <a href="${esc(commonsPage(pl.img.file))}" target="_blank" rel="noopener">Wikimedia Commons</a></small></figcaption></figure>` : ""}</div>
    ${spots.size ? `<section class="life"><h2>On the old maps</h2><div class="mapbox tall"><div class="eras" role="group" aria-label="Choose the map"></div><div id="map"></div></div></section>` : ""}
    <section class="fam"><h2>${plural(who.length, "person", "people")} with a record here</h2><div class="kids many">${who.map(i => person(i)).join("")}</div></section></article>`;
  if (spots.size) lifeMap($("#map"), $(".eras"), [...spots.values()], { path: false }).then(m => lifemap = m).catch(() => {});
}

/* ---------- windows ---------- */
const openDlg = (h, cls = "") => { dlg.className = cls; dlg.innerHTML = `<button class="btn x" data-act="close">Close</button>${h}`; if (!dlg.open) dlg.showModal(); };
const plain = s => s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "");
let INDEX = null;
function finder({ title, lead, note, act, first }) {
  INDEX ??= Object.keys(T.P).map(i => ({ i, t: plain([name(i), ...(T.P[i].aka || []), ...T.P[i].events.map(e => e.place || "")].join(" ")), n: plain(name(i)) }));
  openDlg(`<h2 id="dlgH">${title}</h2>${lead}<label for="fq">${act === "self" ? "Your name, or the name of your nearest ancestor on the tree" : "Name or place"}</label><input id="fq" type="search" autocomplete="off"><div class="hits" id="hits" aria-live="polite"></div>${note || ""}`, "finder");
  const q = $("#fq"), hits = $("#hits"), draw = () => {
    const w = plain(q.value.trim()).split(/\s+/).filter(Boolean);
    const l = w.length ? INDEX.filter(x => w.every(k => x.t.includes(k))).sort((a, b) => w.filter(k => b.n.includes(k)).length - w.filter(k => a.n.includes(k)).length || birthKey(b.i) - birthKey(a.i)).slice(0, 40).map(x => x.i) : first || [];
    hits.innerHTML = l.length ? l.map(i => `<button data-act="${act}-pick" data-id="${i}"><b>${esc(name(i))}</b><small>${esc([years(i), birthEv(T.P[i])?.place?.split(",").slice(0, 2).join(",")].filter(Boolean).join(", "))}</small></button>`).join("") : w.length ? `<p>No one on the tree matches “${esc(q.value)}”. Try only a surname, or a different spelling.</p>` : ""; };
  q.oninput = draw; q.onkeydown = e => { if (e.key === "Enter") { e.preventDefault(); $("button", hits)?.click(); } }; draw(); q.focus();
}
const findPerson = () => finder({ title: "Find a person", lead: "", act: "find" });
const findSelf = () => finder({ title: "Find yourself", act: "self",
  lead: `<p class="priv"><b>Most living relatives are not on the tree, to protect their privacy.</b> If you are not here, choose your nearest direct ancestor instead: a parent, a grandparent or a great-grandparent. The tree will then grow from them.</p>`,
  first: [...T.RECENT].filter(i => blood(T.HOME, i)).sort(byBirth).slice(0, 60) });
function share() {
  const base = location.origin + location.pathname, rows = SIDE ? [[SIDE_NAME[SIDE], `${base}?side=${SIDE}`]] : [["The whole tree", base], ["Father’s side only", `${base}?side=paternal`], ["Mother’s side only", `${base}?side=maternal`]];
  openDlg(`<h2 id="dlgH">Share the tree</h2><p>Each link opens this site with only the people, places and records on that side.</p><ul class="links">${rows.map(([n, u]) => `<li><b>${n}</b><button class="btn" data-act="copy" data-u="${esc(u)}">Copy link</button></li>`).join("")}</ul><p>Everyone needs the family password to open it.</p>`);
}
function picture(id) {
  const m = T.MEDIA[id]; if (!m) return;
  openDlg(`<h2 id="dlgH">${esc(m.title)}</h2>${m.held ? `<p>The cutting is not shown, because the newspaper is less than 70 years old and may still be in copyright. What it says is summarised here.</p>` : `<a href="${esc(media(m.file))}" target="_blank" rel="noopener"><img class="big" src="${esc(media(m.file))}" alt="${esc(m.title)}"></a>`}
    ${m.date || m.place ? `<p class="nt">${esc([m.date, m.place].filter(Boolean).join(", "))}</p>` : ""}${m.desc ? `<p>${esc(m.desc)}</p>` : ""}${m.url ? `<p><a href="${esc(safeUrl(m.url))}" target="_blank" rel="noopener">Open the original record</a>${m.via ? ` (${esc(m.via)})` : ""}</p>` : m.via ? `<p>From the ${esc(m.via)}.</p>` : ""}
    <p>${(m.people || []).filter(x => T.P[x]).map(x => `<a href="#/person/${x}">${esc(name(x))}</a>`).join(", ")}</p>`, "pic");
}
/* Writes an email in the visitor's own mail app; the site sends and stores nothing (same as the original site). */
const KINDS = ["A correction", "A story or memory", "A missing date, place or relative", "A photo or document"];
function tell(id) {
  openDlg(`<form><h2 id="dlgH">Add what you know</h2><p>About <b>${esc(name(id))}</b></p><fieldset><legend>What are you sending?</legend>${KINDS.map(k => `<label class="ck"><input type="checkbox" name="kind" value="${k}"> ${k}</label>`).join("")}</fieldset>
    <label for="tm">What would you like to tell us?</label><textarea id="tm" rows="6"></textarea><label for="th">How do you know?</label><input id="th" type="text" placeholder="A family story, a letter, a gravestone…"><label for="tw">Your name, and how you are related</label><input id="tw" type="text" autocomplete="name">
    <label class="ck"><input type="checkbox" id="tc"> You may name me on the site as the source</label><p>Please leave out private details about anyone living. John reads everything before it goes on the site.</p><p class="err" role="alert"></p><button class="btn main">Write the email</button></form>`, "tell");
  $("form", dlg).onsubmit = e => {
    e.preventDefault(); const kinds = [...dlg.querySelectorAll("[name=kind]:checked")].map(i => i.value), msg = $("#tm").value.trim(), photo = kinds.includes(KINDS[3]);
    if (!msg && !photo) { $(".err", dlg).textContent = "Please write something first, or tick the photo box."; $("#tm").focus(); return; }
    const link = location.origin + location.pathname + location.search + "#/person/" + id, yy = years(id), about = `${name(id)}${yy ? ` (${yy})` : ""}`;
    const text = `About: ${about}\r\n${link}\r\n\r\n${kinds.length ? `Sending: ${kinds.join("; ")}\r\n` : ""}${msg}\r\n\r\nHow I know: ${$("#th").value.trim() || "(not given)"}\r\nFrom: ${$("#tw").value.trim() || "(not given)"}\r\nName me as the source: ${$("#tc").checked ? "yes" : "no"}\r\nEntry: ${id}`;
    const url = b => `mailto:${T.CONTACT}?subject=${encodeURIComponent(`Family site: ${about}`)}&body=${encodeURIComponent(b)}`, long = url(text).length > 1900, copy = () => navigator.clipboard?.writeText(text).catch(() => {});
    if (long) copy(); const href = url(long ? `About: ${about}\r\n${link}\r\n\r\n(Paste your message here)` : text);
    openDlg(`<h2 id="dlgH">Now press send in your email</h2><p>${long ? "Your message is long, so the email opens nearly empty. <b>Paste your message into it</b>: it has been copied if your browser allows that." : "Your email app should have opened with the message written out."}${photo ? " <b>Attach your photo or document</b> before you send it." : ""}</p><p>If no email opened, copy this message and send it to <b>${esc(T.CONTACT)}</b>.</p><pre></pre><p><a class="btn main" id="again">Open the email again</a></p>`, "tell");
    $("pre", dlg).textContent = text; $("#again").href = href; location.href = href;
  };
}

/* ---------- everything clickable ---------- */
const ACTS = {
  find: findPerson, share, self: findSelf, close: () => dlg.close(),
  bigger() { const on = !document.documentElement.classList.contains("big"); document.documentElement.classList.toggle("big", on); store.set("oak-big", on); $("#bigBtn").setAttribute("aria-pressed", on); oak?.relabel(); },
  home: () => { location.hash = `#/oak/${T.HOME}`; }, centre: b => { dlg.open && dlg.close(); const h = `#/oak/${b.dataset.id}`; location.hash === h ? route() : location.hash = h; },
  unpick() { oak?.clear(); $("#intro").innerHTML = homeText(); $("#intro").classList.remove("picked"); },
  "find-pick": b => { dlg.close(); location.hash = `#/person/${b.dataset.id}`; }, "self-pick": b => ACTS.centre(b),
  copy: async b => { try { await navigator.clipboard.writeText(b.dataset.u); b.textContent = "Copied"; } catch (e) { b.insertAdjacentHTML("afterend", `<code>${esc(b.dataset.u)}</code>`); b.remove(); } },
  tell: b => tell(b.dataset.id), flat() { store.set("oak-flat", oak?.kind === "3d"); route(); },
};
document.addEventListener("click", e => {
  const b = e.target.closest("[data-act],[data-v3],[data-turn],[data-zoom],[data-img],[data-stop],[data-cite]"); if (e.target === dlg) return dlg.close(); if (!b) { if (e.target.closest("dialog a[href^='#']")) dlg.close(); return; }
  const d = b.dataset; if (!T.P && d.act !== "bigger") return;
  if (d.act) ACTS[d.act]?.(b);
  else if (d.v3) { oak?.show(d.v3); document.querySelectorAll("[data-v3]").forEach(x => x.setAttribute("aria-pressed", x === b)); }
  else if (d.turn) oak?.turn(+d.turn); else if (d.zoom) oak?.zoom(+d.zoom);
  else if (d.img) picture(d.img); else if (d.stop) lifemap?.go(+d.stop);
  else if (d.cite) { e.preventDefault(); const t = document.getElementById(`cite-${d.cite}`); t.closest("details").open = true; t.scrollIntoView({ block: "center" }); }
});

function route() {
  oak?.destroy(); oak = null; lifemap?.destroy(); lifemap = null; $("#foot .flat")?.remove();
  const [, v, a] = location.hash.split("/"), id = a && resolve(a);
  if (v === "essays") return location.replace(oldSite(location.hash));
  scrollTo(0, 0);
  if (v === "person" && id) viewPerson(id); else if (v === "place") viewPlace(a); else viewOak((v === "oak" || v === "chart") && id);
  $("[data-v=oak]").toggleAttribute("aria-current", v !== "person" && v !== "place");
}
if (store.get("oak-big", false)) { document.documentElement.classList.add("big"); $("#bigBtn").setAttribute("aria-pressed", true); }
load().then(() => {
  focus = resolve(store.get("oak-focus", "")) || T.HOME; if (!T.P[focus]) focus = T.HOME;
  $("#essaysLink").href = oldSite("#/essays"); if (!T.ESSAYS.length) $("#essaysLink").remove(); if (SIDE) $("#shareBtn").remove();
  $("#foot").innerHTML = `<p>Compiled by John McCarthy from family papers, archives and record indexes. Tree data updated ${esc(T.D.exported)}. <a href="${esc(oldSite(""))}">Open the original site</a></p>
    <p>Old maps: Ordnance Survey of Ireland, from the collections of the <a href="https://maps.nls.uk/" target="_blank" rel="noopener">National Library of Scotland</a>. Census returns: National Archives of Ireland. Record pictures link to their originals. Place photographs are credited beside each one.</p>`;
  addEventListener("hashchange", route); route();
}).catch(e => { console.error(e); main.innerHTML = `<p class="loading">The family tree could not be opened. Check your internet connection, then reload the page.</p>`; });
