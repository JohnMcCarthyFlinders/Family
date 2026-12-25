/* The same oak drawn flat, for devices without 3D and for anyone who prefers it. */
const LEAF = { proven: "#2f6b45", probable: "#7fae3a", tentative: "#d9822b", marriage: "#b9b48f", none: "#6f8f6a" };
export function make(canvas) {
  const c = canvas.getContext("2d"); let lay, W = 1, H = 1, k = 1, ox = 0, oy = 0;
  const X = p => ox + p[0] * k, Y = p => oy - p[1] * k;
  return {
    kind: "flat", build(l) { lay = l; }, onReady() {}, stand() {},
    size(w, h) { const d = Math.min(devicePixelRatio || 1, 2); W = w; H = h; canvas.width = w * d; canvas.height = h * d; c.setTransform(d, 0, 0, d, 0, 0); },
    draw(view, grow, pick) {
      k = H / (2 * Math.tan(Math.PI / 12) * view.dist); ox = W / 2 - view.x * k; oy = H / 2 + view.y * k;
      c.clearRect(0, 0, W, H); c.lineCap = "round";
      for (const s of lay.tubes) { if (s.t0 > grow) continue; const m = s.pts.length; c.strokeStyle = s.root ? "#8a6d50" : "#7d6248";
        for (let i = 1; i < m; i++) { const f = i / m; c.lineWidth = Math.max(1, 2 * k * (s.trunk ? .47 + .7 * Math.exp(-Math.max(0, s.pts[i][1]) * 1.9) : s.r0 + (s.r1 - s.r0) * f)); c.beginPath(); c.moveTo(X(s.pts[i - 1]), Y(s.pts[i - 1])); c.lineTo(X(s.pts[i]), Y(s.pts[i])); c.stroke(); } }
      c.strokeStyle = "#c99a2c"; c.lineWidth = 3; c.beginPath(); c.moveTo(X([-4.5, 0]), Y([0, 0])); c.lineTo(X([4.5, 0]), Y([0, 0])); c.stroke();
      lay.nodes.forEach((n, i) => { if (n.t > grow) return; c.fillStyle = n.kind === "focus" ? "#c99a2c" : LEAF[n.lv || "none"]; c.beginPath();
        const r = (n.kind === "spouse" ? .15 : n.kind === "leaf" ? .27 : .23) * k * (i === pick ? 1.5 : 1); c.arc(X(n.p), Y(n.p), Math.max(3, r), 0, 7); c.fill(); if (i === pick) { c.strokeStyle = "#2b231d"; c.lineWidth = 2; c.stroke(); } });
    },
    project(p) { return [X(p), Y(p), 0]; },
  };
}
