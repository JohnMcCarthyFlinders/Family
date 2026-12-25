/* The oak on the opening page: camera, labels, touch and the choice between 3D and flat. */
import { T, name, years, store, groundFor } from "./core.js";
import { layout } from "./layout.js";
const calm = () => matchMedia("(prefers-reduced-motion: reduce)").matches;
const ease = t => t < .5 ? 4 * t * t * t : 1 - (-2 * t + 2) ** 3 / 2;

export async function mountOak(box, { focus, onPick }) {
  let eng = null, lay = null, W = 1, H = 1, view = null, pick = -1, grow = 1, raf = 0, anim = null, gone = false, extent = null;
  let canvas = document.createElement("canvas"); const labels = document.createElement("div"); labels.className = "labels";
  canvas.setAttribute("role", "img"); canvas.setAttribute("aria-label", "The family oak. Use Find a person to reach anyone by name.");
  box.append(canvas, labels);
  const flat = store.get("oak-flat", false);
  const start = async want3d => {
    if (want3d) try {
      const t = document.createElement("canvas"); if (!(t.getContext("webgl2"))) throw new Error("no WebGL");
      return (await import("./oak3d.js")).make(canvas);
    } catch (e) { console.warn("Showing the flat oak:", e.message); const c = canvas.cloneNode(); canvas.replaceWith(c); canvas = c; }
    return (await import("./flat.js")).make(canvas);
  };
  eng = await start(!flat); if (gone) return;
  box.dataset.kind = eng.kind;

  const tan = Math.tan(Math.PI / 12);                                  // half of the 30 degree field of view
  const frame = (x0, x1, y0, y1, el) => { const a = W / H; return { az: 0, el: eng.kind === "flat" ? 0 : el, x: (x0 + x1) / 2, y: (y0 + y1) / 2, dist: Math.max((y1 - y0) / 2 / tan, (x1 - x0) / 2 / tan / a) + 1.9, cut: 13 }; };
  const VIEWS = {
    whole: () => { const e = extent, low = e.y0 - .5, narrow = W / H < .8; return frame(narrow ? -5.6 : e.x0 - .6, narrow ? 5.6 : e.x1 + .6, narrow ? -8.6 : low, e.y1 + .7, .2); },
    roots: () => { const e = extent, n = W / H < .8; return frame(n ? -4.6 : -8, n ? 4.6 : 8, n ? -7.4 : e.y0 - .5 , 1.6, .03); },
    branches: () => { const e = extent, n = W / H < .8; return frame(n ? -5 : e.x0 - .4, n ? 5 : e.x1 + .4, .5, e.y1 + .5, .1); },
    ground: () => ({ ...frame(-4.8, 4.8, -3.6, 3.6, .92), cut: eng.kind === "flat" ? 13 : -.05 }),
  };
  const ask = () => { if (!raf && !gone) raf = requestAnimationFrame(tick); };
  function tick(now) {
    raf = 0; if (gone) return;
    if (anim) { const t = Math.min(1, (now - anim.at) / anim.ms), k = ease(t); if (anim.from) for (const p in anim.to) view[p] = anim.from[p] + (anim.to[p] - anim.from[p]) * k; if (anim.grow) grow = k; if (t < 1) ask(); else anim = null; }
    eng.draw(view, grow, pick); place();
  }
  const go = (to, ms = 900, g = false) => { if (calm()) ms = 1; const from = { ...view }; anim = { at: performance.now(), ms, from, to: { ...from, ...to }, grow: g }; ask(); };
  let cur = "whole";
  const show = v => { cur = v; go(VIEWS[v]()); };

  /* ---- labels: plain HTML, so they stay sharp and at least 12 pt ---- */
  let tags = [], land = "both";
  function tagList() {
    labels.innerHTML = ""; tags = [];
    const put = (html, p, rank, cls, id, dy = 0) => { const b = document.createElement("button"); b.type = "button"; b.className = "tag " + cls; b.innerHTML = html; b.tabIndex = -1; b.onclick = () => id && choose(id); labels.append(b); tags.push({ b, p, rank, dy, cls, w: b.offsetWidth, h: b.offsetHeight }); };
    const e = document.createElement("i"), t = s => { e.textContent = s; return e.innerHTML; };
    for (const n of lay.nodes) if (n.kind === "focus") put(t(name(n.id)), n.p, 0, "me", n.id, 26); else if (n.kind === "root" && n.gen < 7) put(t(name(n.id)), n.p, n.gen * 10, "anc", n.id, 24);
    if (land !== "maternal") put("Kilfinane, Co. Limerick", [land !== "both" ? -.6 : -2, .05, land !== "both" ? .2 : -.2], 0, "town", 0, -14);
    if (land !== "paternal") put("Piltown, Co. Kilkenny", [land !== "both" ? -.2 : 2.2, .05, land !== "both" ? .6 : .1], 0, "town", 0, -16);
    const nick = id => { const g = T.P[id].given || "?", m = /\((\w+)\)/.exec(g); return m ? m[1] : g.split(" ")[0]; };
    const sur = id => T.P[id]?.surname || "";
    lay.limbs.sort((a, b) => b.n - a.n).forEach((l, i) => { if (l.n < 4) return; const a = [l.a, l.b].filter(Boolean); if (l.gen < 2) return;
      put(`Family of ${t(a.map(nick).join(" & "))} ${t(sur(a.find(x => T.P[x]?.sex === "M") || a[0]))}`, l.p, 15 + i, "limb", a[0]); });
    tags.sort((a, b) => a.rank - b.rank);
  }
  function place() {
    const used = [];
    for (const g of tags) {
      const s = eng.project(g.p, W, H), x = s[0] - g.w / 2, y = s[1] - g.h / 2 + g.dy;
      const vis = grow > .97 && x > 4 && x + g.w < W - 4 && y > 4 && y + g.h < H - 4 && (cur === "ground") === (g.cls === "town") && !(cur !== "branches" && g.cls === "limb" && g.rank > 18) && !used.some(u => x < u[2] + 6 && x + g.w > u[0] - 6 && y < u[3] + 2 && y + g.h > u[1] - 2);
      if (vis) { used.push([x, y, x + g.w, y + g.h]); g.b.style.transform = `translate(${x.toFixed(1)}px,${y.toFixed(1)}px)`; }
      g.b.classList.toggle("off", !vis);
    }
    if (tip.i >= 0) { const s = eng.project(lay.nodes[tip.i].p, W, H); tip.el.style.transform = `translate(${Math.min(W - tip.el.offsetWidth - 6, Math.max(6, s[0] - tip.el.offsetWidth / 2))}px,${Math.max(4, s[1] - tip.el.offsetHeight - 20)}px)`; }
  }
  const tip = { i: -1, el: document.createElement("div") }; tip.el.className = "tip"; tip.el.hidden = true; box.append(tip.el);
  const point = i => { tip.i = i; tip.el.hidden = i < 0; if (i >= 0) { const id = lay.nodes[i].id; tip.el.innerHTML = "<b></b><span></span>"; tip.el.children[0].textContent = name(id); tip.el.children[1].textContent = years(id); } };
  const near = (x, y, max) => { let best = -1, d = max * max; lay.nodes.forEach((n, i) => { const s = eng.project(n.p, W, H), q = (s[0] - x) ** 2 + (s[1] - y) ** 2 + (s[2] || 0) * 40; if (q < d) { d = q; best = i; } }); return best; };
  function choose(id) { pick = lay.nodes.findIndex(n => n.id === id); point(pick); onPick(id); ask(); }

  /* ---- touch and mouse: drag to turn; the page still scrolls normally ---- */
  let down = null;
  const at = e => { const r = canvas.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top]; };
  canvas.addEventListener("pointerdown", e => { down = { x: e.clientX, y: e.clientY, v: { ...view }, moved: 0 }; try { canvas.setPointerCapture(e.pointerId); } catch (_) {} });
  canvas.addEventListener("pointermove", e => {
    if (down) { const dx = e.clientX - down.x, dy = e.clientY - down.y; down.moved = Math.max(down.moved, Math.hypot(dx, dy)); if (down.moved < 6) return; anim = null; const k = 2 * tan * view.dist / H;
      if (eng.kind === "flat") { view.x = down.v.x - dx * k; if (e.pointerType === "mouse") view.y = down.v.y + dy * k; }
      else { view.az = down.v.az - dx * .006; if (e.pointerType === "mouse") view.el = Math.max(-.12, Math.min(1.25, down.v.el + dy * .004)); } ask(); return; }
    if (e.pointerType === "mouse") { const i = near(...at(e), 20); canvas.style.cursor = i >= 0 ? "pointer" : "grab"; if (i !== tip.i) { point(i >= 0 ? i : pick); ask(); } }
  });
  const up = e => { if (down && down.moved < 6 && e.type === "pointerup") { const i = near(...at(e), 32); if (i >= 0) choose(lay.nodes[i].id); } down = null; };
  canvas.addEventListener("pointerup", up); canvas.addEventListener("pointercancel", up);
  canvas.addEventListener("pointerleave", () => { if (!down && tip.i !== pick) { point(pick); ask(); } });

  const ro = new ResizeObserver(() => { const w = box.clientWidth, h = box.clientHeight; if (!w || !h || (w === W && h === H)) return; W = w; H = h; eng.size(W, H); if (view) { Object.assign(view, VIEWS[cur]()); ask(); } });
  function plant(id, first) {
    lay = layout(T.P, T.F, id, T.CERT); eng.build(lay); eng.stand(land = groundFor(id)); pick = -1; point(-1);
    extent = { x0: -7, x1: 7, y0: 0, y1: 6 }; lay.nodes.forEach(n => { extent.x0 = Math.min(extent.x0, n.p[0]); extent.x1 = Math.max(extent.x1, n.p[0]); extent.y0 = Math.min(extent.y0, n.p[1]); extent.y1 = Math.max(extent.y1, n.p[1]); });
    cur = "whole"; view = VIEWS.whole(); tagList(); grow = calm() ? 1 : 0; if (first) view.az = -.35; go(VIEWS.whole(), 1800, true);
    return lay;
  }
  W = box.clientWidth || 1; H = box.clientHeight || 1; eng.size(W, H); eng.onReady(ask);
  await document.fonts?.ready; plant(focus, true); ro.observe(box);
  return {
    get layout() { return lay; }, kind: eng.kind, plant, show, choose,
    has: id => lay.nodes.some(n => n.id === id),
    relabel() { tagList(); ask(); }, turn: d => go(eng.kind === "flat" ? { x: view.x + d * 3 } : { az: view.az + d * .6 }, 500),
    zoom: k => go({ dist: Math.max(6, Math.min(70, view.dist * k)) }, 350),
    clear() { pick = -1; point(-1); ask(); },
    destroy() { gone = true; ro.disconnect(); cancelAnimationFrame(raf); canvas.getContext("webgl2")?.getExtension("WEBGL_lose_context")?.loseContext(); box.innerHTML = ""; },
  };
}
