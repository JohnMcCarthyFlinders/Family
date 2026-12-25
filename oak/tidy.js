/* Spreads a pedigree out so that no two people in a generation touch and every couple sits over their own child.
   n = { ch: [n, n] }. Gives each n an x, one unit being the closest two people may stand; the child at the bottom is at 0. */
export function tidy(root, gap = .25) {
  const walk = n => { if (!n.ch.length) return { n, L: [0], R: [0], kids: [] };
    const kids = n.ch.map(walk); let L = kids[0].L.slice(), R = kids[0].R.slice(); kids[0].dx = 0;
    for (const k of kids.slice(1)) { let s = -1e9; for (let i = 0; i < Math.min(R.length, k.L.length); i++) s = Math.max(s, R[i] - k.L[i] + 1 + (i ? gap : 0)); k.dx = s; k.R.forEach((v, i) => { R[i] = Math.max(R[i] ?? -1e9, v + s); }); k.L.forEach((v, i) => { L[i] = Math.min(L[i] ?? 1e9, v + s); }); }
    const mid = (kids[0].dx + kids[kids.length - 1].dx) / 2; kids.forEach(k => { k.dx -= mid; }); return { n, L: [0, ...L.map(v => v - mid)], R: [0, ...R.map(v => v - mid)], kids }; };
  const put = (t, x) => { t.n.x = x; t.kids.forEach(k => put(k, x + k.dx)); }, t = walk(root); put(t, 0); return { min: Math.min(...t.L), max: Math.max(...t.R), depth: t.L.length - 1 };
}
