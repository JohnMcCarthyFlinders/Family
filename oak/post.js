/* The camera's eye, laid over the finished 3D picture, which arrives in linear light with a high range:
   contact shadow, focus with round highlights, glow, sunbeams, then the film's own colour and grain.
   Every material in shade.js writes its distance from the camera into alpha (the sky writes 1000), which is all this
   needs to know what is near, what is far, and where the sun can shine through the leaves. */
import { WebGLRenderTarget, HalfFloatType, Scene, OrthographicCamera, BufferGeometry, BufferAttribute, Mesh, ShaderMaterial, CustomBlending, AddEquation, OneFactor, Matrix4, Vector2, Vector3, LinearFilter } from "./lib/three.min.js";
const VS = `varying vec2 u; void main(){ u = position.xy * .5 + .5; gl_Position = vec4(position.xy, 0., 1.); }`;
export function makePost(gl, small) {
  if (!gl.extensions.has("EXT_color_buffer_float") && !gl.extensions.has("EXT_color_buffer_half_float")) return null;
  const rt = samples => new WebGLRenderTarget(4, 4, { type: HalfFloatType, minFilter: LinearFilter, magFilter: LinearFilter, samples, depthBuffer: samples !== undefined, generateMipmaps: false });
  const A = rt(small ? 2 : 4), F = rt(), occ = rt(), half = rt(), disc = rt(), mips = [rt(), rt(), rt(), rt(), rt(), rt()], beam = rt();
  const scene = new Scene(), cam = new OrthographicCamera(-1, 1, 1, -1, 0, 1), g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
  const quad = new Mesh(g); quad.frustumCulled = false; scene.add(quad);
  const tex = () => ({ value: null }), v2 = () => ({ value: new Vector2() }), num = x => ({ value: x });
  const mat = (fs, uniforms, more = {}) => new ShaderMaterial({ vertexShader: VS, fragmentShader: `precision highp float; varying vec2 u; float hs(vec2 p){ vec3 q = fract(vec3(p.xyx) * .1031); q += dot(q, q.yzx + 33.33); return fract((q.x + q.y) * q.z); } ${fs}`, uniforms, depthTest: false, depthWrite: false, ...more });
  /* contact shadow: how much of the sky each point can see past its near neighbours */
  const ao = mat(`uniform sampler2D t; uniform mat4 ip; uniform float k; uniform vec2 px; vec3 at(vec2 q){ float d = texture2D(t, q).a; vec4 r = ip * vec4(q * 2. - 1., 1., 1.); return normalize(r.xyz / r.w) * d; }
    void main(){ vec3 p = at(u); float d = length(p); if (d > 60.) { gl_FragColor = vec4(1., d, 0., 1.); return; }
      vec3 l = p - at(u - vec2(px.x, 0.)), r = at(u + vec2(px.x, 0.)) - p, b = p - at(u - vec2(0., px.y)), a = at(u + vec2(0., px.y)) - p, dx = abs(l.z) < abs(r.z) ? l : r, dy = abs(b.z) < abs(a.z) ? b : a, n = normalize(cross(dx, dy) + 1e-9);
      float R = .16 + d * .022, s = 0., th = hs(gl_FragCoord.xy) * 6.283, rad = min(R * k / d, .16); for (int i = 0; i < 11; i++) { float f = (float(i) + .5) / 11.; th += 2.39996; vec2 o = vec2(cos(th), sin(th)) * rad * f; o.x *= px.x / px.y; vec3 v = at(u + o) - p; float vv = dot(v, v); s += max(0., dot(v, n) - .004 * d) / (vv + .02 * R) * sqrt(R) * step(vv, R * R * 5.); }
      gl_FragColor = vec4(clamp(1. - s * .20, .12, 1.), d, 0., 1.); }`, { t: tex(), ip: { value: new Matrix4() }, k: num(1), px: v2() });
  const join = mat(`uniform sampler2D t, o; uniform vec2 px; uniform float on; void main(){ vec4 a = texture2D(t, u); float s = 1.; if (on > 0.) { float w = .0001; s = 0.; for (int i = 0; i < 9; i++) { vec2 q = vec2(float(i % 3) - 1., float(i / 3) - 1.); vec2 r = texture2D(o, u + q * px * 1.3).rg; float k = 1. / (.02 + abs(r.g - a.a) / a.a); s += r.r * k; w += k; } s /= w; s = mix(1., pow(s, 1.25), on * exp(-a.a / 55.)); } if (!(a.r + a.g + a.b < 1e5)) a.rgb = vec3(.02); gl_FragColor = vec4(a.rgb * mix(vec3(s), vec3(1.), .12 * (1. - s) * vec3(1.2, .9, .8)), a.a); }`, { t: tex(), o: tex(), px: v2(), on: num(1) });
  const down = mat(`uniform sampler2D t; uniform vec2 px; uniform float cut; void main(){ vec3 c = vec3(0.); float w = 0.; for (int i = 0; i < 4; i++) { vec3 s = min(texture2D(t, u + px * vec2(i < 2 ? -1. : 1., (i == 0 || i == 2) ? -1. : 1.)).rgb, vec3(14.)); float l = max(s.r, max(s.g, s.b)), k = cut > 0. ? 1. / (1. + l) : 1.; if (cut > 0.) s *= max(0., l - cut) / max(l, .001); c += s * k; w += k; } gl_FragColor = vec4(c / w, 1.); }`, { t: tex(), px: v2(), cut: num(0) });
  const TENT = `vec3 tent(sampler2D t, vec2 u, vec2 p){ vec3 c = texture2D(t, u).rgb * 4.; c += (texture2D(t, u + vec2(p.x, 0.)).rgb + texture2D(t, u - vec2(p.x, 0.)).rgb + texture2D(t, u + vec2(0., p.y)).rgb + texture2D(t, u - vec2(0., p.y)).rgb) * 2.; c += texture2D(t, u + p).rgb + texture2D(t, u - p).rgb + texture2D(t, u + vec2(p.x, -p.y)).rgb + texture2D(t, u + vec2(-p.x, p.y)).rgb; return c / 16.; }`;
  const up = mat(`uniform sampler2D t; uniform vec2 px; ${TENT} void main(){ gl_FragColor = vec4(tent(t, u, px) * .92, 1.); }`, { t: tex(), px: v2() }, { blending: CustomBlending, blendEquation: AddEquation, blendSrc: OneFactor, blendDst: OneFactor });
  /* focus: half size, each point gathers a disc as wide as it is out of focus */
  const COC = `uniform float focus, ap; float coc(float d){ return clamp(ap * abs(d - focus) / max(d, .01) - .02, 0., 1.); }`;
  const shrink = mat(`uniform sampler2D t; uniform vec2 px; void main(){ vec3 c = vec3(0.); float d = texture2D(t, u).a; for (int i = 0; i < 4; i++) c += min(texture2D(t, u + px * vec2(i < 2 ? -.5 : .5, (i == 0 || i == 2) ? -.5 : .5)).rgb, vec3(9.)); gl_FragColor = vec4(c * .25, d); }`, { t: tex(), px: v2() });
  const gather = mat(`uniform sampler2D t; uniform vec2 px; uniform float R; ${COC} void main(){ vec4 a = texture2D(t, u); float c0 = coc(a.a), w = 1., th = hs(gl_FragCoord.xy) * 6.283; vec3 s = a.rgb; for (int i = 0; i < 22; i++) { float f = sqrt((float(i) + .5) / 22.); th += 2.39996; vec4 q = texture2D(t, u + vec2(cos(th), sin(th)) * f * R * px); float c = q.a > a.a ? min(coc(q.a), c0 * 1.2) : coc(q.a), k = smoothstep(f - .12, f + .06, c) * (1. + min(dot(q.rgb, vec3(.3)), 3.) * .5); s += q.rgb * k; w += k; } gl_FragColor = vec4(s / w, max(c0, smoothstep(1., 9., w) * .5 * c0)); }`, { t: tex(), px: v2(), R: num(14), focus: num(20), ap: num(.3) });
  const rays = mat(`uniform sampler2D t; uniform vec2 sun; uniform float asp, seed; void main(){ vec2 d = (sun - u) * .94 / 26.; vec2 p = u + d * hs(gl_FragCoord.xy + seed); float s = 0., w = 1.; for (int i = 0; i < 26; i++) { vec2 q = clamp(p, .001, .999); vec2 e = (q - sun) * vec2(asp, 1.); s += step(300., texture2D(t, q).a) * exp(-dot(e, e) * 7.) * w; w *= .958; p += d; } gl_FragColor = vec4(vec3(s / 16.), 1.); }`, { t: tex(), sun: v2(), asp: num(1), seed: num(0) });
  const last = mat(`uniform sampler2D t, dc, bl, ry; uniform float ray, time, film, bk, asp; uniform vec2 px; ${COC} ${TENT}
    vec3 aces(vec3 x){ return clamp((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0., 1.); }
    void main(){ vec4 a = texture2D(t, u); vec2 e = u - .5, o = e * dot(e, e) * film * .010; vec3 v = vec3(texture2D(t, u - o).r, a.g, texture2D(t, u + o).b);
      if (bk > 0.) { vec4 d = texture2D(dc, u); v = mix(v, tent(dc, u, px), smoothstep(.03, .20, max(d.a, coc(a.a)))); }
      v += tent(bl, u, px * 2.) * .055; v += tent(ry, u, px * 4.) * vec3(1.35, .62, .24) * ray;
      v *= mix(1., 1. - .55 * smoothstep(.25, .95, length(e * vec2(min(asp, 1.7) * .78, 1.)) * 1.35), .35 + .45 * film);
      vec3 c = aces(v * .92); float l = dot(c, vec3(.27, .60, .13)); c = mix(vec3(l), c, 1.10); c = mix(c * vec3(.93, 1.0, 1.10), c * vec3(1.035, 1., .945), smoothstep(.03, .55, l));      // cool shadows, warm lights
      c = pow(max(c, 0.), vec3(1. / 2.2)); c = mix(c, c * c * (3. - 2. * c), .16); c += (hs(gl_FragCoord.xy + fract(time) * 913.) - .5) * (.014 + film * .016) * (1.2 - l); gl_FragColor = vec4(c, 1.); }`,
    { t: tex(), dc: tex(), bl: tex(), ry: tex(), focus: num(20), ap: num(.3), ray: num(0), time: num(0), film: num(0), bk: num(1), asp: num(1), px: v2() });
  const all = [ao, join, down, up, shrink, gather, rays, last], run = (m, target, clear = true) => { quad.material = m; gl.setRenderTarget(target); const a = gl.autoClear; gl.autoClear = clear; gl.render(scene, cam); gl.autoClear = a; };
  let W = 0, H = 0, CW = 1, CH = 1, Q = 1, full = true; const v = new Vector3();
  return {
    /* w and h are the canvas; q (0 to 1) is how much of that is really drawn. Changing q never touches the canvas, so nothing can flash. */
    size(w, h, q = Q) { CW = w; CH = h; Q = q; const a = Math.max(8, Math.round(w * q)), b = Math.max(8, Math.round(h * q)); if (a === W && b === H) return; W = a; H = b; A.setSize(W, H); F.setSize(W, H); for (const r of [occ, half, disc]) r.setSize(W >> 1, H >> 1); mips.forEach((m, i) => m.setSize(Math.max(2, W >> (i + 1)), Math.max(2, H >> (i + 1)))); beam.setSize(W >> 2, H >> 2); },
    /* the first thing a slow device gives up is contact shadow and round focus */
    plain() { full = false; },
    draw(world, camera, sun, s) {
      gl.setRenderTarget(A); gl.render(world, camera);
      if (full) { const U = ao.uniforms; U.t.value = A.texture; U.ip.value.copy(camera.projectionMatrixInverse); U.k.value = camera.projectionMatrix.elements[5] * .5; U.px.value.set(1 / occ.width, 1 / occ.height); run(ao, occ); }
      join.uniforms.t.value = A.texture; join.uniforms.o.value = occ.texture; join.uniforms.px.value.set(1 / occ.width, 1 / occ.height); join.uniforms.on.value = full ? 1 - (s.day || 0) : 0; run(join, F);
      let src = F, w = W, h = H; mips.forEach((m, i) => { down.uniforms.t.value = src.texture; down.uniforms.px.value.set(.5 / w, .5 / h); down.uniforms.cut.value = i ? 0 : .85; run(down, m); src = m; w = m.width; h = m.height; });
      for (let i = mips.length - 1; i > 0; i--) { up.uniforms.t.value = mips[i].texture; up.uniforms.px.value.set(1 / mips[i].width, 1 / mips[i].height); run(up, mips[i - 1], false); }
      const f = s.focus || 20, a = s.ap ?? .25; if (full) { shrink.uniforms.t.value = F.texture; shrink.uniforms.px.value.set(1 / W, 1 / H); run(shrink, half); const U = gather.uniforms; U.t.value = half.texture; U.px.value.set(1 / half.width, 1 / half.height); U.R.value = H / 95; U.focus.value = f; U.ap.value = a; run(gather, disc); }
      v.copy(camera.position).addScaledVector(sun, 150).project(camera); const x = v.x * .5 + .5, y = v.y * .5 + .5, on = v.z < 1 && !s.under ? Math.max(0, 1 - Math.max(0, Math.abs(x - .5) - .5, Math.abs(y - .5) - .5) * 2.2) * (1 - (s.day || 0)) : 0;
      if (on > .01) { rays.uniforms.t.value = A.texture; rays.uniforms.sun.value.set(x, y); rays.uniforms.asp.value = W / H; run(rays, beam); }
      const U = last.uniforms; U.t.value = F.texture; U.dc.value = disc.texture; U.bl.value = mips[0].texture; U.ry.value = beam.texture; U.ray.value = on * .30; U.focus.value = f; U.ap.value = a; U.bk.value = full ? 1 : 0; U.time.value = s.time; U.film.value = s.film || 0; U.asp.value = W / H; U.px.value.set(1 / W, 1 / H); run(last, null);
    },
    dispose() { [A, F, occ, half, disc, beam, ...mips].forEach(r => r.dispose()); all.forEach(m => m.dispose()); },
  };
}
