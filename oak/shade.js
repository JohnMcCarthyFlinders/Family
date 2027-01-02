/* Light, air and materials, shared by everything in world.js. All colours here are linear light; post.js turns the
   finished picture into film. Each material writes its distance from the camera into alpha (the sky writes 1000). */
export const GLSL = `
  precision highp float; precision highp sampler2DShadow;
  uniform float uTime, uUnder, uDay, uSil, uTone, uShK, uFog; uniform vec3 uSun, uDisc; uniform sampler2DShadow uShad; uniform mat4 uSh; uniform sampler2D uNoise;
  float h21(vec2 p){ p = fract(p * vec2(123.34, 456.21)); p += dot(p, p + 45.32); return fract(p.x * p.y); }
  float ns(vec2 p){ vec2 i = floor(p), f = fract(p); f = f * f * (3. - 2. * f); return mix(mix(h21(i), h21(i + vec2(1, 0)), f.x), mix(h21(i + vec2(0, 1)), h21(i + vec2(1, 1)), f.x), f.y); }
  float nt(vec2 p){ vec2 i = floor(p), f = p - i; return textureLod(uNoise, (i + f * f * (3. - 2. * f) + .5) / 256., 0.).r; }      // the same noise, looked up instead of worked out
  float fbm(vec2 p){ float a = .5, s = 0.; for (int i = 0; i < 5; i++) { s += a * nt(p); p = mat2(1.6, 1.2, -1.2, 1.6) * p + 7.; a *= .5; } return s; }
  vec3 L(vec3 c){ return pow(max(c, 0.), vec3(2.2)); }
  vec3 air(vec3 d){ float s = .5 + .5 * dot(normalize(d.xz + 1e-5), normalize(uDisc.xz)), h = max(d.y, 0.);
    vec3 lo = mix(vec3(.066, .118, .200), vec3(.140, .122, .165), smoothstep(.30, .90, s)); lo = mix(lo, vec3(.56, .200, .072), pow(s, 12.));
    vec3 hi = mix(vec3(.014, .042, .105), vec3(.028, .068, .150), s), c = mix(lo, hi, pow(smoothstep(0., .46, h), .62));
    float g = max(dot(d, uDisc), 0.); c += vec3(1.3, .46, .12) * pow(g, 16.) * .16 + vec3(1.9, .86, .30) * pow(g, 160.) * .50;
    return mix(mix(c, vec3(.74, .68, .55), uDay), vec3(.012, .0075, .0045), uUnder); }
  /* air thickens with distance and lies in the valleys */
  vec3 haze(vec3 c, vec3 w){ vec3 d = w - cameraPosition; float l = length(d); d /= l; float k = .30 + .40 * (exp(-max(cameraPosition.y, 0.) / 4.5) + exp(-max(w.y, 0.) / 2.2)), f = 1. - exp(-pow(l / uFog, 1.7) * k); return mix(c, air(vec3(d.x, max(d.y, .015), d.z)), clamp(f, 0., 1.)); }
  /* leaf texture that does not stretch, whichever way the surface faces */
  float tri3(vec3 p, vec3 n){ vec3 k = pow(abs(n), vec3(3.)); k /= k.x + k.y + k.z; return ns(p.yz) * k.x + ns(p.xz + 5.) * k.y + ns(p.xy + 11.) * k.z; }
  float shade(vec3 w, vec3 n){ if (uShK <= 0.) return 1.; vec3 q = (uSh * vec4(w + n * .035, 1.)).xyz * .5 + .5; vec2 e = min(q.xy, 1. - q.xy); if (min(e.x, e.y) < .002 || q.z > 1.) return 1.;
    float a = h21(gl_FragCoord.xy) * 6.283, s = 0.; for (int i = 0; i < 7; i++) { float r = sqrt((float(i) + .5) / 7.) * .0017; a += 2.4; s += texture(uShad, vec3(q.xy + vec2(cos(a), sin(a)) * r, q.z - .0011)); } return mix(1., s / 7., uShK * smoothstep(.002, .05, min(e.x, e.y))); }
  float cloudy(vec2 p){ return mix(.42, 1., smoothstep(.36, .56, fbm(p * .055 + vec2(uTime * .012, uTime * .004)))); }
  const vec3 SUNC = vec3(5.0, 2.75, 1.22);
  vec3 skyl(vec3 n){ return mix(vec3(.085, .072, .055), vec3(.29, .40, .56), n.y * .5 + .5) + vec3(.62, .30, .13) * (.5 + .5 * dot(n, normalize(vec3(uSun.x, .1, uSun.z)))) * .55; }
  vec3 bump(vec3 n, vec3 w, float h, float k){ vec3 dx = dFdx(w), dy = dFdy(w), a = cross(dy, n), b = cross(n, dx); float det = dot(dx, a); vec3 g = sign(det) * (dFdx(h) * a + dFdy(h) * b); return normalize(abs(det) * n - k * g + 1e-9 * n); }
  vec3 film(vec3 x){ x *= .92; return clamp((x * (2.51 * x + .03)) / (x * (2.43 * x + .59) + .14), 0., 1.); }
  vec4 done(vec3 c, float d){ if (!(c.r >= 0. && c.g >= 0. && c.b >= 0. && c.r + c.g + c.b < 1e5)) c = vec3(.02); return uTone > .5 ? vec4(pow(film(c), vec3(1. / 2.2)), 1.) : vec4(min(c, vec3(60.)), d); }
`;
export const SKYF = GLSL + `varying vec3 vD;
  float cum(vec2 q){ float a = fbm(q * vec2(.62, 1.25) + vec2(uTime * .004, 0.)), b = fbm(q * vec2(2.3, 3.8) - vec2(uTime * .007, 3.)); return a * .78 + b * .30; }
  void main(){ vec3 d = normalize(vD); float h = max(d.y, 0.); vec3 c = air(d); float gw = (1. - uUnder) * (1. - uDay);
    if (gw > .01) { float g = max(dot(d, uDisc), 0.);
      vec2 st = d.xz / (h + .35) * 190., si = floor(st); float r = h21(si); c += vec3(.8, .88, 1.) * step(.9955, r) * smoothstep(.32, .05, length(fract(st) - .5)) * (.6 + .4 * sin(uTime * (1. + r * 3.) + r * 90.)) * smoothstep(.30, .70, h) * .55;
      c += vec3(17., 9.5, 3.8) * smoothstep(.99968, .99984, g) * gw;
      // two sheets of cloud, lit from beneath and behind by the low sun
      vec2 q = d.xz / (h + .10), to = normalize(uDisc.xz) * .16; float n = cum(q), dn = smoothstep(.41, .71, n), n2 = cum(q + to), rimL = clamp((n - n2) * 5. + .35, 0., 1.5), s = .5 + .5 * dot(normalize(d.xz), normalize(uDisc.xz));
      vec3 body = mix(vec3(.036, .050, .090), vec3(.17, .080, .078), pow(s, 3.)), edge = mix(vec3(.17, .19, .27), vec3(1.75, .66, .22), pow(s, 4.)); vec3 cl = mix(body, edge, rimL * (1. - dn * .45)) + vec3(2.2, .95, .36) * pow(g, 40.) * (1. - dn) * .7;
      float cir = smoothstep(.52, .95, fbm(d.xz / (h + .32) * vec2(1.1, 5.2) + 11.)) * .5; vec3 hc = mix(vec3(.16, .20, .30), vec3(1.10, .44, .22), pow(s, 3.));
      c = mix(c, hc, cir * smoothstep(.10, .42, h) * gw); c = mix(c, cl, dn * smoothstep(.01, .07, h) * smoothstep(1.05, .32, h) * .94 * gw); }
    if (uUnder > .01) { // earth: folded beds of clay and gravel, lit from the roots
      vec2 e = vec2(atan(d.x, -d.z) * 3., d.y * 7.); float w = fbm(e * vec2(1.2, 3.) + fbm(e * 2.) * 1.7), bed = smoothstep(.42, .58, fract(e.y * .55 + w * 1.4)), peb = smoothstep(.66, .80, ns(e * 11.)) * smoothstep(.3, .7, ns(e * 3.));
      vec3 so = mix(vec3(.0075, .0042, .0024), vec3(.060, .029, .013), w * w * 1.7) * (.75 + .5 * bed) + peb * vec3(.030, .022, .015); so *= .75 + .5 * ns(e * 40.); so *= mix(1., .22, smoothstep(.05, -.75, d.y)) * (.35 + 1.2 * exp(-e.x * e.x * .30)); c = mix(c, so * 1.55, uUnder); }
    gl_FragColor = done(c, 1000.); }`;
export const LANDV = `uniform float uRise, uSpan; uniform vec2 uFrom; varying vec2 vU; varying vec3 vW; varying float vR;
  void main(){ vU = uv; float d = length(position.xz - uFrom) / uSpan; vR = smoothstep(d * .8, d * .8 + .32, uRise * 1.14); vec3 p = position; p.y *= vR * (1. + .10 * sin(vR * 3.1416)); vW = p; gl_Position = projectionMatrix * viewMatrix * vec4(p, 1.); }`;
export const landF = N => GLSL + `uniform sampler2D map, sat, shape, mask; uniform vec4 uPl[${N}]; uniform float uRise; varying vec2 vU; varying vec3 vW; varying float vR;
  void main(){ vec3 dir = vW - cameraPosition; float dist = length(dir); dir /= dist;
    if (!gl_FrontFacing) { float n = fbm(vW.xz * 1.7); gl_FragColor = done(mix(vec3(.006, .003, .0016), vec3(.030, .014, .006), n), dist); return; }
    vec3 s = texture2D(shape, vU).rgb, m = texture2D(mask, vU).rgb, a = L(texture2D(sat, vU).rgb); a = mix(vec3(dot(a, vec3(.3, .6, .1))), a, .82) * vec3(.88, .80, .84); float ao = s.b, wt = smoothstep(.30, .62, m.g), nr = 1. - smoothstep(6., 24., dist);
    vec2 t = s.rg * 2. - 1.; vec3 n = normalize(vec3(t.x, sqrt(max(.04, 1. - dot(t, t))), t.y));
    // what the satellite cannot see: grass, furrows, heather
    float g1 = ns(vW.xz * 26.), g2 = ns(vW.xz * 71.), g3 = ns(vW.xz * 7.); float hgt = (g1 * .6 + g2 * .4) * nr; a *= mix(1., .62 + .50 * g1 + .28 * g2, nr) * (.88 + .24 * g3); a = mix(a, a * vec3(1.16, 1.0, .74), smoothstep(.55, .9, g3) * .5);
    n = bump(n, vW, hgt, .030 * nr); float wood = m.b * (1. - wt); ao *= 1. - .30 * wood;
    float vis = smoothstep(.12, .80, m.r) * cloudy(vW.xz), sh = shade(vW, n); vec3 li = SUNC * max(dot(n, uSun), 0.) * vis * sh + skyl(n) * ao * mix(.80, 1., sh);
    li += vec3(.9, .42, .15) * pow(max(dot(dir, uDisc), 0.), 4.) * pow(1. - max(dot(-dir, n), 0.), 4.) * vis * .55;            // light caught in the grass, looking towards the sun
    vec3 c = a * li;
    if (wt > .01) { vec2 q = vW.xz * 3.1; float e = .10, h0 = fbm(q + uTime * .10), hx = fbm(q + vec2(e, 0.) + uTime * .10), hz = fbm(q + vec2(0., e) + uTime * .10); float cal = mix(.10, .035, smoothstep(20., 70., dist)); vec3 nw = normalize(vec3((h0 - hx) / e * cal, 1., (h0 - hz) / e * cal)), r = reflect(dir, nw); r.y = abs(r.y);
      float fr = .03 + .97 * pow(1. - max(dot(-dir, nw), 0.), 5.), gl = max(dot(r, uDisc), 0.); vec3 w = mix(vec3(.008, .022, .026), air(r), clamp(fr * 1.15 + .10, 0., .96)) + vec3(9., 4.6, 1.7) * (pow(gl, 260.) * 2.2 + pow(gl, 28.) * .10) * vis; c = mix(c, w, wt); }
    if (vR < .999 || uDay > 0.) { // the printed sheet, before the land wakes
    vec3 page = L(texture2D(map, vU).rgb) * 1.05; float dk = clamp(vR * 1.5 - .1, 0., 1.); page *= mix(vec3(1.), vec3(.50, .40, .30), clamp(uRise * 3., 0., 1.)); c = mix(page, c, smoothstep(0., 1., dk) * (1. - uDay)); float ed = 1. - abs(dk * 2. - 1.); c += vec3(3.4, 1.5, .42) * pow(ed, 9.) * (1. - uDay) * (.35 + .9 * smoothstep(.45, .75, fbm(vW.xz * 2.2))); }
    for (int i = 0; i < ${N}; i++) { if (uPl[i].w <= 0.) continue; vec2 q = vW.xz - uPl[i].xy; float e = exp(-dot(q, q) / (uPl[i].z * uPl[i].z)); c += (a * 1.2 + .012) * vec3(3.2, 1.45, .46) * uPl[i].w * e; }
    if (vW.y < .55 && dist > 5.) { float mist = smoothstep(.55, .03, vW.y) * smoothstep(.40, .72, fbm(vW.xz * .12 + vec2(uTime * .012, uTime * .005))) * vR * smoothstep(5., 22., dist); c = mix(c, air(vec3(dir.x, .02, dir.z)) * .85 + .03, mist * .46 * (1. - uDay)); }
    c = haze(c, vW); vec2 b = min(vU, 1. - vU); float edge = min(b.x, b.y) < .075 ? 1. - smoothstep(.004, .058, min(b.x, b.y) + (fbm(vW.xz * .09) - .5) * .025) : 0.; gl_FragColor = done(mix(c, air(vec3(dir.x, .015, dir.z)), clamp(edge * (1. - uDay * .5), 0., 1.)), dist); }`;
/* one frame for all solid things: BODY sets "vec3 a" (surface colour), may bend "n", and may add to "glow" */
export const solidF = (head, body, thru = "vec3(0.)") => GLSL + `varying vec3 vN, vW, vC; ${head}
  void main(){ if (uSil > .5) { gl_FragColor = vec4(1.); return; } vec3 V = normalize(cameraPosition - vW), n = normalize(vN), g0; if (dot(n, V) < 0.) n = -n; g0 = n; float ds = distance(vW, cameraPosition), nr = 1. - smoothstep(7., 26., ds), ao = 1.; vec3 a = L(vC), glow = vec3(0.); float gloss = 0.;
    ${body}
    float sh = shade(vW, g0) * mix(cloudy(vW.xz), 1., .5), k = max(dot(n, uSun), 0.); vec3 li = SUNC * k * sh + skyl(n) * ao; float rl = pow(1. - max(dot(n, V), 0.), 4.);
    vec3 c = a * li + a * SUNC * ${thru} * sh + rl * mix(vec3(.05, .07, .11), vec3(.95, .40, .13), pow(max(dot(-V, uDisc), 0.), 2.)) * .30 * ao * sh; if (gloss > 0.) { vec3 r = reflect(-V, n); c += a * (air(vec3(r.x, abs(r.y), r.z)) * 1.6 + vec3(16., 9., 3.6) * pow(max(dot(r, uSun), 0.), 26.) * sh) * gloss; }
    vec3 lamp = a * (vec3(1.9, 1.12, .62) * (.40 + .75 * max(dot(n, normalize(V + vec3(-.35, .55, .1))), 0.)) + vec3(.9, .40, .13) * rl); c = mix(c, lamp, uUnder) + glow; gl_FragColor = done(mix(haze(c, vW), c, uUnder), ds); }`;
