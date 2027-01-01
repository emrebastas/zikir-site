// The app's living sky, behind the whole page: silky folds of light, a little grain, and stars that turn slowly around
// a point off the screen. The colors are read from the sections, so the page reads the same with this turned off.
(() => {
  const page = document.documentElement, still = matchMedia('(prefers-reduced-motion: reduce)');
  const light = document.createElement('canvas'), stars = document.createElement('canvas');
  const gl = light.getContext('webgl', { antialias: false, alpha: false, powerPreference: 'low-power' });
  if (!gl) return;
  const N = 12;
  const shader = (type, src) => { const s = gl.createShader(type); gl.shaderSource(s, src); gl.compileShader(s); return s; };
  const prog = gl.createProgram();
  gl.attachShader(prog, shader(gl.VERTEX_SHADER, 'attribute vec2 p; void main() { gl_Position = vec4(p, 0., 1.); }'));
  gl.attachShader(prog, shader(gl.FRAGMENT_SHADER, `precision highp float;
    uniform vec2 size; uniform float time, top, px, ember; uniform float y[${N}]; uniform vec3 c[${N}];
    float hash(vec2 p) { p = fract(p * vec2(123.34, 345.45)); p += dot(p, p + 34.345); return fract(p.x * p.y); }
    float noise(vec2 p) { vec2 i = floor(p), f = fract(p); f = f * f * f * (f * (f * 6. - 15.) + 10.);
      return mix(mix(hash(i), hash(i + vec2(1, 0)), f.x), mix(hash(i + vec2(0, 1)), hash(i + vec2(1, 1)), f.x), f.y); }
    float fbm(vec2 p) { return .6 * noise(p) + .28 * noise(p * 2.03 + 7.) + .12 * noise(p * 4.1 + 19.); }
    void main() {
      vec2 at = vec2(gl_FragCoord.x, size.y - gl_FragCoord.y) * px;
      float line = top + at.y; vec3 col = c[0];
      for (int i = 1; i < ${N}; i++) col = mix(col, c[i], clamp((line - y[i - 1]) / max(y[i] - y[i - 1], 1.), 0., 1.));
      float wide = size.x * px;
      vec2 p = vec2(at.x / max(420., wide * .46), (at.y + top * .55) / 900.);
      float bend = fbm(p * vec2(.9, .8) + vec2(0., time * .018));
      float fold = smoothstep(.24, .8, fbm(vec2(p.x * 1.9 + bend * 1.7 - time * .012, p.y * .55 + bend * .5 + time * .01)));
      float lum = dot(col, vec3(.2126, .7152, .0722));
      float high = mix(1.5, 1.07, smoothstep(.1, .32, lum)), low = mix(.5, .93, smoothstep(.12, .5, lum));
      col *= mix(low, high, fold);
      float glow = (1. - smoothstep(0., .75, distance(vec2(at.x / wide, line / ember), vec2(.3, 1.)))) * (.4 + .6 * bend);
      col += vec3(.30, .135, .02) * glow * .62;
      col += (hash(gl_FragCoord.xy + fract(time) * 61.) - .5) * .018;
      gl_FragColor = vec4(col, 1.);
    }`));
  gl.linkProgram(prog);
  if (!gl.getProgramParameter(prog, gl.LINK_STATUS)) return;
  gl.useProgram(prog);
  gl.bindBuffer(gl.ARRAY_BUFFER, gl.createBuffer());
  gl.bufferData(gl.ARRAY_BUFFER, new Float32Array([-1, -1, 3, -1, -1, 3]), gl.STATIC_DRAW);
  gl.enableVertexAttribArray(0); gl.bindAttribLocation(prog, 0, 'p'); gl.vertexAttribPointer(gl.getAttribLocation(prog, 'p'), 2, gl.FLOAT, false, 0, 0);
  const u = (n) => gl.getUniformLocation(prog, n);
  const at = { size: u('size'), time: u('time'), top: u('top'), px: u('px'), ember: u('ember'), y: u('y'), c: u('c') };

  const wrap = document.createElement('div');
  wrap.className = 'sky'; wrap.setAttribute('aria-hidden', 'true');
  wrap.append(light, stars);
  document.body.prepend(wrap);
  page.classList.add('living');

  // Stars, as in the app: a wide disc around a pole above the top left corner.
  let seed = 7;
  const rnd = () => { seed = (seed * 16807) % 2147483647; return seed / 2147483647; };
  const POLE = [60, -160], SKY = 1060;
  const field = Array.from({ length: 3400 }, () => {
    const r = SKY * Math.sqrt(rnd()), a = 2 * Math.PI * rnd(), k = rnd(), big = k > 0.972, mid = k > 0.82;
    return { x: r * Math.cos(a), y: r * Math.sin(a), size: big ? 1.3 : mid ? 0.9 : 0.5 + 0.2 * rnd(), alpha: big ? 0.95 : mid ? 0.7 : 0.25 + 0.3 * rnd(),
      big, warm: rnd() > 0.78, twinkle: mid || rnd() > 0.8, period: 2.6 + 3 * rnd(), phase: rnd() };
  });
  const ctx = stars.getContext('2d');
  const dot = (color) => {
    const c = document.createElement('canvas'); c.width = c.height = 32;
    const g = c.getContext('2d'), f = g.createRadialGradient(16, 16, 0, 16, 16, 16);
    f.addColorStop(0, `rgba(${color},1)`); f.addColorStop(0.16, `rgba(${color},.9)`); f.addColorStop(0.3, `rgba(${color},.24)`); f.addColorStop(1, `rgba(${color},0)`);
    g.fillStyle = f; g.fillRect(0, 0, 32, 32); return c;
  };
  const cold = dot('234,244,255'), warm = dot('255,236,206');

  let W = 0, H = 0, ratio = 1, scale = 1, dusk = 0, dawn = 1, words = [];
  const rgb = (v) => v.match(/\w\w/g).map((h) => parseInt(h, 16) / 255);
  function measure() {
    W = page.clientWidth; H = wrap.clientHeight; ratio = Math.min(devicePixelRatio || 1, 2);
    light.width = Math.round(W); light.height = Math.round(H); stars.width = Math.round(W * ratio); stars.height = Math.round(H * ratio);
    const a = SKY * SKY - POLE[0] ** 2 - POLE[1] ** 2, b = 2 * (POLE[0] * W + POLE[1] * H), c = -(W * W + H * H);
    scale = Math.max(0.6, (-b + Math.sqrt(b * b - 4 * a * c)) / (2 * a));
    const y = [], col = [], add = (t, v) => { y.push(t); col.push(...rgb(v.trim().slice(1))); };
    add(0, '#04130f');
    for (const s of document.querySelectorAll('main > section')) {
      const r = s.getBoundingClientRect(), top = r.top + scrollY, css = getComputedStyle(s);
      if (s.id === 'closing') {
        dusk = top - H * 0.35; dawn = top + r.height * 0.42;
        add(top + r.height * 0.3, '#8e5262'); add(top + r.height * 0.6, '#d98d5d'); add(top + r.height, '#e59a5c');
      } else add(top + r.height, css.getPropertyValue('--to'));
    }
    while (y.length < N) { y.push(y.at(-1) + 1); col.push(...col.slice(-3)); }
    gl.viewport(0, 0, light.width, light.height);
    gl.uniform2f(at.size, light.width, light.height); gl.uniform1f(at.px, W / light.width);
    gl.uniform1f(at.ember, document.querySelector('.hero').offsetHeight + 72);
    gl.uniform1fv(at.y, new Float32Array(y.slice(0, N))); gl.uniform3fv(at.c, new Float32Array(col.slice(0, N * 3)));
    // No star is drawn behind words: a dot under a letter can turn it into another one.
    words = [...document.querySelectorAll('main h1, main h2, main h3, main p, main li, .pick label span, .site-header .frame > *, .rosary span')].map((e) => {
      const r = e.getBoundingClientRect(); return [r.left - 6, r.top + scrollY - 4, r.right + 6, r.bottom + scrollY + 4];
    });
    draw(true);
  }

  let clock = 0, last = 0, drawn = 0, seen = -1;
  function draw(force) {
    const top = scrollY;
    gl.uniform1f(at.time, still.matches ? 12 : 12 + clock); gl.uniform1f(at.top, top);
    gl.drawArrays(gl.TRIANGLES, 0, 3);
    ctx.setTransform(ratio, 0, 0, ratio, 0, 0); ctx.clearRect(0, 0, W, H);
    seen = top;
    if (top > dawn) return;
    const near = words.filter((w) => w[3] > top && w[1] < top + H), turn = 0.011 * clock, co = Math.cos(turn), si = Math.sin(turn), grow = scale ** 0.5;
    for (const s of field) {
      const x = (POLE[0] + s.x * co - s.y * si) * scale, y = (POLE[1] + s.x * si + s.y * co) * scale;
      if (x < -4 || y < -4 || x > W + 4 || y > H + 4) continue;
      const line = y + top;
      let a = s.alpha * Math.min(1, Math.max(0, (dawn - line) / (dawn - dusk)));
      if (a < 0.03 || near.some((w) => x > w[0] && x < w[2] && line > w[1] && line < w[3])) continue;
      if (s.twinkle && !still.matches) a *= 0.35 + 0.65 * (0.5 + 0.5 * Math.cos(2 * Math.PI * (clock / s.period + s.phase))) ** 1.6;
      const r = s.size * grow * (s.big ? 6.2 : 3.4);
      ctx.globalAlpha = a; ctx.drawImage(s.warm ? warm : cold, x - r, y - r, 2 * r, 2 * r);
    }
  }
  function frame(now) {
    requestAnimationFrame(frame);
    const dt = Math.min(0.1, (now - last) / 1000); last = now;
    if (still.matches ? scrollY === seen : scrollY === seen && now - drawn < 32) { if (!still.matches) clock += dt; return; }
    clock += still.matches ? 0 : dt; drawn = now;
    draw();
  }
  new ResizeObserver(measure).observe(document.body);
  addEventListener('resize', measure);
  document.fonts.ready.then(measure);
  requestAnimationFrame(frame);
})();
