/* Works out where everyone goes on the oak. No drawing here: oak3d.js and flat.js both use the result.

   Roots     the direct ancestors of the person at the centre, father's side to the left, mother's to the right
   Branches  everyone descended from those ancestors: own children, brothers and sisters, cousins, and their partners

   Returns { nodes, tubes, limbs, count }.
   nodes  {id, p:[x,y,z], kind:"focus"|"root"|"leaf"|"spouse", gen, lv, t}   lv = how certain the link to the parents is
   tubes  {pts:[[x,y,z]...], r0, r1, t0, t1}                                 t  = 0 at the trunk, 1 at the tips
   limbs  {p, a, b, n}                                                      the couple a branch descends from */

const add = (a, b, k = 1) => [a[0] + b[0] * k, a[1] + b[1] * k, a[2] + b[2] * k];
const len = a => Math.hypot(a[0], a[1], a[2]);
const unit = a => { const l = len(a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; };
const cross = (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]];
const GOLD = Math.PI * (3 - Math.sqrt(5));

function bez(a, c1, c2, b, n) {
  const out = [];
  for (let i = 0; i <= n; i++) {
    const t = i / n, u = 1 - t, w = [u * u * u, 3 * u * u * t, 3 * u * t * t, t * t * t];
    out.push([0, 1, 2].map(k => w[0] * a[k] + w[1] * c1[k] + w[2] * c2[k] + w[3] * b[k]));
  }
  return out;
}
/* directions spread over a cap around d */
function fan(d, k, spread, twist) {
  if (k === 1) return [unit(add(d, [Math.sin(twist) * .3, .15, Math.cos(twist) * .3]))];
  const s = unit(cross(d, Math.abs(d[1]) > .9 ? [1, 0, 0] : [0, 1, 0])), u = cross(s, d), out = [];
  for (let i = 0; i < k; i++) {
    const r = spread * Math.sqrt((i + .6) / k), a = i * GOLD + twist;
    out.push(unit([0, 1, 2].map(j => d[j] * Math.cos(r) + (s[j] * Math.cos(a) + u[j] * Math.sin(a)) * Math.sin(r))));
  }
  return out;
}

export function layout(P, F, focus, cert) {
  const has = id => id && P[id];
  const parents = id => (P[id].famc || []).slice(0, 1).flatMap(f => F[f] ? [["husb", F[f].husb], ["wife", F[f].wife]] : []).filter(x => has(x[1]));
  const kids = id => [...new Set((P[id].fams || []).flatMap(f => F[f]?.chil || []))].filter(has);
  const partners = id => (P[id].fams || []).map(f => F[f] && (F[f].husb === id ? F[f].wife : F[f].husb)).filter(has);
  const RANK = { proven: 0, probable: 1, tentative: 2 };
  const link = (c, p) => cert[`${c}>${p}`]?.[0] || null;
  const linkUp = c => parents(c).map(x => link(c, x[1])).filter(Boolean).sort((a, b) => RANK[b] - RANK[a])[0] || null;
  const nodes = [], tubes = [], limbs = [], seen = new Set([focus]);

  /* ---- roots ---- */
  const up = new Map([[focus, { gen: 0, side: 0 }]]);
  const order = [];
  const weigh = (id, g, trail) => {
    const ps = parents(id).filter(x => !trail.has(x[1]) && !up.has(x[1]));
    ps.forEach(([role, x]) => up.set(x, { gen: g + 1, side: g ? up.get(id).side : role === "husb" ? -1 : 1 }));
    const ch = ps.map(([role, x]) => weigh(x, g + 1, new Set(trail).add(x)));
    return { id, g, ch, w: Math.max(1, ch.reduce((s, c) => s + c.w, 0)) };
  };
  const pedigree = weigh(focus, 0, new Set([focus]));
  const depth = g => g <= 5 ? 1.6 * g : 8 + .42 * (g - 5);
  const width = g => [0, 2.7, 5, 7, 8, 8.6][Math.min(g, 5)];
  let wob = 0;
  nodes.push({ id: focus, p: [0, 1.75, .82], kind: "focus", gen: 0, lv: linkUp(focus), t: 0 });
  const oneSide = pedigree.ch.length === 1;
  (function dig(n, a, b, pos, r) {
    if (!n.ch.length) return;
    const tot = n.ch.reduce((s, c) => s + c.w ** .8, 0); let at = a;
    // the two parents always have half the ground each, so the sides stay left and right
    n.ch.forEach((c, i) => {
      const share = n.g === 0 && n.ch.length === 2 ? .5 : c.w ** .8 / tot, a1 = at, b1 = at + (b - a) * share; at = b1;
      const g = c.g, mid = (a1 + b1) / 2;
      const p = [mid * width(g) * (oneSide && g === 1 ? 0 : 1) + (g > 5 ? Math.sin(g * 1.3) * .35 : Math.sin(g * 5 + mid * 9) * .12), -depth(g), g < 2 ? .3 : (((wob++ % 3) - 1) * .8 + .2 + (g > 5 ? Math.sin(g * 1.9) * .5 : 0))];
      const rr = Math.min(.3, .036 * Math.sqrt(1 + c.w * 1.9)), l = depth(g) - depth(g - 1);
      seen.add(c.id); order.push(c.id);
      nodes.push({ id: c.id, p, kind: "root", gen: g, lv: link(n.id, c.id), t: Math.min(1, g / 7) });
      const start = n.g ? pos : [oneSide ? 0 : mid * .8, .05, 0];
      tubes.push({ pts: bez(start, add(start, [0, -l * .55, 0]), add(p, [0, l * .5, 0]), p, 12), r0: n.g ? Math.min(r * .92, rr * 1.5) : .46, r1: rr * .82, t0: Math.min(1, (g - 1) / 7), t1: Math.min(1, g / 7), root: 1 });
      dig(c, a1, b1, p, rr);
    });
  })(pedigree, -1, 1, [0, 0, 0], .5);

  /* ---- branches ---- */
  const size = new Map();
  const count = (id, tr = new Set()) => { if (size.has(id)) return size.get(id); if (tr.has(id)) return 0; tr.add(id); let n = 1; for (const k of kids(id)) n += count(k, tr); size.set(id, n); return n; };
  const L = [];                                   // {ids, a, b, gen, side}
  if (kids(focus).length) L.push({ ids: kids(focus), a: focus, b: partners(focus)[0], gen: 0, side: 0 });
  for (const [c, { gen, side }] of up) {
    const ps = parents(c).map(x => x[1]); if (!ps.length) continue;
    const ids = [...new Set(ps.flatMap(kids))].filter(k => !up.has(k));
    if (ids.length) L.push({ ids, a: ps[0], b: ps[1], gen: gen + 1, side: gen === 0 ? 0 : side });
  }
  const free = [];                                // nodes that may shuffle to make room
  const wood = [];
  const grow = (id, from, dir, step, g, base) => {
    if (seen.has(id)) return null; seen.add(id);
    const n = { id, p: add(from.p, dir, step), kind: "leaf", gen: g, lv: linkUp(id), d: dir, from, n: count(id) };
    nodes.push(n); free.push(n); wood.push(n);
    partners(id).filter(s => !seen.has(s) && !up.has(s)).forEach((s, i) => { seen.add(s); nodes.push({ id: s, kind: "spouse", gen: g, lv: "marriage", mate: n, k: i }); });
    const ks = kids(id).filter(k => !seen.has(k)).sort((a, b) => count(b) - count(a));
    fan(dir, ks.length, Math.min(1.15, .4 + .1 * ks.length), base + g).forEach((d, i) => grow(ks[i], n, unit(add(d, [0, .1, 0])), 1 + .17 * Math.sqrt(count(ks[i])), g + 1, base + i));
    return n;
  };
  const bough = { "-1": null, "1": null, "0": null };
  const top = { p: [0, 3.3, 0], d: [0, 1, 0], n: 60, fixed: 1 };
  const mk = (s, p, n) => { bough[s] = { a: top.p, c: [s * 1.1, 4.6, 0], b: p, n }; };
  const sideN = s => L.filter(l => l.side === s).reduce((t, l) => t + l.ids.reduce((x, i) => x + count(i), 0), 0);
  for (const s of [-1, 1]) if (sideN(s)) mk(s, [s * (oneSide ? .9 : 3.3), 6.9, 0], sideN(s));
  if (sideN(0)) bough[0] = { a: top.p, c: [0, 4.6, 0], b: [0, 6.4, 0], n: sideN(0) };
  const on = (b, u) => [0, 1, 2].map(k => (1 - u) ** 2 * b.a[k] + 2 * u * (1 - u) * b.c[k] + u * u * b.b[k]);
  for (const s of [0, -1, 1]) {
    const mine = L.filter(l => l.side === s).sort((a, b) => a.gen - b.gen);
    mine.forEach((l, i) => {
      l.ids = l.ids.filter(k => !seen.has(k)); if (!l.ids.length) return;
      const tot = l.ids.reduce((x, k) => x + count(k), 0), f = mine.length > 1 ? i / (mine.length - 1) : 0;
      const el = s ? 1.2 - 1.12 * f : 1.35, az = s ? ((i * .618) % 1 - .5) * 2.5 : i * 2.4;
      const flip = oneSide && s ? (i % 2 ? -1 : 1) : 1;      // a one-sided tree still fills both sides of the crown
      const dir = unit(s ? [s * flip * Math.cos(el) * Math.cos(az), Math.sin(el), Math.cos(el) * Math.sin(az)] : [Math.cos(az) * .22, 1, Math.sin(az) * .22]);
      const u = s ? 1 - .72 * f : .9, start = { p: on(bough[s], u), d: dir, fixed: 1 };
      const fork = { p: add(start.p, dir, 1.1 + .3 * Math.sqrt(tot)), d: dir, from: start, n: tot, lv: null, fork: 1 };
      free.push(fork); wood.push(fork);
      const ks = l.ids.sort((a, b) => count(b) - count(a));
      fan(dir, ks.length, Math.min(1.25, .45 + .1 * ks.length), i).forEach((d, j) => grow(ks[j], fork, unit(add(d, [0, .12, 0])), 1.05 + .17 * Math.sqrt(count(ks[j])), l.gen, i + j));
      limbs.push({ node: fork, a: l.a, b: l.b, n: tot, gen: l.gen, side: s });
    });
  }
  // Leaves push each other apart, and are drawn back towards their branch.
  const rest = free.map(n => len(add(n.p, n.from.p, -1)));
  for (let it = 0; it < 70; it++) {
    for (let i = 0; i < free.length; i++) for (let j = i + 1; j < free.length; j++) {
      const a = free[i].p, b = free[j].p, dx = a[0] - b[0], dy = a[1] - b[1], dz = a[2] - b[2], q = dx * dx + dy * dy + dz * dz;
      if (q < 1.25 && q > 1e-6) { const l = Math.sqrt(q), k = (1.118 - l) / l * .32; a[0] += dx * k; a[1] += dy * k; a[2] += dz * k; b[0] -= dx * k; b[1] -= dy * k; b[2] -= dz * k; }
    }
    free.forEach((n, i) => {
      const v = add(n.p, n.from.p, -1), l = len(v) || 1, k = (rest[i] - l) / l * .18;
      n.p[0] += v[0] * k; n.p[1] += v[1] * k; n.p[2] += v[2] * k;
      if (n.p[1] < 3.1) n.p[1] += (3.1 - n.p[1]) * .5;                       // keep the crown clear of the ground
      const z = n.p[2]; if (Math.abs(z) > 4.4) n.p[2] -= (z - Math.sign(z) * 4.4) * .2;
      const o = [n.p[0], (n.p[1] - 4.2) * 1.12, n.p[2]], R = len(o), far = 7.6; if (R > far) { const k = (R - far) / R * .3; n.p[0] -= o[0] * k; n.p[1] -= o[1] * k / 1.12; }
    });
  }
  const far = Math.max(1, ...free.map(n => len(add(n.p, top.p, -1))));
  const tt = p => .12 + .88 * Math.min(1, len(add(p, top.p, -1)) / far);
  const rad = n => Math.min(.34, .034 * Math.sqrt(1 + n * 1.9));
  tubes.push({ pts: [[0, -.02, 0], [0, .2, 0], [.03, .8, 0], [.05, 1.6, 0], [0, 2.5, 0], [0, 3.5, 0]], trunk: 1, r0: 1.05, r1: .5, t0: 0, t1: .12 });
  for (const s of ["-1", "1", "0"]) if (bough[s]) { const b = bough[s], pts = []; for (let i = 0; i <= 10; i++) pts.push(on(b, i / 10)); pts[0] = [0, 2.9, 0];
    tubes.push({ pts, r0: .46, r1: Math.max(.09, rad(b.n) * .55), t0: .1, t1: tt(b.b) }); }
  for (const n of wood) {
    const a = n.from.p, v = add(n.p, a, -1), l = len(v), d0 = n.from.d;
    tubes.push({ pts: bez(a, add(a, d0, l * .38), add(n.p, unit(v), -l * .3), n.p, 7), r0: Math.min(rad(n.n) * 1.15, n.from.n ? rad(n.from.n) : .3), r1: rad(Math.max(1, n.n * .6)), t0: tt(a), t1: tt(n.p) });
  }
  for (const n of nodes) {
    if (n.kind === "leaf") n.t = tt(n.p);
    if (n.kind === "spouse") { const m = n.mate, a = 2.2 + n.k * 1.9; n.p = add(m.p, [Math.cos(a) * .36, -.16, .3 * Math.sin(a)]); n.t = tt(n.p); delete n.mate; }
  }
  return { nodes, tubes, limbs: limbs.map(l => ({ p: l.node.p, a: l.a, b: l.b, n: l.n, gen: l.gen, side: l.side })), count: seen.size, sided: oneSide };
}
