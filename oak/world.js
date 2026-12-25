/* The family's country in relief at dusk, with the oak growing from it. Drawn with three.js.
   Loaded only when the page itself is ready. Works out nothing about the family: layout.js does that. */
import { WebGLRenderer, Scene, PerspectiveCamera, BufferGeometry, BufferAttribute, InstancedBufferAttribute, Mesh, InstancedMesh, ShaderMaterial, Matrix4, Vector2, Vector3, Vector4, Quaternion, Color, DoubleSide, BackSide, AdditiveBlending, Texture, ShapeGeometry, Shape, SphereGeometry, Points, LinearFilter, LinearMipmapLinearFilter } from "./lib/three.min.js";
import { LANDS, spot, inside } from "./lands.js";
import { minis } from "./minis.js";
const HERE = new URL(".", import.meta.url), rgb = c => { const k = new Color(c).convertLinearToSRGB(); return [k.r, k.g, k.b]; };
export const LEAF = { proven: "#2f7a4b", probable: "#8fc043", tentative: "#e08a34", marriage: "#b9b48f", none: "#7f9f78" };
const MAXP = 6;

/* one sky for everything, so the land melts into it */
const SKY = `
  uniform float uTime, uUnder, uDay; uniform vec3 uSun;
  float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float ns(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h21(i), h21(i + vec2(1, 0)), f.x), mix(h21(i + vec2(0, 1)), h21(i + vec2(1, 1)), f.x), f.y); }
  float fbm(vec2 p){ float a = .5, s = 0.; for (int i = 0; i < 4; i++) { s += a * ns(p); p = p * 2.03 + 17.; a *= .5; } return s; }
  vec3 rim(vec3 d){ float s = .5 + .5 * dot(normalize(d.xz + 1e-5), normalize(uSun.xz));
    vec3 dusk = mix(vec3(.105, .145, .190), vec3(.36, .25, .25), smoothstep(.5, .97, s)); dusk = mix(dusk, vec3(.86, .46, .20), pow(s, 14.) * .92);
    vec3 earth = vec3(.070, .048, .034); return mix(mix(dusk, vec3(.90, .86, .74), uDay), earth, uUnder); }`;
const skyMat = () => new ShaderMaterial({ side: BackSide, depthWrite: false, uniforms: {},
  vertexShader: `varying vec3 vD; void main(){ vD = position; gl_Position = projectionMatrix * modelViewMatrix * vec4(position, 1.); }`,
  fragmentShader: SKY + `varying vec3 vD; void main(){ vec3 d = normalize(vD); float h = max(d.y, 0.);
    vec3 c = mix(rim(d), mix(vec3(.022, .045, .085), vec3(.90, .87, .77), uDay), pow(smoothstep(0., .46, h), .72) * (1. - uUnder));
    float s = max(dot(d, uSun), 0.); float gw = (1. - uUnder) * (1. - uDay); c = mix(c, vec3(.93, .52, .23), pow(s, 16.) * .42 * gw); c = mix(c, vec3(1., .80, .50), pow(s, 130.) * .60 * gw); c = mix(c, vec3(1., .86, .58), smoothstep(.9988, .9993, s) * gw);
    vec2 q = d.xz / (h + .14); float cl = smoothstep(.46, .92, fbm(q * vec2(.9, 2.1) + vec2(uTime * .006, 0.))) * smoothstep(.0, .12, h) * smoothstep(.95, .3, h);
    vec3 lit = mix(vec3(.10, .13, .19), vec3(.90, .46, .27), pow(.5 + .5 * dot(normalize(d.xz), normalize(uSun.xz)), 7.));
    c = mix(c, lit, cl * .62 * (1. - uUnder) * (1. - uDay * .8));
    vec2 st = floor(d.xz / (h + .35) * 210.); float r = h21(st); c += vec3(.85, .9, 1.) * step(.9965, r) * (.35 + .65 * sin(uTime * (1. + r * 3.) + r * 90.) * .5 + .3) * smoothstep(.22, .6, h) * (1. - cl) * (1. - uUnder) * (1. - uDay);
    vec2 e2 = vec2(atan(d.x, -d.z) * 3., d.y * 7.); float st2 = fbm(e2 * vec2(1.2, 3.) + fbm(e2 * 2.) * 1.6), peb = smoothstep(.70, .78, ns(e2 * 13.)); vec3 soil = mix(vec3(.085, .056, .038), vec3(.31, .20, .12), st2 * st2 * 1.5) + peb * vec3(.05, .04, .03); soil *= mix(1., .35, smoothstep(.0, -.55, d.y)) * (.55 + .75 * exp(-e2.x * e2.x * .22));
    c = mix(c, soil, uUnder);
    gl_FragColor = vec4(c, 1.); }` });
const landMat = () => new ShaderMaterial({ side: DoubleSide, uniforms: { map: { value: null }, light: { value: null }, uPl: { value: Array.from({ length: MAXP + 1 }, () => new Vector4()) }, uFog: { value: 34 }, uMist: { value: 1 }, uRise: { value: 1 }, uFrom: { value: new Vector2() }, uSpan: { value: 1 } },
  vertexShader: `attribute float raw; uniform float uRise, uSpan; uniform vec2 uFrom; varying vec2 vU; varying vec3 vW; varying float vH; varying float vR;
    void main(){ vU = uv; float d = length(position.xz - uFrom) / uSpan; vR = smoothstep(d * .8, d * .8 + .32, uRise * 1.14);
      vec3 p = position; p.y *= vR * (1. + .10 * sin(vR * 3.1416)); vH = p.y; vec4 w = modelMatrix * vec4(p, 1.); vW = w.xyz; gl_Position = projectionMatrix * viewMatrix * w; }`,
  fragmentShader: SKY + `uniform sampler2D map, light; uniform vec4 uPl[${MAXP + 1}]; uniform float uFog, uMist, uRise; varying vec2 vU; varying vec3 vW; varying float vH; varying float vR;
    void main(){
      vec3 dir = vW - cameraPosition; float dist = length(dir); dir /= dist;
      if (!gl_FrontFacing) { float n = fbm(vW.xz * 1.7); vec3 e = mix(vec3(.050, .034, .024), vec3(.16, .105, .065), n) * (1. + .9 * exp(-dot(vW.xz - uPl[${MAXP}].xy, vW.xz - uPl[${MAXP}].xy) * .02)); gl_FragColor = vec4(mix(e, rim(dir), 1. - exp(-dist * dist / 1500.)), 1.); return; }
      vec3 pr = texture2D(map, vU).rgb, L = texture2D(light, vU).rgb; float g = dot(pr, vec3(.299, .587, .114)), lit = L.r * 2.1, ao = L.g * 1.2, land = L.b;
      float gr = ns(vW.xz * 34.) * .6 + ns(vW.xz * 90.) * .4; vec3 pap = (.90 + .20 * gr) * pow(clamp(g * vec3(.90, .84, .68) + (pr - g) * .72, 0., 1.), vec3(1.30)); float ink = smoothstep(.62, .22, g); pap = mix(pap, vec3(.17, .185, .10), ink * .82);
      vec3 dusk = pap * (vec3(.27, .36, .46) * .92 * ao + vec3(1.16, .80, .47) * lit * .60);
      float sun = pow(max(dot(normalize(vec3(dir.x, abs(dir.y), dir.z)), uSun), 0.), 5.);
      float rp = fbm(vW.xz * 1.9 + uTime * .12) - fbm(vW.xz * 2.4 - uTime * .09 + 9.);
      vec3 sea = mix(vec3(.030, .075, .095), rim(dir) * .55, .35 + .4 * sun) + vec3(1., .62, .30) * smoothstep(.10, .26, rp) * (.10 + sun * .55) + (g - .62) * .10;
      vec3 c = mix(sea, dusk, land);
      // the flat sheet before dusk falls
      vec3 page = mix(pr, vec3(g) * vec3(1.06, 1.01, .88), .45) * 1.12; float dk = clamp(vR * 1.5 - .1, 0., 1.); c = mix(page * mix(1., .62, clamp(uRise * 3., 0., 1.)), c, smoothstep(0., 1., dk) * (1. - uDay));
      float ed = 1. - abs(dk * 2. - 1.); c += vec3(1., .66, .26) * pow(ed, 6.) * .28 * (1. - uDay);
      for (int i = 0; i <= ${MAXP}; i++) { vec2 q = vW.xz - uPl[i].xy; float e = exp(-dot(q, q) / (uPl[i].z * uPl[i].z)); c += (pap * 1.5 + .05) * vec3(1.25, .74, .30) * uPl[i].w * e; }
      float low = smoothstep(.62, .02, vH) * land, m = low * smoothstep(.36, .74, fbm(vW.xz * .13 + vec2(uTime * .012, uTime * .005))) * uMist * vR; vec3 fogC = rim(dir);
      c = mix(c, mix(fogC, vec3(.62, .56, .52), .3), m * .42 * (1. - uDay));
      float f = 1. - exp(-pow(dist / uFog, 2.2)); vec2 b = min(vU, 1. - vU); float edge = 1. - smoothstep(.0, .11, min(b.x, b.y) + (fbm(vW.xz * .09) - .5) * .05);
      gl_FragColor = vec4(mix(c, fogC, clamp(max(f, edge * (1. - uDay * .5)), 0., 1.)), 1.); }` });
const solid = (extra, body) => new ShaderMaterial({ side: DoubleSide, uniforms: { uGrow: { value: 1 }, uFog: { value: 34 }, uP: { value: new Array(MAXP).fill(1) } }, vertexShader: extra, fragmentShader: SKY + body });
const LIGHTING = `vec3 V = normalize(cameraPosition - vW); if (dot(n, V) < 0.) n = -n;
  float k = max(dot(n, uSun), 0.), sky = n.y * .5 + .5, back = pow(1. - max(dot(n, V), 0.), 3.);
  vec3 li = mix(vec3(.20, .17, .16), vec3(.34, .42, .54), sky) + vec3(1.30, .80, .40) * k * 1.15 + mix(vec3(.30, .38, .50), vec3(1.2, .6, .25), max(dot(-V, uSun), 0.)) * back * .8;`;
const FOGF = `vec3 dir = normalize(vW - cameraPosition); float ds = distance(vW, cameraPosition), f = 1. - exp(-pow(ds / uFog, 2.2)); c = mix(c, rim(dir), f);`;
const woodMat = () => solid(`attribute vec3 mid; attribute float t; attribute vec3 tint; attribute vec2 wrap; uniform float uGrow; varying vec3 vN, vW, vC; varying vec2 vU;
    void main(){ float k = smoothstep(t, t + .1, uGrow * 1.12); vec4 w = modelMatrix * vec4(mix(mid, position, k), 1.); vW = w.xyz; vN = mat3(modelMatrix) * normal; vC = tint; vU = wrap; gl_Position = projectionMatrix * viewMatrix * w; }`,
  `uniform float uFog; varying vec3 vN, vW, vC; varying vec2 vU; void main(){ vec3 n = normalize(vN); ${LIGHTING}
    float l = abs(fract((vU.x + sin(vU.y * 2.1) * .012 + (ns(vec2(vU.x * 9., vU.y * 2.2)) - .5) * .05) * 26.) - .5) * 2.; vec3 moss = vec3(.36, .42, .20); vec3 c = vC * mix(li, vec3(1.05, .82, .62) * (.55 + .6 * max(dot(n, V), 0.)), uUnder);
    c *= .78 + .34 * ns(vec2(vU.x * 40., vU.y * 6.)); c = mix(c, c * moss * 2., smoothstep(.55, .8, ns(vW.xz * 1.6 + vW.y)) * .4 * (1. - uUnder)); c *= 1. - smoothstep(.5, .95, l) * .5; ${FOGF} gl_FragColor = vec4(c, 1.); }`);
const leafMat = () => { const m = solid(`attribute float t; attribute vec3 tint; attribute float who; uniform float uGrow, uPick, uTime; varying vec3 vN, vW, vC; varying vec2 vP; varying float vK;
    void main(){ float k = smoothstep(t, t + .1, uGrow * 1.12); vK = 1. - step(.5, abs(who - uPick)); vec3 q = position; q.z += -q.y * q.y * .35 + abs(q.x) * .25;
      vec4 w = modelMatrix * instanceMatrix * vec4(q * k * (1. + vK * .5), 1.); float wind = sin(uTime * 1.1 + w.x * .7 + w.z * .5) * .5 + sin(uTime * 2.3 + w.y * 1.7 + who) * .25; w.xz += vec2(.045, .03) * wind * position.y; w.y += .02 * wind * position.y;
      vW = w.xyz; vN = mat3(modelMatrix) * mat3(instanceMatrix) * vec3(0., 0., 1.); vC = tint; vP = position.xy; gl_Position = projectionMatrix * viewMatrix * w; }`,
  `uniform float uFog; uniform vec3 uHeart; varying vec3 vN, vW, vC; varying vec2 vP; varying float vK; void main(){ vec3 n = normalize(vN); ${LIGHTING}
    float thru = pow(max(dot(-V, uSun), 0.), 3.) * .55, deep = smoothstep(1.2, 6.8, length((vW - uHeart) * vec3(1., 1.15, 1.))); vec3 base = mix(vec3(dot(vC, vec3(.3, .5, .2))), vC, .86); vec3 c = base * (li * .66 + .10) * mix(.42, 1.08, deep) + base * vec3(1.35, 1., .4) * thru * deep;
    float vein = smoothstep(.035, .0, abs(vP.x)), side = smoothstep(.09, .0, abs(fract(vP.y * 4.2 - abs(vP.x) * 2.6) - .5) * .5); c *= 1. - vein * .3 - side * .12;
    c = mix(c, vec3(1., .80, .36), vK * .62); ${FOGF} gl_FragColor = vec4(c, 1.); }`); m.uniforms.uPick = { value: -1 }; m.uniforms.uHeart = { value: new Vector3() }; return m; };
const miniMat = () => solid(`attribute vec3 tint; attribute float foot, when; uniform float uP[${MAXP}]; varying vec3 vN, vW, vC;
    void main(){ int i = int(floor(when)); float d = fract(when), g = 0.; for (int j = 0; j < ${MAXP}; j++) if (j == i) g = uP[j]; float k = clamp((g * 1.7 - d) / .7, 0., 1.); float e = k <= 0. ? 0. : 1. + 1.9 * pow(k - 1., 3.) + .9 * pow(k - 1., 2.);
      vec3 p = position; if (foot > -50.) p.y = foot + (p.y - foot) * e; else p.y -= (1. - step(.02, k)) * 50.; vW = p; vN = normal; vC = tint; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); if (k <= 0.) gl_Position = vec4(2., 2., 2., 1.); }`,
  `uniform float uFog; varying vec3 vN, vW, vC; void main(){ vec3 n = normalize(vN); ${LIGHTING} vec3 c = vC.r > 2. ? vec3(1., .78, .38) : vC * li; if (vC.r > .85 && vC.r < 1.1 && vC.b < .4) c = vC * (.45 + li * .7); ${FOGF} gl_FragColor = vec4(c, 1.); }`);
const lampMat = () => new ShaderMaterial({ transparent: true, depthWrite: false, blending: AdditiveBlending, uniforms: { uGrow: { value: 1 }, uP: { value: new Array(MAXP).fill(1) }, uPx: { value: 900 }, uFire: { value: 1 }, uUnder: { value: 0 }, uTime: { value: 0 } },
  // kind: 0..5 = belongs to that place; 10 = root lamp (seen underground); 20 = drifting spark
  vertexShader: `attribute vec3 tint; attribute vec3 info; uniform float uTime, uGrow, uPx, uFire, uUnder, uP[${MAXP}]; varying vec3 vC; varying float vA;
    void main(){ vec3 p = position; float a = 1.; if (info.x < 9.) { int i = int(info.x + .5); float g = 0.; for (int j = 0; j < ${MAXP}; j++) if (j == i) g = uP[j]; a = smoothstep(.62, 1., g) * (.8 + .2 * sin(uTime * 3. + info.z * 40.)) * (1. - uUnder); }
      else if (info.x < 15.) a = smoothstep(info.z, info.z + .1, uGrow * 1.12) * uUnder * .9; else { float u = uTime * (.25 + info.z * .3) + info.z * 100.; p += vec3(sin(u * 1.3), sin(u * .9 + 2.) * .6 + mod(u * .35, 3.) , cos(u)) * .9; a = uFire * (1. - uUnder) * (.35 + .65 * pow(.5 + .5 * sin(uTime * (1.2 + info.z * 2.) + info.z * 70.), 3.)); }
      vec4 mv = viewMatrix * vec4(p, 1.); gl_Position = projectionMatrix * mv; gl_PointSize = min(info.y * uPx / -mv.z, 160.); vC = tint; vA = a; }`,
  fragmentShader: `varying vec3 vC; varying float vA; void main(){ float r = length(gl_PointCoord - .5) * 2.; float g = pow(max(1. - r, 0.), 2.6); gl_FragColor = vec4(vC * g * vA, 1.); }` });
const threadMat = () => new ShaderMaterial({ transparent: true, depthWrite: false, blending: AdditiveBlending, side: DoubleSide, uniforms: { uP: { value: new Array(MAXP).fill(1) }, uTime: { value: 0 }, uUnder: { value: 0 }, uPull: { value: 1 } },
  vertexShader: `attribute float along, side, place; uniform float uP[${MAXP}]; varying float vA, vS, vG; void main(){ int i = int(place + .5); vG = 1.; for (int j = 0; j < ${MAXP}; j++) if (j == i) vG = uP[j]; vA = along; vS = side; gl_Position = projectionMatrix * viewMatrix * vec4(position, 1.); }`,
  fragmentShader: `uniform float uTime, uUnder, uPull; varying float vA, vS, vG; void main(){ float on = smoothstep(vA, vA + .06, uPull * 1.06) * vG, core = pow(1. - abs(vS), 1.6), p = pow(.5 + .5 * sin((vA * 9. - uTime * .55) * 6.2832), 14.); gl_FragColor = vec4(vec3(1., .62, .22) * core * on * (.42 + p * .9) * (1. - uUnder), 1.); }` });

/* ---- shapes ---- */
const geom = (o, idx) => { const g = new BufferGeometry(); for (const k in o) g.setAttribute(k, new BufferAttribute(new Float32Array(o[k][0]), o[k][1])); if (idx) g.setIndex(idx); return g; };
function tubes(list) {
  const pos = [], nor = [], mid = [], t = [], tint = [], wrap = [], idx = [], a = new Vector3(), b = new Vector3(), T = new Vector3(), N = new Vector3(), B = new Vector3(), up = new Vector3(), bark = rgb("#94785a"), root = rgb("#a07c55");
  for (const s of list) { const pts = s.pts, m = pts.length, sides = s.trunk ? 30 : s.r0 > .2 ? 14 : 7, base = pos.length / 3; up.set(.13, .21, .97);
    for (let i = 0; i < m; i++) { a.fromArray(pts[Math.max(0, i - 1)]); b.fromArray(pts[Math.min(m - 1, i + 1)]); T.subVectors(b, a).normalize(); N.crossVectors(T, up).normalize(); B.crossVectors(T, N).normalize(); up.copy(B).negate();
      const f = i / (m - 1), y = pts[i][1], tt = s.t0 + (s.t1 - s.t0) * f; let r = s.r0 + (s.r1 - s.r0) * f; if (s.trunk) r = .47 + .95 * Math.exp(-Math.max(0, y) * 2);
      for (let j = 0; j <= sides; j++) { const q = j / sides * Math.PI * 2, x = Math.cos(q), z = Math.sin(q), rr = s.trunk ? r * (1 + .16 * Math.sin(q * 5 + .6) * Math.exp(-Math.max(0, y) * .8)) : r, n = [N.x * x + B.x * z, N.y * x + B.y * z, N.z * x + B.z * z];
        pos.push(pts[i][0] + n[0] * rr, pts[i][1] + n[1] * rr, pts[i][2] + n[2] * rr); nor.push(...n); mid.push(...pts[i]); t.push(tt); tint.push(...(s.root ? root : bark)); wrap.push(j / sides * (s.trunk ? 2 : 1), f * m * .4);
        if (i < m - 1 && j < sides) { const k = base + i * (sides + 1) + j; idx.push(k, k + 1, k + sides + 1, k + 1, k + sides + 2, k + sides + 1); } } } }
  return geom({ position: [pos, 3], normal: [nor, 3], mid: [mid, 3], t: [t, 1], tint: [tint, 3], wrap: [wrap, 2] }, idx);
}
function oakLeaf() {
  const s = new Shape(), R = [[.05, .08], [.15, .2], [.1, .3], [.25, .42], [.16, .54], [.27, .68], [.16, .8], [.13, .94], [0, 1]]; s.moveTo(0, -.12); s.lineTo(.02, 0);
  for (let i = 0; i < R.length - 1; i++) s.quadraticCurveTo(R[i][0], R[i][1], (R[i][0] + R[i + 1][0]) / 2, (R[i][1] + R[i + 1][1]) / 2); s.lineTo(0, 1);
  for (let i = R.length - 2; i >= 0; i--) s.quadraticCurveTo(-R[i][0], R[i][1], -(R[i][0] + (R[i - 1] || R[i])[0]) / 2, (R[i][1] + (R[i - 1] || R[i])[1]) / 2); s.lineTo(-.02, 0); s.closePath(); return new ShapeGeometry(s, 1);
}
const picture = async (f, bitmap) => { const i = new Image(); i.src = new URL(f, HERE); await i.decode(); return i; };

export async function make(canvas, landName) {
  const L = LANDS[landName], gl = new WebGLRenderer({ canvas, antialias: true, powerPreference: "high-performance" }), small = Math.min(innerWidth, innerHeight) < 700;
  let ratio = Math.min(devicePixelRatio || 1, small ? 1.5 : 1.75); gl.setPixelRatio(ratio); gl.setClearColor(0x0d1218, 1);
  const [print, light, high] = await Promise.all([`land/${landName}.webp`, `land/${landName}-light.webp`, `land/${landName}-h.png`].map(f => picture(f)));
  // heights: metres * 20 + 4000, packed in red (high) and green (low)
  const c = document.createElement("canvas"); c.width = L.gw; c.height = L.gh; const x2 = c.getContext("2d", { willReadFrequently: true, colorSpace: "srgb" }); x2.drawImage(high, 0, 0); const px = x2.getImageData(0, 0, L.gw, L.gh).data, H = new Float32Array(L.gw * L.gh);
  for (let i = 0; i < H.length; i++) { const m = ((px[i * 4] << 8 | px[i * 4 + 1]) - 4000) / 20; H[i] = m <= 0 ? -.03 : m / 1000 * L.relief; }
  const hAt = (x, z) => { const u = Math.max(0, Math.min(L.gw - 1.001, (x / L.w + .5) * L.gw - .5)), v = Math.max(0, Math.min(L.gh - 1.001, (z / L.d + .5) * L.gh - .5)), i = u | 0, j = v | 0, a = u - i, b = v - j, k = j * L.gw + i; return (H[k] * (1 - a) + H[k + 1] * a) * (1 - b) + (H[k + L.gw] * (1 - a) + H[k + L.gw + 1] * a) * b; };
  const tex = (im, w) => { const t = new Texture(im); t.generateMipmaps = true; t.minFilter = LinearMipmapLinearFilter; t.magFilter = LinearFilter; t.anisotropy = Math.min(8, gl.capabilities.getMaxAnisotropy()); t.flipY = false; t.needsUpdate = true; return t; };

  const scene = new Scene(), cam = new PerspectiveCamera(38, 1, .1, 400), sun = new Vector3(-.70, .21, -.68).normalize();
  const shared = { uTime: { value: 0 }, uUnder: { value: 0 }, uDay: { value: 0 }, uSun: { value: sun } };
  const M = { sky: skyMat(), land: landMat(), wood: woodMat(), leaf: leafMat(), mini: miniMat(), lamp: lampMat(), thread: threadMat() }; for (const k in M) Object.assign(M[k].uniforms, shared);
  M.land.uniforms.map.value = tex(print); M.land.uniforms.light.value = tex(light);
  const sky = new Mesh(new SphereGeometry(180, 40, 24), M.sky); sky.frustumCulled = false; sky.renderOrder = -1; scene.add(sky);
  { const p = [], uv = [], ix = []; for (let j = 0; j < L.gh; j++) for (let i = 0; i < L.gw; i++) { p.push(((i + .5) / L.gw - .5) * L.w, H[j * L.gw + i], ((j + .5) / L.gh - .5) * L.d); uv.push((i + .5) / L.gw, (j + .5) / L.gh); if (i < L.gw - 1 && j < L.gh - 1) { const k = j * L.gw + i; ix.push(k, k + L.gw, k + 1, k + 1, k + L.gw, k + L.gw + 1); } }
    const land = new Mesh(geom({ position: [p, 3], uv: [uv, 2] }, ix), M.land); land.frustumCulled = false; scene.add(land); }
  const oakAt = spot(L, L.oak), oakY = hAt(...oakAt) - .02, stops = L.stops.map(s => ({ ...s, xz: spot(L, s.at) }));
  M.leaf.uniforms.uHeart.value.set(oakAt[0], oakY + 5, oakAt[1]); const G = new Matrix4().makeTranslation(oakAt[0], oakY, oakAt[1]);
  M.land.uniforms.uSpan.value = Math.hypot(L.w, L.d) * .62; const from = spot(L, L.start); M.land.uniforms.uFrom.value.set(...from);
  const mm = minis(stops, hAt), town = new Mesh(geom({ position: [mm.pos, 3], normal: [mm.nor, 3], tint: [mm.col, 3], foot: [mm.foot, 1], when: [mm.when, 1] }, mm.idx), M.mini); town.frustumCulled = false; scene.add(town);
  /* golden root-threads across the land, from each home place to the foot of the oak */
  const lane = (A, B, place, bend, w0, w1, lift) => { const n = 90, P = [], al = [], si = [], pl = [], ix = [], dx = B[0] - A[0], dz = B[1] - A[1], l = Math.hypot(dx, dz) || 1, nx = -dz / l, nz = dx / l;
    for (let i = 0; i <= n; i++) { const f = i / n, off = Math.sin(f * Math.PI) * bend * l + Math.sin(f * 17 + place * 2) * .16 * Math.sin(f * Math.PI), x = A[0] + dx * f + nx * off, z = A[1] + dz * f + nz * off, w = w0 + (w1 - w0) * f; for (const s of [-1, 1]) { const X = x + nx * w * s, Z = z + nz * w * s; P.push(X, Math.max(hAt(X, Z), hAt(x, z)) + lift, Z); al.push(f); si.push(s); pl.push(place); } if (i < n) { const k = i * 2; ix.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } }
    return { P, al, si, pl, ix }; };
  { const P = [], al = [], si = [], pl = [], ix = []; stops.forEach((s, i) => { const r = lane(s.xz, oakAt, i, (i % 2 ? -.13 : .13), .09, .2, .05), b = P.length / 3; P.push(...r.P); al.push(...r.al); si.push(...r.si); pl.push(...r.pl); ix.push(...r.ix.map(k => k + b)); });
    const th = new Mesh(geom({ position: [P, 3], along: [al, 1], side: [si, 1], place: [pl, 1] }, ix), M.thread); th.frustumCulled = false; th.renderOrder = 3; scene.add(th); }
  /* sparks over the fields */
  const rnd = (i, k) => { const x = Math.sin(i * 127.1 + k * 311.7) * 43758.5453; return x - Math.floor(x); };
  const points = (p, col, info) => { const o = new Points(geom({ position: [p, 3], tint: [col, 3], info: [info, 3] }), M.lamp); o.frustumCulled = false; o.renderOrder = 4; return o; };
  { const p = [], q = [], f = []; mm.lamps.forEach((a, i) => { p.push(...a.p); q.push(1, .60, .22); f.push(a.place, a.s, rnd(i, 1)); });
    for (let i = 0; i < (small ? 120 : 260); i++) { const c0 = i % 3 ? oakAt : stops[i % stops.length].xz, R = i % 3 ? 11 : 3.2, a = rnd(i, 1) * 6.28, r = Math.sqrt(rnd(i, 2)) * R, x = c0[0] + Math.cos(a) * r, z = c0[1] + Math.sin(a) * r; p.push(x, hAt(x, z) + .3 + rnd(i, 3) * (i % 3 ? 6 : 1.4), z); q.push(1, .66, .26); f.push(20, .10 + rnd(i, 4) * .10, rnd(i, 5)); } scene.add(points(p, q, f)); }

  let parts = [], beam = null;
  const q1 = new Quaternion(), q2 = new Quaternion(), MM = new Matrix4(), v = new Vector3(), sc = new Vector3(), YY = new Vector3(0, 1, 0), ax = new Vector3(), col = {}; for (const k in LEAF) col[k] = rgb(LEAF[k]);
  function build(lay) {
    parts.forEach(p => { scene.remove(p); p.geometry.dispose(); }); parts = []; arc(null);
    const trunk = new Mesh(tubes(lay.tubes), M.wood); parts.push(trunk);
    const crown = lay.nodes.filter(n => n.kind === "leaf").length, full = crown > 260 ? 14 : crown > 180 ? 18 : 24, list = []; lay.nodes.forEach((n, i) => { const m = n.kind === "leaf" ? full : n.kind === "spouse" ? 4 : 0; for (let k = 0; k < m; k++) list.push([n, i, k, m]); });
    const g = oakLeaf(), im = new InstancedMesh(g, M.leaf, Math.max(1, list.length)), t = new Float32Array(list.length), who = new Float32Array(list.length), tint = new Float32Array(list.length * 3);
    list.forEach(([n, i, k, m], j) => { const a = k / m * Math.PI * 2 + rnd(i, 1) * 6, el = (rnd(i, k + 2) - .35) * 1.5, s = (m === 4 ? .40 : crown > 260 ? .56 : .60) * (.82 + rnd(i, k + 20) * .36); ax.set(Math.cos(a) * Math.cos(el), Math.sin(el), Math.sin(a) * Math.cos(el)); q1.setFromUnitVectors(YY, ax); q2.setFromAxisAngle(YY, rnd(i, k + 40) * 6); q1.multiply(q2);
      MM.compose(v.set(n.p[0] + ax.x * (.05 + (k % 3) * .13), n.p[1] + ax.y * (.05 + (k % 3) * .13), n.p[2] + ax.z * (.05 + (k % 3) * .13)), q1, sc.set(s, s, s)); im.setMatrixAt(j, MM); t[j] = n.t * .95; who[j] = i; const c0 = col[n.lv || "none"], f = .86 + rnd(i, k + 60) * .28; tint.set(c0.map(x => x * f), j * 3); });
    g.setAttribute("t", new InstancedBufferAttribute(t, 1)); g.setAttribute("who", new InstancedBufferAttribute(who, 1)); g.setAttribute("tint", new InstancedBufferAttribute(tint, 3)); parts.push(im);
    const sp = new SphereGeometry(1, 18, 12), P = [], N = [], mid = [], tt = [], ti = [], wr = [], ix = [], lp = [], lc = [], lf = [];
    lay.nodes.forEach((n, i) => { if (n.kind !== "root" && n.kind !== "focus") return; const c0 = n.kind === "focus" ? rgb("#e0b04a") : col[n.lv || "none"], r = n.kind === "focus" ? .3 : n.gen < 3 ? .29 : n.gen < 5 ? .235 : .19, b = P.length / 3, A = sp.attributes.position;
      for (let k = 0; k < A.count; k++) { const x = A.getX(k), y = A.getY(k), z = A.getZ(k); P.push(n.p[0] + x * r, n.p[1] + y * r, n.p[2] + z * r * (n.kind === "focus" ? .45 : 1)); N.push(x, y, z); mid.push(...n.p); tt.push(n.t); ti.push(...c0); wr.push(.5, 0); } for (const k of sp.index.array) ix.push(b + k);
      if (n.kind === "root") { v.fromArray(n.p).applyMatrix4(G); lp.push(v.x, v.y, v.z); lc.push(...c0.map(x => x * .8 + .12)); lf.push(10, r * 9, n.t); } });
    parts.push(new Mesh(geom({ position: [P, 3], normal: [N, 3], mid: [mid, 3], t: [tt, 1], tint: [ti, 3], wrap: [wr, 2] }, ix), M.wood));
    parts.forEach(p => { p.applyMatrix4(G); p.updateMatrixWorld(); p.frustumCulled = false; }); if (lp.length) parts.push(points(lp, lc, lf)); scene.add(...parts);
  }
  /* a thread of light from a person on the oak down to the place where they were born */
  function arc(p, geo) {
    if (beam) { scene.remove(beam); beam.geometry.dispose(); beam = null; } M.land.uniforms.uPl.value[MAXP].w = 0; if (!p || !geo || !inside(L, geo)) return null;
    const A = new Vector3(...p).applyMatrix4(G), [x, z] = spot(L, geo), B = new Vector3(x, hAt(x, z) + .05, z), d = A.distanceTo(B), C = A.clone().lerp(B, .5); C.y = Math.max(A.y, B.y) + d * .12; const P = [], al = [], si = [], pl = [], ix = [], n = 60;
    for (let i = 0; i <= n; i++) { const f = i / n, u = 1 - f, q = A.clone().multiplyScalar(u * u).addScaledVector(C, 2 * u * f).addScaledVector(B, f * f); for (const s of [-1, 1]) { P.push(q.x + s * .07, q.y + s * .03, q.z + s * .05); al.push(f); si.push(s); pl.push(MAXP + 3); } if (i < n) { const k = i * 2; ix.push(k, k + 1, k + 2, k + 1, k + 3, k + 2); } }
    beam = new Mesh(geom({ position: [P, 3], along: [al, 1], side: [si, 1], place: [pl, 1] }, ix), M.thread); beam.frustumCulled = false; beam.renderOrder = 5; scene.add(beam); M.land.uniforms.uPl.value[MAXP].set(x, z, 1.1, 1.3); return [x, B.y, z];
  }
  let slow = 0, size = [1, 1];
  return {
    kind: "3d", L, stops, oak: [oakAt[0], oakY, oakAt[1]], from, hAt, build, arc, onReady() {},
    size(w, h) { size = [w, h]; gl.setSize(w, h, false); cam.aspect = w / h; M.lamp.uniforms.uPx.value = h * ratio * 1.45; },
    /* s: { time, grow, pick, under, day, rise, places:[0..1], pull, fov, pos:[x,y,z], look:[x,y,z], fog, roll } */
    draw(s) {
      shared.uTime.value = s.time; shared.uUnder.value = s.under || 0; shared.uDay.value = s.day || 0; const U = M.land.uniforms; U.uRise.value = s.rise ?? 1;
      for (const k of ["land", "wood", "leaf", "mini"]) M[k].uniforms.uFog.value = s.fog; for (const k of ["wood", "leaf", "lamp"]) M[k].uniforms.uGrow.value = s.grow; M.leaf.uniforms.uPick.value = s.pick; const pv = Array.from({ length: MAXP }, (_, i) => s.places ? s.places[i] ?? 1 : 1); for (const k of ["mini", "lamp", "thread"]) M[k].uniforms.uP.value = pv; M.thread.uniforms.uPull.value = s.pull ?? 1; M.lamp.uniforms.uFire.value = s.fire ?? 1;
      stops.forEach((p, i) => U.uPl.value[i].set(p.xz[0], p.xz[1], 1.7 * (p.scale || 1), .85 * Math.min(1, pv[i] * 1.6)));
      cam.fov = s.fov || 38; if (s.shift) cam.setViewOffset(size[0], size[1], -s.shift * size[0], 0, size[0], size[1]); else cam.clearViewOffset(); cam.updateProjectionMatrix(); cam.position.fromArray(s.pos); cam.up.set(Math.sin(s.roll || 0), Math.cos(s.roll || 0), 0); cam.lookAt(...s.look); cam.updateMatrixWorld(); sky.position.copy(cam.position); sky.updateMatrixWorld(); gl.render(scene, cam);
    },
    /* if frames are slow, draw fewer pixels rather than drop the picture */
    pace(ms) { slow = slow * .92 + ms * .08; if (slow > 42 && ratio > .7) { ratio = Math.max(.7, ratio * .8); gl.setPixelRatio(ratio); slow = 24; return true; } return false; },
    project(p, w, h, world) { v.fromArray(p); if (!world) v.applyMatrix4(G); v.project(cam); return [(v.x + 1) / 2 * w, (1 - v.y) / 2 * h, v.z]; },
    shape() { gl.setPixelRatio(ratio); },
    dispose() { gl.dispose(); gl.forceContextLoss(); },
  };
}
