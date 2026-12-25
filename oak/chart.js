/* The simple tree: a plain chart. One column for each generation, all the same distance apart, the oldest to the right. */
import { T, name, years, esc, parentsOf, childrenOf, spouseIn, certOf, LEVELS } from "./core.js";
import { tidy } from "./tidy.js";
const HEAD = g => g < 0 ? "Children" : ["", "Parents", "Grandparents", "Great-grandparents", "Great-great-grandparents"][g] || `${g - 2} × great-grandparents`;
export function chart(focus) {
  const small = innerWidth < 900, BW = small ? 212 : 236, BH = 84, CW = BW + (small ? 40 : 60), RH = BH + 16, seen = new Map();
  const up = (id, g) => { const n = { id, g, ch: [] }; seen.set(id, n); for (const p of parentsOf(id)) { /* cousins who married: the shared ancestors are drawn once, and the second child points to them */ if (!seen.has(p)) n.ch.push(up(p, g + 1)); else { const m = n.ch.find(c => c.note); if (m) m.note.push(p); else n.ch.push({ note: [p], id: `${id}+`, g: g + 1, ch: [] }); } } return n; };
  const F = T.F[focus], heads = F ? [F.husb, F.wife].filter(x => T.P[x]) : [focus], roots = heads.map(id => up(id, 0)), pair = { ch: roots }, size = tidy(F ? pair : roots[0], .18), all = []; if (F) size.depth--; if (roots.length === 2) { roots[0].x = -.54; roots[1].x = .54; }
  (function list(n) { if (n.id) all.push(n); n.ch.forEach(list); })(F ? pair : roots[0]);
  const kids = F ? F.chil.filter(c => T.P[c]) : childrenOf(focus), mates = F ? [] : T.P[focus].fams.map(f => spouseIn(f, focus)).filter(x => T.P[x]), first = kids.length ? -1 : 0;
  const boxes = all.map(n => ({ id: n.id, g: n.g, y: n.x, note: n.note, cls: n.g ? "" : "me" })); mates.forEach((id, i) => boxes.push({ id, g: 0, y: i + 1, cls: "mate" })); kids.forEach((id, i) => boxes.push({ id, g: -1, y: i - (kids.length - 1) / 2, cls: "" }));
  const lo = Math.min(...boxes.map(b => b.y)), hi = Math.max(...boxes.map(b => b.y)), X = g => (g - first) * CW + 16, Y = y => (y - lo) * RH + 14, W = X(size.depth) + BW + 24, H = Y(hi) + BH + 24, by = new Map(boxes.map(b => [b.id, b])), lines = [];
  const join = (x0, y0, x1, y1, c) => { const m = (x0 + x1) / 2, r = Math.min(9, Math.abs(y1 - y0) / 2), s = Math.sign(y1 - y0); lines.push(`<path class="${c}" d="M${x0},${y0}${r < 1 ? `H${x1}` : `H${m - r}Q${m},${y0} ${m},${y0 + r * s}V${y1 - r * s}Q${m},${y1} ${m + r},${y1}H${x1}`}"/>`); }, mid = b => Y(b.y) + BH / 2;
  for (const n of all) for (const c of n.ch) join(X(n.g) + BW, mid(by.get(n.id)), X(c.g), mid(by.get(c.id)), certOf(n.id, c.note?.[0] || c.id)?.lv || "");
  const own = F ? Y((roots[0].x + roots[roots.length - 1].x) / 2) + BH / 2 : mid(by.get(focus)); for (const k of kids) join(X(-1) + BW, mid(by.get(k)), X(0), own, "proven");
  if (F && roots.length > 1) lines.push(`<path class="wed" d="M${X(0) + 8},${Y(roots[0].x) + BH}V${Y(roots[1].x)}"/>`);
  const at = b => `style="left:${X(b.g)}px;top:${Y(b.y)}px;width:${BW}px;height:${BH}px"`, box = b => b.note ? `<button class="cbox same" data-act="jump" data-id="${b.note[0]}" ${at(b)}><span>${b.note.length > 1 ? "Parents" : "Parent"} already shown: ${esc(b.note.map(x => T.P[x].given || name(x)).join(" and "))}</span></button>`
    : `<button class="cbox ${b.cls} ${T.P[b.id].sex || ""}" data-act="look" data-id="${b.id}" ${at(b)}><b>${esc(name(b.id))}</b><span>${b.cls === "mate" ? "Married. " : ""}${esc(years(b.id) || "Dates not known")}</span></button>`;
  const cols = []; for (let g = first; g <= size.depth; g++) cols.push(`<span style="left:${X(g)}px;width:${BW}px">${g ? HEAD(g) : ""}</span>`);
  return { html: `<div class="chart" tabindex="0" role="region" aria-label="Family tree chart. Scroll right for older generations."><div class="ctop" style="width:${W}px">${cols.join("")}</div><div class="cin" style="width:${W}px;height:${H}px"><svg width="${W}" height="${H}" aria-hidden="true">${lines.join("")}</svg>${boxes.map(box).join("")}</div></div>`,
    start: el => { el.scrollTo(first < 0 && small ? X(0) - 16 : 0, own - el.clientHeight / 2 + 30); }, depth: size.depth,
    /* a few columns on or back; and up or down to wherever most people are */
    move: (el, d) => { const left = Math.max(0, Math.min(el.scrollWidth - el.clientWidth, Math.round((el.scrollLeft - X(first) + 16) / CW + d * Math.max(1, Math.floor(el.clientWidth / CW) - 1)) * CW)), w = el.clientWidth, h = el.clientHeight, inn = boxes.filter(b => X(b.g) >= left - 4 && X(b.g) + BW <= left + w + 4), tops = inn.map(b => Y(b.y) + BH / 2 + 23 - h / 2).map(t => ({ t, n: inn.filter(b => Y(b.y) > t && Y(b.y) + BH < t + h - 46).length - Math.abs(t - el.scrollTop) / 1200 })).sort((a, b) => b.n - a.n), top = tops.length ? tops[0].t : el.scrollTop; el.scrollTo({ left, top, behavior: "smooth" }); },
    key: `<ul class="ckey">${["proven", "probable", "tentative"].map(k => `<li><svg width="46" height="12" aria-hidden="true"><path class="${k}" d="M2,6H44"/></svg><span><b>${LEVELS[k][0]}</b> ${esc(LEVELS[k][1].charAt(0).toLowerCase() + LEVELS[k][1].slice(1))}</span></li>`).join("")}</ul>` };
}
/* mouse dragging, for those who expect it; fingers and wheels scroll it as they would any page */
export function dragger(el) {
  let d = null, moved = false; el.addEventListener("pointerdown", e => { if (e.pointerType !== "mouse" || e.button) return; d = [e.clientX, e.clientY, el.scrollLeft, el.scrollTop]; moved = false; });
  addEventListener("pointermove", e => { if (!d || !el.isConnected) return; const x = e.clientX - d[0], y = e.clientY - d[1]; if (!moved && Math.hypot(x, y) < 6) return; moved = true; el.classList.add("drag"); el.scrollTo(d[2] - x, d[3] - y); }); addEventListener("pointerup", () => { d = null; el.classList.remove("drag"); });
  el.addEventListener("click", e => { if (moved) { e.stopPropagation(); e.preventDefault(); moved = false; } }, true);
}
