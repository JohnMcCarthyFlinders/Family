/* The stage: opening sequence, camera, labels and touch. */
import { T, TREE, title, nameOf, name, years, store, short, birthGeo, familyPeople } from "./core.js";
import { layout } from "./layout.js";
import { weaveLine } from "./weave.js";
const calm = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const ease = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2, clamp = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x)), span = (t, a, b) => { const k = clamp((t - a) / (b - a)); return k * k * (3 - 2 * k); };
const text = s => { const e = document.createElement("i"); e.textContent = s; return e.innerHTML; };
let MUSIC = null;
export const music = () => MUSIC ??= Object.assign(new Audio(new URL("audio/opening.mp3", import.meta.url)), { preload: "auto" });

export async function mountOak(box, { focus, auto, onPick, onPlace, onState }) {
  let eng = null, lay = null, W = 1, H = 1, view = null, cur = "whole", pick = -1, raf = 0, anim = null, gone = false, seen = true, extent = null, film = null, mode = "tree", last = 0, clock = 0, rest = 0, touched = 0, grow = 1, deep = 0;
  const canvas = document.createElement("canvas"); canvas.setAttribute("role", "img"); canvas.setAttribute("aria-label", "The family oak standing in the country the family came from. Use Find a person to reach anyone by name, or the simple tree for a plain chart.");
  const labels = Object.assign(document.createElement("div"), { className: "labels" }), card = Object.assign(document.createElement("div"), { className: "titles" }), tip = { i: -1, el: Object.assign(document.createElement("div"), { className: "tip", hidden: true }) };
  card.setAttribute("aria-live", "polite"); box.append(canvas, labels, card, tip.el);
  // a device without 3D gets the simple tree instead: app.js sees to that
  try { if (!document.createElement("canvas").getContext("webgl2")) throw new Error("no 3D on this device"); eng = await (await import("./world.js")).make(canvas, TREE.land); } catch (e) { console.info("Showing the simple tree:", e.message); return box.isConnected ? { no3d: true, destroy() {} } : null; }
  if (gone || !box.isConnected) { eng.dispose?.(); return null; }
  const still = calm(); await document.fonts?.ready;

  /* ---- places to stand ---- */
  const fov = 38, AZ = eng.L?.az ?? .84, tan = Math.tan(fov / 2 * Math.PI / 180), O = eng.oak || [0, 0, 0];
  const fit = (w, h) => Math.max(h / 2 / tan, w / 2 / tan / (W / H));
  const narrow = () => W / H < .8, SHIFT = () => W >= 900 ? .13 : 0;
  const VIEWS = {
    whole: () => { const w = narrow() ? 12.5 : 23, h = extent.y1 + 4.4; return { az: AZ, el: .115, dist: fit(w, h), x: 0, y: h / 2 - 2.1, z: 0, under: 0 }; },
    branches: () => ({ az: AZ, el: .05, dist: fit(narrow() ? 11 : 19, extent.y1 - 1.5), x: 0, y: extent.y1 / 2 + 1.4, z: 0, under: 0 }),
    roots: () => { const d = fit(narrow() ? 9.2 : W >= 900 ? 21.5 : 19, narrow() ? 11 : 11.6), top = deep ? -lay.step * deep + 1.1 : 1.3, tall = 2 * tan * d; return { az: 0, el: 0, dist: d, x: narrow() ? follow() : lay.mid + (W >= 900 ? 1.5 : 0), y: top - tall / 2 + (narrow() ? 128 : 60) / H * tall, z: .5, under: 1 }; },
    land: () => { const xs = [...eng.stops.map(s => s.xz), [O[0], O[2]]], x0 = Math.min(...xs.map(p => p[0])), x1 = Math.max(...xs.map(p => p[0])), z0 = Math.min(...xs.map(p => p[1])), z1 = Math.max(...xs.map(p => p[1])); return { az: .06, el: .82, dist: Math.max(20, fit((x1 - x0) * 1.25 + 7, (z1 - z0) * 1.05 + 9)), x: (x0 + x1) / 2 - O[0], y: 0, z: (z0 + z1) / 2 - O[2] + 1.5, under: 0 }; },
  };
  /* on a narrow screen, slide across to wherever the older lines are */
  const follow = () => { if (!deep) return 0; const l = lay.nodes.filter(n => n.kind === "root" && n.gen > deep + 2 && n.gen < deep + 7).map(n => n.p[0]).sort((a, b) => a - b); return l.length ? l[l.length >> 1] : 0; };
  const stand = v => { const c = Math.cos(v.el), look = [O[0] + v.x, O[1] + v.y, O[2] + v.z], pos = [look[0] + Math.sin(v.az) * c * v.dist, look[1] + Math.sin(v.el) * v.dist, look[2] + Math.cos(v.az) * c * v.dist]; if (!v.under) pos[1] = Math.max(pos[1], eng.hAt(pos[0], pos[2]) + .9); return { pos, look }; };
  const fogFor = v => v.under ? 90 : Math.max(46, v.dist * 1.7 + 22);

  /* ---- the film ---- */
  function makeFilm() {
    const S = eng.stops, n = S.length, t0 = 7, D = 3.2, far0 = S.map((s, i) => i ? Math.hypot(s.xz[0] - S[i - 1].xz[0], s.xz[1] - S[i - 1].xz[1]) ** .6 + 1.6 : 0), way = far0.map(x => x / far0.reduce((a, b) => a + b, 1.6) * (35 - n * D)), at = way.map((_, i) => t0 + i * D + way.slice(0, i + 1).reduce((a, b) => a + b, 0)),      // longer roads get more time
      keys = [], st = eng.start || S[0].xz, g = (x, z, h) => eng.hAt(x, z) + h;
    const key = (t, p, l, stay) => keys.push({ t, p, l, stay }), s0 = eng.from;
    key(0, [s0[0] + 1.6, 11, s0[1] + 5], [s0[0] + .4, 0, s0[1] - 1.5]); key(4, [s0[0] - 1, 7.4, s0[1] + 6.5], [s0[0] - 2, 0, s0[1] - 3.5]);
    let from = s0;
    // stand where no hill is in the way: try angles round the south-east, then climb
    const wide = clamp(1.25 / (W / H), 1, 2.1), LOW = (wide - 1) * 1.7, R1 = 6.4 * wide, R2 = 5.6 * wide, clear = (x, z, a, r, h) => { const px = x + Math.sin(a) * r, pz = z + Math.cos(a) * r, y0 = g(px, pz, h), y1 = g(x, z, .35); let m = 9; for (let k = 1; k < 24; k++) { const f = k / 24; m = Math.min(m, y0 + (y1 - y0) * f - eng.hAt(px + (x - px) * f, pz + (z - pz) * f)); } return m; };
    const best = (x, z, want) => { for (const h of [2.5, 3.2, 4, 5]) for (const d of [0, .3, -.3, .6, -.6, .9]) if (clear(x, z, want + d, R1, h * wide) > .3 && clear(x, z, want + d + .42, R2, (h - .3) * wide) > .3) return [want + d, h * wide]; return [want, 5.5 * wide]; };
    S.forEach((s, i) => { const [x, z] = s.xz, [a, up] = best(x, z, [.95, .55, 1.05, .8, .70, .82][i]), dx = x - from[0], dz = z - from[1], d = Math.hypot(dx, dz), m = [(x + from[0]) / 2, (z + from[1]) / 2];
      if (s.bare) { // the mountain: over the plain towards it, low, then up beside the cairn with the sun behind
        const T = g(x, z, 0), A = 1.42, B = .98, Ra = 13.5 * wide, Rb = 6.2 * wide; key(at[i] - (way[i] || 3) * .30, [x + Math.sin(A + .12) * Ra * 1.25, g(x + Math.sin(A) * Ra, z + Math.cos(A) * Ra, 2.6), z + Math.cos(A + .12) * Ra * 1.25], [x + 1.5, T * .55, z]); key(at[i] + D * .25, [x + Math.sin(A) * Ra, g(x + Math.sin(A) * Ra, z + Math.cos(A) * Ra, 2.3), z + Math.cos(A) * Ra], [x, T * .62 - LOW * .5, z], i + 1); key(at[i] + D * 1.12, [x + Math.sin(B) * Rb, T + 1.0, z + Math.cos(B) * Rb], [x, T - .05 - LOW * .5, z], i + 1); from = s.xz; return; }
      if (i || d > 6) key(at[i] - (way[i] || 3) * .48, [m[0] + dz / d * d * .12 + 1.5, g(m[0], m[1], 3.6 + d * .17), m[1] - dx / d * d * .12 + 4.5], null);
      const e = a + .34; key(at[i], [x + Math.sin(a) * R1, g(x + Math.sin(a) * R1, z + Math.cos(a) * R1, up), z + Math.cos(a) * R1], [x, g(x, z, .85) - LOW, z], i + 1); key(at[i] + D * 1.1, [x + Math.sin(e) * R2, g(x + Math.sin(e) * R2, z + Math.cos(e) * R2, up - .3), z + Math.cos(e) * R2], [x, g(x, z, .95) - LOW, z], i + 1); from = s.xz; });
    const o = O, w = stand(VIEWS.whole());
    key(44.4, [o[0] + 9.4, g(o[0] + 9.4, o[2] + 8.6, 2.2), o[2] + 8.6], [o[0], o[1] + .6, o[2]]); key(47, [o[0] + 11, g(o[0] + 11, o[2] + 9.6, 1.9), o[2] + 9.6], [o[0], o[1] + 3.2, o[2]]);
    key(52.5, [o[0] + 17, o[1] + 5.2, o[2] + 14.5], [o[0], o[1] + 5.2, o[2]]); key(58.5, w.pos.map((x, i) => x + [1.6, 2.2, 3.5][i]), [w.look[0], w.look[1] + 3.2, w.look[2]]); key(60.8, w.pos, w.look);
    /* The camera's line. The key positions are joined by a curve; the curve is lifted clear of the hills; and then every
       moment is averaged with the second or so on either side of it, as a heavy crane would move. The gaze is carried as a
       direction, not a point, so the camera glides from place to place still facing the sunset and never has to spin round. */
    keys.forEach(k => { if (!k.l) return; const d = k.l.map((x, i) => x - k.p[i]), m = Math.hypot(...d); k.d = [...d.map(x => x / m)]; k.m = m; }); const gaze = keys.filter(k => k.d);
    const join = (k, t) => { const K = k === "p" ? keys : gaze; let i = 0; while (i < K.length - 2 && t > K[i + 1].t) i++; const A = K[i], B = K[i + 1], h = B.t - A.t, u = clamp((t - A.t) / h), P = K[i - 1], Q = K[i + 2], hold = A.stay && A.stay === B.stay, u2 = u * u, u3 = u2 * u; return [0, 1, 2].map(j => { const v0 = (B[k][j] - A[k][j]) / h, m0 = hold ? v0 : A.stay ? (P?.stay === A.stay ? (A[k][j] - P[k][j]) / (A.t - P.t) : 0) : P ? (B[k][j] - P[k][j]) / (B.t - P.t) : 0, m1 = hold ? v0 : B.stay ? (Q?.stay === B.stay ? (Q[k][j] - B[k][j]) / (Q.t - B.t) : 0) : Q ? (Q[k][j] - A[k][j]) / (Q.t - A.t) : 0; return (2 * u3 - 3 * u2 + 1) * A[k][j] + (u3 - 2 * u2 + u) * h * m0 + (-2 * u3 + 3 * u2) * B[k][j] + (u3 - u2) * h * m1; }); };
    const HZ = 20, PAD = 5, N = (64 + 2 * PAD) * HZ, line = { p: [], d: [], m: [] }; for (let i = 0; i <= N; i++) { const t = i / HZ - PAD, p = join("p", t); line.p.push(p); line.d.push(join("d", t)); let g = 0; while (g < gaze.length - 2 && t > gaze[g + 1].t) g++; const A = gaze[g], B = gaze[g + 1], u = span(t, A.t, B.t), m = A.m + (B.m - A.m) * u; line.m.push([m, m, m]); }
    const floor = line.p.map(p => { let m = -9; for (const [a, b] of [[0, 0], [.6, 0], [-.6, 0], [0, .6], [0, -.6]]) m = Math.max(m, eng.hAt(p[0] + a, p[2] + b)); return m + .85; }), lift = line.p.map((p, i) => { let m = 0; for (let k = -14; k <= 14; k++) { const q = line.p[i + k]; if (q) m = Math.max(m, floor[i + k] - q[1]); } return m; }); line.p.forEach((p, i) => { p[1] += lift[i]; });
    const soften = (a, sec) => { const R = Math.ceil(sec * 3 * HZ), w = Array.from({ length: 2 * R + 1 }, (_, i) => Math.exp(-(((i - R) / HZ / sec) ** 2) / 2)), W = w.reduce((x, y) => x + y); return a.map((_, i) => { const o = [0, 0, 0]; for (let k = -R; k <= R; k++) { const q = a[Math.max(0, Math.min(a.length - 1, i + k))], f = w[k + R] / W; o[0] += q[0] * f; o[1] += q[1] * f; o[2] += q[2] * f; } return o; }); };
    line.p = soften(line.p, .6);
    // while a name is on the screen the gaze is held on its place, and let go as the journey starts
    const soft = (t, a, b, w0, w1) => span(t, a - w0, a) * (1 - span(t, b, b + w1)); line.d = soften(line.d, .9); line.d.forEach((dir, k) => { const t = k / HZ - PAD, pos = line.p[k]; S.forEach((s, i) => { const w = soft(t, at[i] + .2, at[i] + D - .5, 1.8, 1.6); if (w <= 0) return; const q = [s.xz[0] - pos[0], g(s.xz[0], s.xz[1], .9) - LOW - pos[1], s.xz[1] - pos[2]], m = Math.hypot(...q); for (let j = 0; j < 3; j++) dir[j] += (q[j] / m - dir[j]) * w; }); }); line.d = soften(line.d, .7); line.m = soften(line.m, 1.0);
    const mix = (k, t) => { const a = line[k], x = Math.max(1, Math.min(a.length - 3, (t + PAD) * HZ)), i = x | 0, u = x - i; return [0, 1, 2].map(j => { const P0 = a[i - 1][j], P1 = a[i][j], P2 = a[i + 1][j], P3 = a[i + 2][j]; return .5 * (2 * P1 + (P2 - P0) * u + (2 * P0 - 5 * P1 + 4 * P2 - P3) * u * u + (3 * P1 - P0 - 3 * P2 + P3) * u ** 3); }); };
    const cards = [...S.map((s, i) => ({ a: at[i] + .5, b: at[i] + D + .1, h: `<b>${text(s.name)}</b>${weaveLine(7)}<span>${text(s.county)}</span><em>${text(s.who)}</em>`, c: "halt" })), { a: 52.8, b: 62.4, h: title().replace(/<i>([^<]*)<\/i>$/, `${weaveLine(11)}<i>$1</i>`), c: "main" }];
    return { len: 64, at, cards, S: S.map(s => [s.xz[0], eng.hAt(...s.xz) + .8, s.xz[1]]), now: -1, frame(t) {
      const pos = mix("p", t), dir = mix("d", t), dl = Math.hypot(...dir), reach = mix("m", t)[0]; const look = pos.map((x, i) => x + dir[i] / dl * reach);
      const c = cards.findIndex(c => t >= c.a && t < c.b); if (c !== this.now) { this.now = c; if (c < 0) card.classList.remove("on"); else { card.className = `titles ${cards[c].c}`; card.innerHTML = cards[c].h; void card.offsetWidth; card.classList.add("on"); } }
      const far = span(t, 52, 63); return { pos, look, day: 1 - span(t, 2.5, 9.5), rise: clamp((t - 2) / 11), places: S.map((_, i) => clamp((t - at[i] + .9) / 3)), pull: span(t, 40.5, 45.5), grow: clamp((t - 44.4) / 9), fire: span(t, 9, 14), fog: 36 + 8 * span(t, 38, 46) + (fogFor(view) - 44) * span(t, 46, 56), fov: 40 - 2 * far, roll: Math.sin(t * .35) * .018 * (1 - far), film: 1 - far, birds: span(t, 48, 54), hub: t < 43 ? look : [o[0], o[1], o[2]], wide: t < 43 ? 11 : 17, focus: Math.hypot(...pos.map((x, i) => x - look[i])), ap: .06 + .21 * span(t, 4, 8) - .16 * span(t, 44, 54), shift: SHIFT() * (far + .95 * span(t, 6, 8) * (1 - span(t, 41.5, 46))) }; } };
  }

  /* ---- drawing ---- */
  let held = false; const ask = () => { if (!raf && !gone && seen && !held) raf = requestAnimationFrame(tick); };
  /* The film's own clock. It runs at an even pace, gently catching up if the device falls behind, so that one late picture never makes the camera jump. */
  function film_time(now, raw) {
    if (raw > 700) { film.start += raw - 16; raw = 16; if (MUSIC && !MUSIC.paused) MUSIC.currentTime = Math.max(0, (now - film.start) / 1000); }
    film.pace = film.pace ? film.pace * .88 + raw * .12 : 16; const wall = (now - film.start) / 1000; if (wall <= 0) return 0; film.t = (film.t || 0) + film.pace / 1000 * (1 + clamp((wall - (film.t || 0)) * 1.5, -.12, .12)); return film.t;
  }
  function tick(now) {
    raf = 0; if (gone) return; const raw = now - last, dt = Math.min(100, raw); if (!anim && mode === "tree" && !drag && clock - touched > 45 && dt < 30) return ask();      // left alone for a while: spare the battery
    last = now; clock += dt / 1000; let s;
    if (mode === "film") { const t = film_time(now, raw); if (t >= film.len) finish(); else s = film.frame(t); }
    if (!s) {
      if (anim) { touched = clock; const t = clamp((now - anim.at) / anim.ms), k = ease(t); for (const p in anim.to) view[p] = anim.from[p] + (anim.to[p] - anim.from[p]) * k; if (anim.grow) grow = clamp((now - anim.at) / anim.grow); if (t >= 1 && (!anim.grow || grow >= 1)) { anim = null; grow = 1; } }
      const sway = still || view.under ? 0 : Math.sin((clock - rest) * .11) * .035, v = { ...view, az: view.az + sway, under: view.under > .5 ? 1 : 0 }; s = { ...stand(v), under: clamp(view.under * 2 - .5), grow, fog: fogFor(v), fov, pull: 1, shift: SHIFT(), focus: v.dist, ap: cur === "land" ? .03 : .11 };
    }
    eng.draw({ time: clock, pick, ...s }); if (mode === "tree") place(); if (raw < 250) eng.pace(raw);
    if (!still || anim || mode === "film") ask();
  }
  const go = (to, ms = 1500, g = 0) => { if (still) { ms = 1; g = 0; } anim = { at: performance.now(), ms, from: { ...view }, to: { ...view, ...to }, grow: g }; if (g) grow = 0; ask(); };
  const show = v => { if (!VIEWS[v]) return; cur = v; deep = 0; go(VIEWS[v](), v === "roots" || view.under ? 1900 : 1500); onState?.({ view: v, deep: depths() }); };
  /* the roots, four generations at a time */
  const depths = () => ({ up: deep > 0, down: lay.deep > deep + 6 }), older = d => { deep = clamp(deep + d * 4, 0, Math.max(0, lay.deep - 5)); go(VIEWS.roots(), 1100); onState?.({ view: cur, deep: depths() }); };
  function finish() { mode = "tree"; rest = touched = clock; card.classList.remove("on"); film = null; Object.assign(view, VIEWS.whole()); cur = "whole"; grow = 1; onState?.({ mode, view: cur }); ask(); }
  function play() {
    window.scrollTo(0, 0); mode = "film"; anim = null; grow = 0; point(-1); card.classList.remove("on"); tags.forEach(t => { t.b.classList.add("off"); t.line?.classList.add("off"); }); onState?.({ mode });
    film = makeFilm(); const shot = t => ({ time: clock, pick: -1, ...film.frame(t) }); eng.tune([shot(13), shot(48), shot(56), shot(25), shot(3), shot(0)]); card.classList.remove("on"); card.innerHTML = ""; film.now = -1;      // everything is fetched, and the quality settled, before the clock starts
    last = performance.now(); film.start = last + 300; film.t = 0; if (!store.get("oak-quiet", false)) sound(true); else onState?.({ sound: false }); ask();
  }
  /* Browsers allow sound only after a click or a key press. Typing the password counts; a remembered password does not,
     so then the film runs silently and the button offers the music. */
  function sound(on) {
    const m = music(); if (!on) { hush(); return onState?.({ sound: false }); }
    if (mode !== "film") return; m.volume = 1; const t = () => Math.max(0, film?.t || 0); m.currentTime = t();
    m.play().then(() => { if (mode !== "film" || !film) return m.pause(); if (Math.abs(m.currentTime - t()) > .25) m.currentTime = t(); onState?.({ sound: true }); }, () => onState?.({ sound: false }));
  }
  function hush() { if (!MUSIC || MUSIC.paused) return; const m = MUSIC, k = setInterval(() => { m.volume = Math.max(0, m.volume - .06); if (m.volume <= 0) { m.pause(); clearInterval(k); } }, 60); }
  function enter() { if (mode === "film") hush(); mode = "tree"; rest = touched = clock; deep = 0; card.classList.remove("on"); film = null; cur = "whole"; Object.assign(view, VIEWS.whole()); if (!still) { view.dist *= 1.25; view.az += .25; } go(VIEWS.whole(), 2600, 2600); onState?.({ mode, view: cur }); }

  /* ---- labels: plain text, so they stay sharp and never smaller than 12 pt ---- */
  let tags = [], drag = null;
  function tagList() {
    labels.innerHTML = ""; tags = []; const put = (html, p, rank, cls, act, dy = 0, world = false) => { const b = document.createElement("button"); b.type = "button"; b.className = "tag " + cls; b.innerHTML = html; b.tabIndex = -1; b.onclick = act; labels.append(b); tags.push({ b, p, rank, dy, cls, world, w: b.offsetWidth, h: b.offsetHeight }); };
    for (const n of lay.nodes) if (n.kind === "focus") put(text(nameOf(n.id)), n.p, 0, "me", () => T.P[n.id] && choose(n.id), 28); else if (n.kind === "root") put(`${text(T.P[n.id].given || "Unknown")}<br>${text(T.P[n.id].surname || "")}`, n.p, n.gen * 10, "anc", () => choose(n.id), 34);
    lay.limbs.sort((a, b) => b.n - a.n).forEach((l, i) => { const a = [l.a, l.b].filter(Boolean); if (l.n < 4 || l.gen < 2 || !a.length) return; const man = a.find(x => T.P[x]?.sex === "M") || a[0]; put(`Family of ${text(a.map(short).join(" and "))} ${text(T.P[man].surname || "")}`, l.p, 15 + i, "limb", () => choose(a[0])); });
    (eng.stops || []).forEach((s, i) => { put(`<b>${text(s.name)}</b>${text(s.tag || s.who)}`, [s.xz[0], eng.hAt(...s.xz) + 2.6, s.xz[1]], s.bare ? 9 : 15 - i, "town", () => onPlace(s.key), 0, true); const t = tags[tags.length - 1]; t.at = [s.xz[0], eng.hAt(...s.xz) + .35, s.xz[1]]; t.line = Object.assign(document.createElement("i"), { className: "lead-line off" }); labels.prepend(t.line); });
    tags.sort((a, b) => a.rank - b.rank);
  }
  const wanted = g => g.cls === "town" ? cur === "land" : cur === "land" ? false : cur === "roots" ? g.cls === "anc" : g.cls === "me" ? cur === "whole" : g.cls === "anc" ? false : cur === "branches";
  function place() {
    const phone = W < 900, TOP = phone ? 128 : 64, LOWER = phone ? 128 : 70;
    const used = cur === "land" ? tags.filter(g => g.at).map(g => { const q = eng.project(g.at, W, H, true); return [q[0] - 26, q[1] - 16, q[0] + 26, q[1] + 14]; }) : [], still = !anim || anim.at + anim.ms * .8 < performance.now();
    const hd = box.closest(".stage").querySelector("h1"); if (hd) { const a = hd.getBoundingClientRect(), b = canvas.getBoundingClientRect(); used.push([a.left - b.left, a.top - b.top, a.right - b.left, a.bottom - b.top]); }      // nothing sits on the title
    for (const g of tags) { const s = eng.project(g.p, W, H, g.world), town = g.cls === "town"; let x = s[0] - g.w / 2, y = s[1] - g.h / 2 + g.dy;
      const room = () => y > TOP && y + g.h < H - LOWER && !used.some(u => x < u[2] + 6 && x + g.w > u[0] - 6 && y < u[3] + 3 && y + g.h > u[1] - 3);
      let ok = grow > .95 && still && wanted(g) && s[2] < 1 && (town || (x > 4 && x + g.w < W - 4));
      // home places never hide one another: a crowded label steps to the nearest free spot
      if (ok && town) { const x0 = x, y0 = y, a = g.h + 6, b = g.w * .55 + 6; ok = [[0, 0], [0, a], [0, -a], [b, 0], [-b, 0], [b, a], [-b, a], [b, -a], [-b, -a], [0, 2 * a], [0, -2 * a], [2 * b, 0], [-2 * b, 0], [2 * b, a], [-2 * b, a], [2 * b, -a], [-2 * b, -a], [0, 3 * a], [0, -3 * a]].some(([dx, dy]) => { x = clamp(x0 + dx, 6, W - g.w - 6); y = y0 + dy; return room(); }); } else if (ok) ok = room();
      if (ok) { used.push([x, y, x + g.w, y + g.h]); g.b.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; } g.b.classList.toggle("off", !ok);
      if (g.line) { g.line.classList.toggle("off", !ok); if (ok) { const q = eng.project(g.at, W, H, true), ex = clamp(q[0], x + 8, x + g.w - 8), ey = q[1] > y + g.h / 2 ? y + g.h : y, dx = q[0] - ex, dy = q[1] - ey; g.line.style.width = `${Math.hypot(dx, dy).toFixed(1)}px`; g.line.style.transform = `translate(${ex.toFixed(1)}px,${ey.toFixed(1)}px) rotate(${Math.atan2(dy, dx).toFixed(3)}rad)`; } } }
    if (tip.i >= 0) { const s = eng.project(lay.nodes[tip.i].p, W, H); tip.el.style.transform = `translate(${clamp(s[0] - tip.el.offsetWidth / 2, 6, W - tip.el.offsetWidth - 6)}px,${Math.max(66, s[1] - tip.el.offsetHeight - 22)}px)`; }
  }
  const point = i => { tip.i = i; tip.el.hidden = i < 0; if (i >= 0) { const id = lay.nodes[i].id; tip.el.innerHTML = "<b></b><span></span>"; tip.el.children[0].textContent = nameOf(id); tip.el.children[1].textContent = T.P[id] ? years(id) : ""; } };
  const near = (x, y, max) => { let best = -1, d = max * max; if (cur === "land") return -1; lay.nodes.forEach((n, i) => { if (!T.P[n.id] || (n.kind === "root") !== (cur === "roots")) return; const s = eng.project(n.p, W, H), q = (s[0] - x) ** 2 + (s[1] - y) ** 2 + (s[2] || 0) * 40; if (q < d) { d = q; best = i; } }); return best; };
  function choose(id) { pick = lay.nodes.findIndex(n => n.id === id); point(pick); { const n = lay.nodes[pick], g = n && birthGeo(id); eng.arc(n && n.kind !== "root" ? n.p : null, g && [g.lat, g.lon]); } onPick(id); ask(); }

  /* ---- touch and mouse: drag sideways to turn; the page still scrolls normally ---- */
  const at = e => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  canvas.addEventListener("pointerdown", e => { if (mode !== "tree") return; touched = clock; drag = { x: e.clientX, y: e.clientY, v: { ...view }, moved: 0 }; try { canvas.setPointerCapture(e.pointerId); } catch (_) {} });
  canvas.addEventListener("pointermove", e => { if (mode !== "tree") return; touched = clock;
    if (drag) { const dx = e.clientX - drag.x, dy = e.clientY - drag.y, k = 2 * tan * view.dist / H; drag.moved = Math.max(drag.moved, Math.hypot(dx, dy)); if (drag.moved < 6) return; anim = null; grow = 1;
      if (view.under) { view.x = drag.v.x - dx * k; if (e.pointerType === "mouse") view.y = drag.v.y + dy * k; } else { view.az = drag.v.az - dx * .005; if (e.pointerType === "mouse") view.el = clamp(drag.v.el + dy * .004, .02, 1.3); } return ask(); }
    if (e.pointerType === "mouse") { const i = near(...at(e), 22); canvas.style.cursor = i >= 0 ? "pointer" : "grab"; if (i !== tip.i) { point(i >= 0 ? i : pick); ask(); } } });
  const up = e => { if (drag && drag.moved < 6 && e.type === "pointerup") { const i = near(...at(e), 34); if (i >= 0) choose(lay.nodes[i].id); } drag = null; }; canvas.addEventListener("pointerup", up); canvas.addEventListener("pointercancel", up); canvas.addEventListener("pointerleave", () => { if (!drag && tip.i !== pick) { point(pick); ask(); } });
  const io = new IntersectionObserver(e => { seen = e[0].isIntersecting && !document.hidden; ask(); }), vis = () => { seen = !document.hidden; if (document.hidden && mode === "film") hush(); ask(); }; io.observe(box); document.addEventListener("visibilitychange", vis);
  const ro = new ResizeObserver(() => { const w = box.clientWidth, h = box.clientHeight; if (!w || !h || (w === W && h === H)) return; W = w; H = h; eng.size(W, H); if (view) { if (mode === "tree") { anim = null; Object.assign(view, VIEWS[cur]()); } cancelAnimationFrame(raf); raf = 0; tick(performance.now()); }      // drawn at once: a resized canvas is empty until it is
  });
  async function plant(id, first) {
    lay = T.F[id] ? layout({ ...T.P, [id]: { id, famc: [id], fams: [] } }, T.F, id, T.CERT) : layout(T.P, T.F, id, T.CERT); eng.build(lay); pick = -1; point(-1);
    extent = { y0: 0, y1: 6 }; lay.nodes.forEach(n => { extent.y0 = Math.min(extent.y0, n.p[1]); extent.y1 = Math.max(extent.y1, n.p[1]); }); cur = "whole"; view = VIEWS.whole(); tagList();
    if (first && !still && auto?.()) { await Promise.race([eng.ready, new Promise(r => setTimeout(r, 6000))]); if (gone) return; if (auto()) return play(); } if (first && !still) { eng.tune([{ time: 0, pick: -1, ...stand(view), under: 0, grow: 1, fog: fogFor(view), fov, pull: 1, shift: SHIFT(), focus: view.dist, ap: .11 }]); last = performance.now(); } mode = "tree"; if (!still) view.az += .3; go(VIEWS.whole(), 2200, 2400); onState?.({ mode, view: cur });
  }
  W = box.clientWidth || 1; H = box.clientHeight || 1; eng.size(W, H); plant(focus, true); ro.observe(box);
  return {
    get layout() { return lay; }, get mode() { return mode; }, get film() { return film ??= makeFilm(); }, older, show, choose, play, enter, sound, relabel() { tagList(); ask(); },
    count: () => familyPeople(lay), turn: d => go(!view.under ? { az: view.az + d * .6 } : { x: view.x + d * 3 }, 600), zoom: k => go({ dist: clamp(view.dist * k, 7, 80) }, 450),
    clear() { pick = -1; point(-1); eng.arc?.(null); ask(); },
    /* for tests: draw one moment of the film or the present view */
    still(t) { held = true; cancelAnimationFrame(raf); raf = 0; if (t != null) { film ??= makeFilm(); mode = "film"; eng.draw({ time: t, pick: -1, ...film.frame(t) }); } else { anim = null; grow = 1; Object.assign(view, VIEWS[cur]()); mode = "tree"; const v = view; eng.draw({ time: 5, pick, ...stand(v), under: v.under, grow: 1, fog: fogFor(v), fov, pull: 1, shift: SHIFT(), focus: v.dist, ap: cur === "land" ? .03 : .11 }); place(); } onState?.({ view: cur, deep: depths() }); },
    destroy() { gone = true; hush(); io.disconnect(); ro.disconnect(); document.removeEventListener("visibilitychange", vis); cancelAnimationFrame(raf); eng.dispose?.(); box.innerHTML = ""; },
  };
}
