/* Draws the oak with three.js. Loaded only after the page itself is readable. Draws only when something moves. */
import { WebGLRenderer, Scene, PerspectiveCamera, BufferGeometry, BufferAttribute, InstancedBufferAttribute, Mesh, InstancedMesh, ShaderMaterial, Matrix4, Vector3, Quaternion, Color, DoubleSide, TextureLoader, ShapeGeometry, Shape, CircleGeometry, SphereGeometry } from "./lib/three.min.js";

const VELLUM = "#f4f2e9", INK = "#2b231d", BARK = "#7d6248", ROOT = "#8a6d50", GOLD = "#c99a2c";
export const LEAF = { proven: "#2f6b45", probable: "#7fae3a", tentative: "#d9822b", marriage: "#b9b48f", none: "#6f8f6a" };
const lin = c => new Color(c).convertLinearToSRGB();      // colours are used exactly as written

const FOG = `float fogK = smoothstep(uFog.x, uFog.y, vDepth) * .55;`;
const woodMat = () => new ShaderMaterial({
  uniforms: { uGrow: { value: 1 }, uFog: { value: [20, 40] }, uVellum: { value: lin(VELLUM) }, uInk: { value: lin(INK) }, uCut: { value: 99 } }, side: DoubleSide,
  vertexShader: `attribute vec3 mid; attribute float t; attribute vec3 tint; attribute vec2 wrap; uniform float uGrow; varying float vY;
    varying vec3 vN; varying vec3 vV; varying vec3 vC; varying vec2 vW; varying float vDepth;
    void main(){ float k = smoothstep(t, t + .1, uGrow * 1.12); vec3 p = mix(mid, position, k);
      vec4 mv = modelViewMatrix * vec4(p, 1.); vN = normalize(normalMatrix * normal); vV = normalize(-mv.xyz); vC = tint; vW = wrap; vY = p.y; vDepth = -mv.z; gl_Position = projectionMatrix * mv; }`,
  fragmentShader: `uniform vec3 uVellum, uInk; uniform vec2 uFog; uniform float uCut; varying float vY; varying vec3 vN; varying vec3 vV; varying vec3 vC; varying vec2 vW; varying float vDepth;
    void main(){ if (vY > uCut) discard; if (!gl_FrontFacing) { gl_FragColor = vec4(.80, .69, .52, 1.); return; } vec3 n = normalize(vN); float f = abs(dot(n, normalize(vV)));
      float li = dot(n, normalize(vec3(-.45, .75, .6))) * .5 + .5;
      vec3 c = vC * mix(.62, 1.22, li);
      // fine engraved lines running along the wood, heavier on the shaded side
      float w = vW.x + sin(vW.y * 2.1) * .012, l = abs(fract(w * vW.y * 0. + w * 22.) - .5) * 2.;
      float line = smoothstep(.62, .95, l) * (1. - li) * .55; c = mix(c, uInk, line);
      c = mix(c, uInk, smoothstep(.42, .08, f) * .75);
      ${FOG} gl_FragColor = vec4(mix(c, uVellum, fogK), 1.); }`,
});
const leafMat = () => new ShaderMaterial({
  side: DoubleSide,
  uniforms: { uGrow: { value: 1 }, uFog: { value: [20, 40] }, uVellum: { value: lin(VELLUM) }, uInk: { value: lin(INK) }, uPick: { value: -1 }, uCut: { value: 99 } },
  vertexShader: `attribute float t; attribute vec3 tint; attribute float who; uniform float uGrow, uPick; varying vec3 vC; varying vec2 vP; varying float vDepth; varying float vL; varying float vPick; varying float vY;
    void main(){ float k = smoothstep(t, t + .1, uGrow * 1.12); vPick = 1. - step(.5, abs(who - uPick)); vec3 q = position; q.z += -q.y * q.y * .35 + abs(q.x) * .25;
      vec4 mv = modelViewMatrix * instanceMatrix * vec4(q * k * (1. + vPick * .45), 1.); vY = (instanceMatrix * vec4(0., 0., 0., 1.)).y; vec3 n = normalize(normalMatrix * mat3(instanceMatrix) * vec3(0., 0., 1.));
      vL = abs(dot(n, normalize(vec3(-.45, .75, .6)))); vC = tint; vP = position.xy; vDepth = -mv.z; gl_Position = projectionMatrix * mv; }`,
  fragmentShader: `uniform vec3 uVellum, uInk; uniform vec2 uFog; varying vec3 vC; varying vec2 vP; varying float vDepth; varying float vL; varying float vPick; varying float vY; uniform float uCut;
    void main(){ if (vY > uCut) discard; vec3 c = vC * mix(.8, 1.14, vL); float vein = smoothstep(.035, .0, abs(vP.x));
      float side = smoothstep(.09, .0, abs(fract(vP.y * 4.2 - abs(vP.x) * 2.6) - .5) * .5);
      c = mix(c, uInk, vein * .4 + side * .12); c = mix(c, vec3(.79,.6,.17), vPick * .55);
      ${FOG} gl_FragColor = vec4(mix(c, uVellum, fogK), 1.); }`,
});
const groundMat = tex => new ShaderMaterial({
  side: DoubleSide, transparent: true,
  uniforms: { map: { value: tex }, uSeam: { value: 0 }, uUp: { value: 0 }, uShade: { value: 1 } },
  vertexShader: `varying vec2 vU; void main(){ vU = uv; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
  fragmentShader: `uniform sampler2D map; uniform float uSeam, uUp, uShade; varying vec2 vU; void main(){ vec3 c = texture2D(map, vU).rgb; vec2 q = vU - .5; float r = length(q) * 2.;
    c = mix(c, vec3(.45,.36,.26), uShade * .75 * exp(-r * r * 22.)); c = mix(c, vec3(.79,.6,.17), uSeam * smoothstep(.006, .002, abs(q.x)));
    gl_FragColor = vec4(c, uUp * smoothstep(1., .985, r)); }`,
});

/* ---- shapes ---- */
function tubeGeometry(tubes, braid) {
  const pos = [], nor = [], mid = [], t = [], tint = [], wrap = [], idx = [], a = new Vector3(), b = new Vector3(), T = new Vector3(), N = new Vector3(), B = new Vector3(), up = new Vector3();
  const bark = lin(BARK), root = lin(ROOT), gold = lin(GOLD);
  for (const s of tubes) {
    const pts = s.pts, m = pts.length, sides = s.trunk ? 28 : s.r0 > .2 ? 14 : 7, c = braid ? gold : s.root ? root : bark, base = pos.length / 3;
    up.set(.13, .21, .97);
    for (let i = 0; i < m; i++) {
      a.fromArray(pts[Math.max(0, i - 1)]); b.fromArray(pts[Math.min(m - 1, i + 1)]); T.subVectors(b, a).normalize();
      N.crossVectors(T, up).normalize(); B.crossVectors(T, N).normalize(); up.copy(B).negate();       // carry the frame along, so the tube does not twist
      const f = i / (m - 1), y = pts[i][1];
      let r = s.r0 + (s.r1 - s.r0) * f; if (s.trunk) r = .47 + .75 * Math.exp(-Math.max(0, y) * 2.2);
      const tt = s.t0 + (s.t1 - s.t0) * f;
      for (let j = 0; j <= sides; j++) {
        const q = j / sides * Math.PI * 2, x = Math.cos(q), z = Math.sin(q), rr = s.trunk ? r * (1 + .1 * Math.sin(q * 5 + .6) * Math.exp(-Math.max(0, y) * .9)) : r;
        const n = [N.x * x + B.x * z, N.y * x + B.y * z, N.z * x + B.z * z];
        pos.push(pts[i][0] + n[0] * rr, pts[i][1] + n[1] * rr, pts[i][2] + n[2] * rr); nor.push(...n); mid.push(...pts[i]); t.push(tt); tint.push(c.r, c.g, c.b); wrap.push(j / sides * (s.trunk ? 2 : 1), f * m * .4);
        if (i < m - 1 && j < sides) { const k = base + i * (sides + 1) + j; idx.push(k, k + 1, k + sides + 1, k + 1, k + sides + 2, k + sides + 1); }
      }
    }
  }
  const g = new BufferGeometry(), set = (n, v, k) => g.setAttribute(n, new BufferAttribute(new Float32Array(v), k));
  set("position", pos, 3); set("normal", nor, 3); set("mid", mid, 3); set("t", t, 1); set("tint", tint, 3); set("wrap", wrap, 2); g.setIndex(idx);
  return g;
}
function oakLeaf() {
  const s = new Shape(), R = [[.05, .08], [.15, .2], [.1, .3], [.25, .42], [.16, .54], [.27, .68], [.16, .8], [.13, .94], [0, 1]];
  s.moveTo(0, -.12); s.lineTo(.02, 0);
  for (let i = 0; i < R.length - 1; i++) s.quadraticCurveTo(R[i][0], R[i][1], (R[i][0] + R[i + 1][0]) / 2, (R[i][1] + R[i + 1][1]) / 2);
  s.lineTo(0, 1);
  for (let i = R.length - 2; i >= 0; i--) s.quadraticCurveTo(-R[i][0], R[i][1], -(R[i][0] + (R[i - 1] || R[i])[0]) / 2, (R[i][1] + (R[i - 1] || R[i])[1]) / 2);
  s.lineTo(-.02, 0); s.closePath();
  return new ShapeGeometry(s, 2);
}
/* a three-strand plait round the edge of the map */
function plait(R) {
  const out = [], K = 21, N = K * 26;
  for (let s = 0; s < 3; s++) { const pts = []; for (let i = 0; i <= N; i++) { const a = i / N * Math.PI * 2, u = a * K + s * Math.PI * 2 / 3, r = R + .17 * Math.sin(u); pts.push([Math.cos(a) * r, .02 + .075 * Math.sin(2 * u), Math.sin(a) * r]); }
    out.push({ pts, r0: .055, r1: .055, t0: 0, t1: 0 }); }
  return out;
}

export function make(canvas) {
  const gl = new WebGLRenderer({ canvas, antialias: true, alpha: true, powerPreference: "low-power" });
  gl.setPixelRatio(Math.min(devicePixelRatio || 1, 2)); gl.setClearColor(0, 0);
  const scene = new Scene(), cam = new PerspectiveCamera(30, 1, .5, 120), wood = woodMat(), knot = woodMat(), leaves = leafMat(), beads = woodMat();
  let redraw = () => {};
  const gm = groundMat(null), maps = {};
  const stand = kind => { const t = maps[kind] ??= new TextureLoader().load(`img/ground-${kind}.webp`, () => { gm.uniforms.uUp.value = .97; redraw(); }); t.anisotropy = 8; gm.uniforms.map.value = t; gm.uniforms.uSeam.value = kind === "both" ? 1 : 0; };
  const disc = new Mesh(new CircleGeometry(4.3, 96).rotateX(-Math.PI / 2), gm); scene.add(disc, new Mesh(tubeGeometry(plait(4.48), true), knot));
  let parts = [];
  const q = new Quaternion(), q2 = new Quaternion(), M = new Matrix4(), v = new Vector3(), sc = new Vector3(), Y = new Vector3(0, 1, 0), ax = new Vector3();
  const rnd = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };

  function build(lay) {
    parts.forEach(p => { scene.remove(p); p.geometry.dispose(); }); parts = [];
    const trunk = new Mesh(tubeGeometry(lay.tubes), wood); trunk.frustumCulled = false; parts.push(trunk);
    // a spray of leaves for each person on the branches
    const list = []; lay.nodes.forEach((n, i) => { if (n.kind === "leaf") for (let k = 0; k < 9; k++) list.push([n, i, k]); if (n.kind === "spouse") for (let k = 0; k < 3; k++) list.push([n, i, k]); });
    const g = oakLeaf(), im = new InstancedMesh(g, leaves, Math.max(1, list.length)), t = new Float32Array(list.length), who = new Float32Array(list.length), tint = new Float32Array(list.length * 3), col = {};
    for (const k in LEAF) col[k] = lin(LEAF[k]);
    list.forEach(([n, i, k], j) => {
      const m = n.kind === "spouse" ? 3 : 9, a = k / m * Math.PI * 2 + rnd(i, 1) * 6, el = (rnd(i, k + 2) - .35) * 1.5, s = (n.kind === "spouse" ? .36 : .6) * (.82 + rnd(i, k + 20) * .36);
      ax.set(Math.cos(a) * Math.cos(el), Math.sin(el), Math.sin(a) * Math.cos(el)); q.setFromUnitVectors(Y, ax); q2.setFromAxisAngle(Y, rnd(i, k + 40) * 6); q.multiply(q2);
      M.compose(v.set(n.p[0] + ax.x * .05, n.p[1] + ax.y * .05, n.p[2] + ax.z * .05), q, sc.set(s, s, s)); im.setMatrixAt(j, M);
      t[j] = n.t * .95; who[j] = i; const c = col[n.lv || "none"], f = .9 + rnd(i, k + 60) * .2; tint.set([c.r * f, c.g * f, c.b * f], j * 3);
    });
    g.setAttribute("t", new InstancedBufferAttribute(t, 1)); g.setAttribute("who", new InstancedBufferAttribute(who, 1)); g.setAttribute("tint", new InstancedBufferAttribute(tint, 3)); im.frustumCulled = false; parts.push(im);
    // a bead on the roots for each ancestor
    const sp = new SphereGeometry(1, 20, 14), pos = [], nor = [], mid = [], tt = [], ti = [], wr = [], ix = [];
    lay.nodes.forEach(n => { if (n.kind !== "root" && n.kind !== "focus") return;
      const c = n.kind === "focus" ? lin(GOLD) : col[n.lv || "none"], r = n.kind === "focus" ? .27 : n.gen < 3 ? .27 : n.gen < 5 ? .22 : .17, b = pos.length / 3, P = sp.attributes.position, G = sp.index.array;
      for (let i = 0; i < P.count; i++) { const x = P.getX(i), y = P.getY(i), z = P.getZ(i); pos.push(n.p[0] + x * r, n.p[1] + y * r, n.p[2] + z * r * (n.kind === "focus" ? .45 : 1)); nor.push(x, y, z); mid.push(...n.p); tt.push(n.t); ti.push(c.r, c.g, c.b); wr.push(.5, 0); }
      for (const i of G) ix.push(b + i); });
    const bg = new BufferGeometry(); [["position", pos, 3], ["normal", nor, 3], ["mid", mid, 3], ["t", tt, 1], ["tint", ti, 3], ["wrap", wr, 2]].forEach(([n, a, k]) => bg.setAttribute(n, new BufferAttribute(new Float32Array(a), k))); bg.setIndex(ix);
    const be = new Mesh(bg, beads); be.frustumCulled = false; parts.push(be);
    scene.add(...parts);
  }
  return {
    kind: "3d", build, stand, onReady(f) { redraw = f; },
    size(w, h) { gl.setSize(w, h, false); cam.aspect = w / h; cam.updateProjectionMatrix(); },
    /* view: {az, el, dist, y, x} */
    draw(view, grow, pick) {
      const { az, el, dist, y, x } = view; cam.position.set(x + Math.sin(az) * Math.cos(el) * dist, y + Math.sin(el) * dist, Math.cos(az) * Math.cos(el) * dist); cam.lookAt(x, y, 0); cam.updateMatrixWorld();
      for (const m of [wood, leaves, beads, knot]) { m.uniforms.uFog.value = [dist - 1, dist + 12]; } for (const m of [wood, leaves, beads]) { m.uniforms.uGrow.value = grow; m.uniforms.uCut.value = view.cut ?? 99; } leaves.uniforms.uPick.value = pick;
      gm.uniforms.uShade.value = Math.max(0, Math.min(1, view.cut ?? 1));
      gl.render(scene, cam);
    },
    project(p, w, h) { v.fromArray(p).project(cam); return [(v.x + 1) / 2 * w, (1 - v.y) / 2 * h, v.z]; },
  };
}
