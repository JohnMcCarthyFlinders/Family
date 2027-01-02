/* A three-strand plait that truly passes over and under, drawn once and used for the title cards and the page header. */
function strands(n, w, h, pad) {
  const amp = (h - pad * 2) / 2, mid = h / 2, L = n * w, out = [];
  for (let s = 0; s < 3; s++) { const p = []; for (let i = 0; i <= n * 24; i++) { const x = i / (n * 24) * L; p.push([x, mid + amp * Math.sin(x / w * 2 * Math.PI + s * 2 * Math.PI / 3)]); } out.push(p); }
  return { out, L };
}
/* Each strand is cut into half-waves and painted in depth order, so every crossing is right. */
function pieces(n, w, h, pad) {
  const { out, L } = strands(n, w, h, pad), list = [], per = 24;
  out.forEach((p, s) => { for (let i = 0; i < p.length - 1; i += 2) { const seg = p.slice(Math.max(0, i - 1), i + 4), x = p[Math.min(i + 1, p.length - 1)][0]; list.push({ z: Math.cos(2 * (x / w * 2 * Math.PI + s * 2 * Math.PI / 3)), d: "M" + seg.map(q => q.map(v => v.toFixed(1)).join(" ")).join("L") }); } });
  return { list: list.sort((a, b) => a.z - b.z), L };
}
export function weaveBand(cream, gold) { const h = 15, { list, L } = pieces(2, 45, h, 3.4), a = `fill='none' stroke-linecap='butt'`; return `url("data:image/svg+xml,${encodeURIComponent(`<svg xmlns='http://www.w3.org/2000/svg' width='${L}' height='${h}' viewBox='0 0 ${L} ${h}'>${list.map(p => `<path d='${p.d}' ${a} stroke='${cream}' stroke-width='4.6'/><path d='${p.d}' ${a} stroke='${gold}' stroke-width='2.3'/>`).join("")}</svg>`)}")`; }
/* For the title cards: the strands draw themselves from the left. Each is drawn whole, then the over-passes are laid on top. */
export function weaveLine(n = 9) { const w = 62, h = 26, pad = 5, { out, L } = strands(n, w, h, pad), full = p => "M" + p.map(q => q.map(v => v.toFixed(1)).join(" ")).join("L"); const over = []; out.forEach((p, s) => { let run = []; p.forEach(q => { const z = Math.cos(2 * (q[0] / w * 2 * Math.PI + s * 2 * Math.PI / 3)); if (z > .25) run.push(q); else { if (run.length > 2) over.push(run); run = []; } }); if (run.length > 2) over.push(run); });
  return `<svg class="weave" viewBox="0 0 ${L} ${h}" aria-hidden="true">${out.map(p => `<path pathLength="1" d="${full(p)}"/>`).join("")}${over.map(r => { const t = r[0][0] / L, st = `style="animation-delay:${(.3 + t * 2.1).toFixed(2)}s;animation-duration:.3s"`; return `<path class="gap" pathLength="1" ${st} d="${full(r.slice(1, -1))}"/><path pathLength="1" ${st} d="${full(r)}"/>`; }).join("")}</svg>`; }
