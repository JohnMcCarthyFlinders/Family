/* The simple tree: a plain chart. One column for each generation, all the same distance apart, the oldest to the right. */
import { T, name, years, esc, parentsOf, spouseIn, certOf, LEVELS } from "./core.js";
import { tidy } from "./tidy.js";
const HEAD = g => g < 0 ? "Children" : ["", "Parents", "Grandparents", "Great-grandparents", "Great-great-grandparents"][g] ?? `${g - 2} × great-grandparents`;
const SHORT = g => g < 0 ? "Children" : ["", "Parent", "Grand", "Great"][g] ?? `${g - 2} × gt`;      // when the columns are narrow
export function chart(focus) {
  /* k: the boxes grow with the "Larger text" button */
  const k = parseFloat(getComputedStyle(document.documentElement).fontSize) / 18 || 1, small = innerWidth < 900, BW = Math.round((small ? 250 : 300) * k), BH = Math.round(112 * k), CW = BW + (small ? 40 : 64), RH = BH + 18, seen = new Map();
  const up = (id, g) => { const n = { id, g, ch: [] }; seen.set(id, n); for (const p of parentsOf(id)) { /* cousins who married: the shared ancestors are drawn once, and the second child points to them */ if (!seen.has(p)) n.ch.push(up(p, g + 1)); else { const m = n.ch.find(c => c.note); if (m) m.note.push(p); else n.ch.push({ note: [p], id: `${id}+`, g: g + 1, ch: [] }); } } return n; };
  const F = T.F[focus], heads = F ? [F.husb, F.wife].filter(x => T.P[x]) : [focus], roots = heads.map(id => up(id, 0)), pair = { ch: roots }, size = tidy(F ? pair : roots[0], .18), all = []; if (F) size.depth--; if (roots.length === 2) { roots[0].x = -.54; roots[1].x = .54; }
  (function list(n) { if (n.id) all.push(n); n.ch.forEach(list); })(F ? pair : roots[0]);
  /* each marriage with its own children; children whose other parent is not on the tree come first */
  const homes = F ? [] : T.P[focus].fams.map(f => ({ mate: spouseIn(f, focus), kids: T.F[f].chil.filter(c => T.P[c]) })).sort((a, b) => !!a.mate - !!b.mate), mates = homes.map(h => h.mate).filter(Boolean), kids = F ? F.chil.filter(c => T.P[c]) : [...new Set(homes.flatMap(h => h.kids))], first = kids.length ? -1 : 0;
  const boxes = all.map(n => ({ id: n.id, g: n.g, y: n.x, note: n.note, cls: n.g ? "" : "me" })); mates.forEach((id, i) => boxes.push({ id, g: 0, y: i + 1, cls: "mate" })); kids.forEach((id, i) => boxes.push({ id, g: -1, y: i - (kids.length - 1) / 2, cls: "" }));
  const lo = Math.min(...boxes.map(b => b.y)), hi = Math.max(...boxes.map(b => b.y)), X = g => (g - first) * CW + 16, Y = y => (y - lo) * RH + 14, W = X(size.depth) + BW + 24, H = Y(hi) + BH + 24, by = new Map(boxes.map(b => [b.id, b])), lines = [];
  const join = (x0, y0, x1, y1, c, shift = 0) => { const m = (x0 + x1) / 2 + shift, r = Math.min(9, Math.abs(y1 - y0) / 2), s = Math.sign(y1 - y0); lines.push(`<path class="${c}" d="M${x0},${y0}${r < 1 ? `H${x1}` : `H${m - r}Q${m},${y0} ${m},${y0 + r * s}V${y1 - r * s}Q${m},${y1} ${m + r},${y1}H${x1}`}"/>`); }, mid = b => Y(b.y) + BH / 2;
  for (const n of all) for (const c of n.ch) join(X(n.g) + BW, mid(by.get(n.id)), X(c.g), mid(by.get(c.id)), certOf(n.id, c.note?.[0] || c.id)?.lv || "");
  const own = F ? Y((roots[0].x + roots[roots.length - 1].x) / 2) + BH / 2 : mid(by.get(focus)); if (F) for (const k of kids) join(X(-1) + BW, mid(by.get(k)), X(0), own, "proven");
  /* the couple are joined in gold, and their children's lines come from between the two of them */
  homes.forEach(h => { const i = mates.indexOf(h.mate), y = h.mate ? Y(i + 1) - 8 : own, x = h.mate ? X(0) + 8 : X(0); for (const k of h.kids) if (by.get(k)) join(X(-1) + BW, mid(by.get(k)), x, y, certOf(k, focus)?.lv || "proven", h.mate ? (i - (mates.length - 1) / 2) * -13 : 0); });
  if (mates.length) lines.push(`<path class="wed" d="M${X(0) + 8},${Y(0) + BH}V${Y(mates.length)}"/>`);
  if (F && roots.length > 1) lines.push(`<path class="wed" d="M${X(0) + 8},${Y(roots[0].x) + BH}V${Y(roots[1].x)}"/>`);
  const at = b => `style="left:${X(b.g)}px;top:${Y(b.y)}px;width:${BW}px;height:${BH}px"`, box = b => b.note ? `<button class="cbox same" data-act="jump" data-id="${b.note[0]}" data-from="${b.id.slice(0, -1)}" ${at(b)}><span>${b.note.length > 1 ? "Parents" : "Parent"} already shown: ${esc(b.note.map(x => T.P[x].given || name(x)).join(" and "))}</span></button>`
    : `<button class="cbox ${b.cls} ${T.P[b.id].sex || ""}" data-act="look" data-id="${b.id}" ${at(b)}><b>${esc(name(b.id))}</b><span>${b.cls === "mate" ? ({ F: "Wife. ", M: "Husband. " }[T.P[b.id].sex] || "Married. ") : ""}${esc(years(b.id) || "Dates not known")}</span></button>`;
  const cols = []; for (let g = first; g <= size.depth; g++) cols.push(`<span data-g="${g}" data-long="${HEAD(g) || ""}" data-short="${SHORT(g)}">${HEAD(g) || ""}</span>`);
  const mini = `<svg viewBox="0 0 ${W} ${H}" preserveAspectRatio="none">${boxes.filter(b => !b.note).map(b => `<rect class="${b.cls}" x="${X(b.g)}" y="${Y(b.y)}" width="${BW}" height="${BH}"/>`).join("")}</svg><i></i>`;
  return { focus, k, W, H, CW, BW, BH, boxes: boxes.map(b => ({ id: b.id, x: X(b.g), y: Y(b.y) })), left: X(first), col: X, begin: { x: first < 0 && small ? X(0) - 16 : 0, y: own }, depth: size.depth,
    html: `<div class="chart" tabindex="0" role="application" aria-label="Family tree chart. Arrow keys move it, plus and minus zoom, and Tab goes from person to person."><div class="cin" style="width:${W}px;height:${H}px"><svg width="${W}" height="${H}" aria-hidden="true">${lines.join("")}</svg>${boxes.map(box).join("")}</div><div class="ctop">${cols.join("")}</div></div><div class="cmini" aria-hidden="true">${mini}</div>`,
    key: `<ul class="ckey">${["proven", "probable", "tentative"].map(k => `<li><svg width="46" height="12" aria-hidden="true"><path class="${k}" d="M2,6H44"/></svg><span><b>${LEVELS[k][0]}</b> ${esc(LEVELS[k][1].charAt(0).toLowerCase() + LEVELS[k][1].slice(1))}</span></li>`).join("")}</ul>` };
}
/* Moving about the tree as one moves about a map: drag, wheel or pinch, buttons, arrow keys, and the little overview.
   Nothing here ever scrolls the page. The place reached is kept, so coming back from someone's page returns to it. */
const TOP = 54, kept = new Map(), clamp = (v, a, b) => Math.max(a, Math.min(b, v));
export function roam(el, plan, onMove) {
  const inn = el.querySelector(".cin"), heads = [...el.querySelectorAll(".ctop span")], mini = el.parentNode.querySelector(".cmini"), frame = mini.querySelector("i"), { W, H, CW, BW, BH } = plan, SLIM = 275 * plan.k, spot = `${plan.focus} ${BW}`, calm = matchMedia("(prefers-reduced-motion: reduce)").matches, MAX = 1.8;
  let vw = 1, vh = 1, now = null, goal = null, raf = 0, last = 0; const size = () => { vw = el.clientWidth; vh = Math.max(80, el.clientHeight - TOP); }, fit = () => Math.min((vw - 24) / W, (vh - 24) / H, 1), low = () => Math.min(fit(), .5);
  /* x, y: where the tree's own corner sits on the screen, below the headings; s: the scale */
  const tame = v => { const s = clamp(v.s, low(), MAX), w = W * s, h = H * s, mx = vw * .4, my = vh * .4; return { s, x: w < vw - 24 ? clamp(v.x, 0, vw - w) : clamp(v.x, vw - w - mx, mx), y: h < vh - 24 ? clamp(v.y, 0, vh - h) : clamp(v.y, vh - h - my, my) }; };
  function draw() {
    inn.style.transform = `translate(${now.x}px,${now.y + TOP}px) scale(${now.s})`; inn.style.setProperty("--s", now.s.toFixed(2)); /* lines stay visible from far away */ for (const h of heads) { h.style.transform = `translateX(${plan.col(+h.dataset.g) * now.s + now.x}px)`; h.style.width = `${Math.max(0, CW * now.s - 4)}px`; const t = CW * now.s < SLIM ? h.dataset.short : h.dataset.long; if (h.textContent !== t) h.textContent = t; h.classList.toggle("slimmed", CW * now.s < SLIM); }
    const a = clamp(-now.x / now.s / W, 0, 1), b = clamp((vw - now.x) / now.s / W, 0, 1), c = clamp(-now.y / now.s / H, 0, 1), d = clamp((vh - now.y) / now.s / H, 0, 1); frame.style.cssText = `left:${a * 100}%;top:${c * 100}%;width:${(b - a) * 100}%;height:${(d - c) * 100}%`; mini.hidden = b - a > .97 && d - c > .97;
    kept.set(spot, { ...now }); onMove?.({ start: -now.x / now.s <= plan.left + 4, end: (vw - now.x) / now.s >= W - 28, near: now.s >= MAX - .01, far: now.s <= low() + .005 });
  }
  /* never leave anyone looking at an empty patch: slide to the nearest person */
  let lost = 0; const find = () => { clearTimeout(lost); lost = setTimeout(() => { if (!el.isConnected || on.size || raf) return; const pos = plan.boxes.map(b => { const x = (b.x + BW / 2) * now.s + now.x, y = (b.y + BH / 2) * now.s + now.y; return { x, y, off: Math.hypot(Math.max(0, 40 - x, x - vw + 40), Math.max(0, 20 - y, y - vh + 20)) }; }).sort((a, b) => a.off - b.off)[0]; if (pos.off > 0) go({ ...now, x: now.x + clamp(vw / 2 - pos.x, -pos.off - 160, pos.off + 160), y: now.y + clamp(vh / 2 - pos.y, -pos.off - 120, pos.off + 120) }); }, 320); };
  const on = new Map();
  const step = t => { raf = 0; if (!el.isConnected) return; const k = 1 - Math.exp(-Math.min(50, t - last) / 85); last = t; let left = 0; for (const p of ["x", "y", "s"]) { const d = goal[p] - now[p]; now[p] += d * k; left = Math.max(left, Math.abs(d) * (p === "s" ? 900 : 1)); } if (left < .4) now = { ...goal }; else raf = requestAnimationFrame(step); draw(); if (!raf) find(); };
  function go(v, at) { goal = tame(v); if (at || calm || !now) { cancelAnimationFrame(raf); raf = 0; now = { ...goal }; draw(); find(); } else if (!raf) { last = performance.now(); raf = requestAnimationFrame(step); } }
  const zoom = (k, px = vw / 2, py = vh / 2, at) => { const g = at ? now : goal, s = clamp(g.s * k, low(), MAX), f = s / g.s; go({ s, x: px - (px - g.x) * f, y: py - (py - g.y) * f }, at); };
  const centre = (wx, wy, s = goal.s, at) => go({ s, x: vw / 2 - wx * s, y: vh / 2 - wy * s }, at);
  const whole = () => { const s = fit(); go({ s, x: (vw - W * s) / 2, y: (vh - H * s) / 2 }); };
  const here = e => { const r = el.getBoundingClientRect(); return [e.clientX - r.left, e.clientY - r.top - TOP]; };

  /* ---- wheel: a mouse wheel zooms towards the pointer; two fingers on a touchpad slide the tree, and pinching zooms ---- */
  let kind = "", when = 0;
  el.addEventListener("wheel", e => {
    e.preventDefault(); const u = e.deltaMode === 1 ? 33 : e.deltaMode === 2 ? 300 : 1, dx = e.deltaX * u, dy = e.deltaY * u; if (e.timeStamp - when > 250) kind = ""; when = e.timeStamp;
    if (e.ctrlKey) return zoom(Math.exp(-clamp(dy, -60, 60) * .009), ...here(e)); if (e.shiftKey) return go({ ...goal, x: goal.x - (dx || dy) });
    kind ||= Math.abs(dx) > 0 || (e.deltaMode === 0 && Math.abs(dy) < 40) ? "slide" : "zoom"; if (kind === "slide") go({ ...goal, x: goal.x - dx, y: goal.y - dy }, true); else zoom(Math.exp(-clamp(dy, -240, 240) * .0019), ...here(e));
  }, { passive: false });

  /* ---- drag, flick and pinch ---- */
  let moved = false, from = null, speed = [0, 0], seen = 0, gap = 0;
  const mid = () => { const p = [...on.values()]; return p.length > 1 ? [(p[0][0] + p[1][0]) / 2, (p[0][1] + p[1][1]) / 2, Math.hypot(p[0][0] - p[1][0], p[0][1] - p[1][1])] : [...p[0], 0]; };
  el.addEventListener("pointerdown", e => { if (e.pointerType === "mouse" && e.button) return; if (!on.size) moved = false; on.set(e.pointerId, here(e)); from = mid(); gap = 0; speed = [0, 0]; seen = e.timeStamp; if (on.size > 1) { moved = true; for (const i of on.keys()) try { el.setPointerCapture(i); } catch (x) {} } if (raf) go({ ...now }, true); });
  el.addEventListener("pointermove", e => {
    if (!on.has(e.pointerId)) return; if (e.pointerType === "mouse" && !e.buttons) return lift(e); on.set(e.pointerId, here(e)); const m = mid(), dx = m[0] - from[0], dy = m[1] - from[1];
    if (!moved) { if (Math.hypot(dx, dy) < (e.pointerType === "mouse" ? 5 : 9)) return; moved = true; try { el.setPointerCapture(e.pointerId); } catch (x) {} el.classList.add("drag"); }
    let v = { ...now, x: now.x + dx, y: now.y + dy }; if (m[2] && from[2]) { const s = clamp(now.s * m[2] / from[2], low(), MAX), f = s / now.s; v = { s, x: m[0] - (m[0] - v.x) * f, y: m[1] - (m[1] - v.y) * f }; }
    const dt = Math.max(1, e.timeStamp - seen); speed = [speed[0] * .7 + dx / dt * .3, speed[1] * .7 + dy / dt * .3]; seen = e.timeStamp; from = m; go(v, true);
  });
  const lift = e => { if (!on.delete(e.pointerId)) return; if (on.size) { from = mid(); return; } find(); el.classList.remove("drag"); if (moved && !calm && e.timeStamp - seen < 60 && Math.hypot(...speed) > .25) go({ ...now, x: now.x + clamp(speed[0], -3, 3) * 190, y: now.y + clamp(speed[1], -3, 3) * 190 }); };
  el.addEventListener("pointerup", lift); el.addEventListener("pointercancel", lift);
  el.addEventListener("click", e => { if (moved) { e.stopPropagation(); e.preventDefault(); moved = false; } }, true); el.addEventListener("dragstart", e => e.preventDefault());
  el.addEventListener("dblclick", e => { if (!e.target.closest(".cbox")) zoom(1.6, ...here(e)); });

  /* ---- keyboard ---- */
  el.addEventListener("keydown", e => { if (e.ctrlKey || e.metaKey || e.altKey) return; const a = { ArrowLeft: [140, 0], ArrowRight: [-140, 0], ArrowUp: [0, 110], ArrowDown: [0, -110], PageUp: [0, vh * .8], PageDown: [0, -vh * .8] }[e.key]; if (a) go({ ...goal, x: goal.x + a[0], y: goal.y + a[1] }); else if (/^[+=]$/.test(e.key)) zoom(1.3); else if (/^[-_]$/.test(e.key)) zoom(1 / 1.3); else if (/^(0|Home)$/.test(e.key)) whole(); else return; e.preventDefault(); });
  el.addEventListener("scroll", () => el.scrollTo(0, 0));      // a browser may nudge the box when someone tabs along; the tree is moved instead
  el.addEventListener("focusin", e => { if (!e.target.matches(".cbox:focus-visible")) return; const b = plan.boxes.find(x => x.id === (e.target.classList.contains("same") ? `${e.target.dataset.from}+` : e.target.dataset.id)); if (!b) return; const x = b.x * goal.s + goal.x, y = b.y * goal.s + goal.y; if (x < 0 || y < 0 || x + BW * goal.s > vw || y + BH * goal.s > vh) centre(b.x + BW / 2, b.y + BH / 2); });

  /* ---- the overview ---- */
  const point = e => { const r = mini.getBoundingClientRect(); centre((e.clientX - r.left) / r.width * W, (e.clientY - r.top) / r.height * H, goal.s, true); };
  mini.addEventListener("pointerdown", e => { e.preventDefault(); mini.setPointerCapture(e.pointerId); point(e); }); mini.addEventListener("pointermove", e => { if (mini.hasPointerCapture(e.pointerId)) point(e); }); mini.addEventListener("wheel", e => { e.preventDefault(); zoom(Math.exp(-clamp(e.deltaY, -240, 240) * .0019)); }, { passive: false });

  size(); const was = kept.get(spot); go(was || { s: 1, x: -plan.begin.x, y: vh / 2 - plan.begin.y }, true); new ResizeObserver(() => { if (!el.isConnected) return; const a = (vw / 2 - now.x) / now.s, b = (vh / 2 - now.y) / now.s; size(); centre(a, b, now.s, true); }).observe(el);
  return { zoom, whole, get at() { return { ...now }; }, reset() { go({ s: 1, x: -plan.begin.x, y: vh / 2 - plan.begin.y }); },
    to(id) { const b = plan.boxes.find(x => x.id === id); if (b) centre(b.x + BW / 2, b.y + BH / 2, Math.max(.9, goal.s)); },
    /* a few columns on or back, and up or down to wherever most people are */
    gen(d) { const s = Math.max(goal.s, .6), n = Math.max(1, Math.floor(vw / (CW * s)) - 1), c = Math.round((-goal.x / goal.s + 16 - plan.left) / CW) + d * n, left = clamp(plan.left + c * CW, plan.left, Math.max(plan.left, W - vw / s)) - 16, h = vh / s, w = vw / s, y0 = (vh / 2 - goal.y) / goal.s, inn = plan.boxes.filter(b => b.x >= left && b.x + BW <= left + w + 4);
      const best = inn.map(b => b.y + BH / 2).map(y => ({ y, n: inn.filter(b => b.y > y - h / 2 && b.y + BH < y + h / 2).length - Math.abs(y - y0) / 1200 })).sort((a, b) => b.n - a.n)[0]; go({ s, x: -left * s, y: vh / 2 - (best ? best.y : y0) * s }); } };
}
