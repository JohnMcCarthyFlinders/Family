/* The camera's eye: focus, glow, sunbeams and film colour, laid over the finished 3D picture.
   Every material in world.js writes its distance from the camera into alpha (the sky writes 1000), which is
   all this needs to know what is near, what is far, and where the sun can shine through the leaves. */
import { WebGLRenderTarget, HalfFloatType, Scene, OrthographicCamera, BufferGeometry, BufferAttribute, Mesh, ShaderMaterial, CustomBlending, AddEquation, OneFactor, Vector2, Vector3, LinearFilter } from "./lib/three.min.js";
const VS = `varying vec2 u; void main(){ u = position.xy * .5 + .5; gl_Position = vec4(position.xy, 0., 1.); }`;
export function makePost(gl, small) {
  if (!gl.extensions.has("EXT_color_buffer_float") && !gl.extensions.has("EXT_color_buffer_half_float")) return null;
  const rt = samples => new WebGLRenderTarget(4, 4, { type: HalfFloatType, minFilter: LinearFilter, magFilter: LinearFilter, samples, depthBuffer: samples !== undefined, generateMipmaps: false });
  const A = rt(small ? 2 : 4), mips = [rt(), rt(), rt(), rt(), rt()], soft = [rt(), rt(), rt()], beam = rt();
  const scene = new Scene(), cam = new OrthographicCamera(-1, 1, 1, -1, 0, 1), g = new BufferGeometry(); g.setAttribute("position", new BufferAttribute(new Float32Array([-1, -1, 0, 3, -1, 0, -1, 3, 0]), 3));
  const quad = new Mesh(g); quad.frustumCulled = false; scene.add(quad);
  const mat = (fs, uniforms, more = {}) => new ShaderMaterial({ vertexShader: VS, fragmentShader: `varying vec2 u; ${fs}`, uniforms, depthTest: false, depthWrite: false, ...more });
  const down = mat(`uniform sampler2D t; uniform vec2 px; uniform float cut; void main(){ vec3 c = vec3(0.); for (int i = 0; i < 4; i++) { vec3 s = min(texture2D(t, u + px * vec2(i < 2 ? -1. : 1., (i == 0 || i == 2) ? -1. : 1.)).rgb, vec3(5.)); float l = max(s.r, max(s.g, s.b)); c += cut > 0. ? s * smoothstep(cut, cut + .5, l) : s; } gl_FragColor = vec4(c * .25, 1.); }`, { t: { value: null }, px: { value: new Vector2() }, cut: { value: 0 } });
  const TENT = `vec3 tent(sampler2D t, vec2 u, vec2 p){ vec3 c = texture2D(t, u).rgb * 4.; c += (texture2D(t, u + vec2(p.x, 0.)).rgb + texture2D(t, u - vec2(p.x, 0.)).rgb + texture2D(t, u + vec2(0., p.y)).rgb + texture2D(t, u - vec2(0., p.y)).rgb) * 2.; c += texture2D(t, u + p).rgb + texture2D(t, u - p).rgb + texture2D(t, u + vec2(p.x, -p.y)).rgb + texture2D(t, u + vec2(-p.x, p.y)).rgb; return c / 16.; }`;
  const up = mat(`uniform sampler2D t; uniform vec2 px; uniform float k; ${TENT} void main(){ gl_FragColor = vec4(tent(t, u, px) * k, 1.); }`, { t: { value: null }, px: { value: new Vector2() }, k: { value: 1 } }, { blending: CustomBlending, blendEquation: AddEquation, blendSrc: OneFactor, blendDst: OneFactor });
  const blur = mat(`uniform sampler2D t; uniform vec2 px; void main(){ vec3 c = texture2D(t, u).rgb * .227; c += (texture2D(t, u + px * 1.38).rgb + texture2D(t, u - px * 1.38).rgb) * .316; c += (texture2D(t, u + px * 3.23).rgb + texture2D(t, u - px * 3.23).rgb) * .0703; gl_FragColor = vec4(c, 1.); }`, { t: { value: null }, px: { value: new Vector2() } });
  const rays = mat(`uniform sampler2D t; uniform vec2 sun; uniform float asp, seed; void main(){ vec2 d = (sun - u) * .92 / 30.; vec2 p = u + d * fract(52.98 * fract(dot(gl_FragCoord.xy, vec2(.0671, .00583))) + seed); float s = 0., w = 1.; for (int i = 0; i < 30; i++) { vec2 q = clamp(p, .001, .999); vec2 e = (q - sun) * vec2(asp, 1.); s += step(300., texture2D(t, q).a) * exp(-dot(e, e) * 9.) * w; w *= .965; p += d; } gl_FragColor = vec4(vec3(s / 19.), 1.); }`, { t: { value: null }, sun: { value: new Vector2() }, asp: { value: 1 }, seed: { value: 0 } });
  const last = mat(`uniform sampler2D t, s1, s2, bl, ry; uniform float focus, ap, ray, time, film, asp; uniform vec2 px; ${TENT}
    float hs(vec2 p){ return fract(sin(dot(p, vec2(12.9898, 78.233))) * 43758.5453); }
    void main(){ vec4 a = texture2D(t, u); float d = a.a, c = clamp(ap * abs(d - focus) / max(d, .01), 0., 1.); vec2 o = (u - .5) * film * .0022;
      vec3 v = vec3(texture2D(t, u - o).r, a.g, texture2D(t, u + o).b), m = texture2D(s1, u).rgb, w = tent(s2, u, px * 4.);
      v = mix(v, m, smoothstep(.06, .34, c)); v = mix(v, w, smoothstep(.34, .95, c));
      v += tent(bl, u, px * 2.) * .27; v += texture2D(ry, u).rgb * vec3(1., .60, .28) * ray;
      vec3 hi = 1. - .32 * exp(-(v - .68) / .32); v = mix(v, hi, step(.68, v));                      // roll the highlights off, as film does
      float l = dot(v, vec3(.3, .55, .15)); v = mix(vec3(l), v, 1.08); v += vec3(-.010, .002, .018) * (1. - smoothstep(0., .42, l)); v = mix(v, v * v * (3. - 2. * v), .22);
      v += (hs(gl_FragCoord.xy + fract(time) * 91.) - .5) * (.016 + film * .012); gl_FragColor = vec4(v, 1.); }`,
    { t: { value: null }, s1: { value: null }, s2: { value: null }, bl: { value: null }, ry: { value: null }, focus: { value: 20 }, ap: { value: .3 }, ray: { value: 0 }, time: { value: 0 }, film: { value: 0 }, asp: { value: 1 }, px: { value: new Vector2() } });
  const run = (m, target, clear = true) => { quad.material = m; gl.setRenderTarget(target); const a = gl.autoClear; gl.autoClear = clear; gl.render(scene, cam); gl.autoClear = a; };
  let W = 0, H = 0; const v = new Vector3();
  return {
    size(w, h) { W = Math.max(8, Math.round(w)); H = Math.max(8, Math.round(h)); A.setSize(W, H); mips.forEach((m, i) => m.setSize(Math.max(2, W >> (i + 1)), Math.max(2, H >> (i + 1)))); soft[0].setSize(W >> 1, H >> 1); soft[1].setSize(W >> 2, H >> 2); soft[2].setSize(W >> 2, H >> 2); beam.setSize(W >> 2, H >> 2); },
    draw(world, camera, sun, s) {
      gl.setRenderTarget(A); gl.render(world, camera);
      let src = A, w = W, h = H; mips.forEach((m, i) => { down.uniforms.t.value = src.texture; down.uniforms.px.value.set(.5 / w, .5 / h); down.uniforms.cut.value = i ? 0 : .98; run(down, m); src = m; w = m.width; h = m.height; });
      for (let i = mips.length - 1; i > 0; i--) { up.uniforms.t.value = mips[i].texture; up.uniforms.px.value.set(1 / mips[i].width, 1 / mips[i].height); run(up, mips[i - 1], false); }
      down.uniforms.cut.value = 0; down.uniforms.t.value = A.texture; down.uniforms.px.value.set(.5 / W, .5 / H); run(down, soft[0]); down.uniforms.t.value = soft[0].texture; down.uniforms.px.value.set(1 / W, 1 / H); run(down, soft[1]);
      blur.uniforms.t.value = soft[1].texture; blur.uniforms.px.value.set(1.5 / soft[1].width, 0); run(blur, soft[2]); blur.uniforms.t.value = soft[2].texture; blur.uniforms.px.value.set(0, 1.5 / soft[1].height); run(blur, soft[1]);
      v.copy(camera.position).addScaledVector(sun, 150).project(camera); const x = v.x * .5 + .5, y = v.y * .5 + .5, on = v.z < 1 && !s.under ? Math.max(0, 1 - Math.max(0, Math.abs(x - .5) - .5, Math.abs(y - .5) - .5) * 2.2) * (1 - (s.day || 0)) : 0;
      if (on > .01) { rays.uniforms.t.value = A.texture; rays.uniforms.sun.value.set(x, y); rays.uniforms.asp.value = W / H; run(rays, beam); }
      const U = last.uniforms; U.t.value = A.texture; U.s1.value = soft[0].texture; U.s2.value = soft[1].texture; U.bl.value = mips[0].texture; U.ry.value = beam.texture; U.ray.value = on * .24; U.focus.value = s.focus || 20; U.ap.value = s.ap ?? .25; U.time.value = s.time; U.film.value = s.film || 0; U.px.value.set(1 / W, 1 / H); run(last, null);
    },
    dispose() { [A, beam, ...mips, ...soft].forEach(r => r.dispose()); },
  };
}
