// The app's counter: an oval string of 33 beads that turns one place at every tap, with the imame and the tassel swinging
// behind it. Same shape, spring and pendulum as the app. Nothing is stored or sent.
(() => {
  const button = document.querySelector('.rosary'), canvas = button.querySelector('canvas'), ctx = canvas.getContext('2d');
  const number = button.querySelector('.n'), said = document.querySelector('.said');
  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const BEADS = 33, STEP = 2 * Math.PI / 34, RX = 106, RY = 128, WIDE = 356, TALL = 396;
  const THREADS = { honey: ['214,160,90', '150,90,40', '#d9a25a', '190,140,80'], black: ['76,81,91', '29,31,37', '#666c77', '76,81,91'], midnight: ['122,155,224', '52,80,154', '#8dacec', '122,155,224'],
    ivory: ['242,230,204', '168,151,122', '#f6ecd6', '242,230,204'], claret: ['192,72,90', '110,28,46', '#cc5566', '192,72,90'], silver: ['211,217,224', '124,134,148', '#e4e9ee', '211,217,224'] };
  const LOOKS = { // imame from top to bottom, the mark and the glow, the tassel that goes with the bead
    kehribar: [['#ffcf86', '#e08a24', '#6a2a05'], '#ffd58a', '243,150,48', 'honey'], ates: [['#ff9a5c', '#c22e12', '#4a0806'], '#ffb08a', '232,80,42', 'claret'],
    oltu: [['#a9b0ba', '#2b2c31', '#08080a'], '#e3e8ef', '143,166,188', 'black'], kaplan: [['#f2cf86', '#a9702a', '#3a1e0a'], '#ffe0a0', '217,160,67', 'honey'],
    ametist: [['#e3cbff', '#8a52cc', '#34125f'], '#e6d0ff', '154,98,224', 'silver'], yesim: [['#e2efcf', '#8fba8e', '#386350'], '#ddebc4', '156,199,150', 'ivory'],
    zumrut: [['#7df0c0', '#0b9a6a', '#02402d'], '#8ff0c4', '31,191,138', 'honey'], sedef: [['#ffffff', '#d9cbdd', '#6a6684'], '#f3dde6', '217,203,230', 'midnight'],
    inci: [['#ffffff', '#e2dddf', '#7f7882'], '#fbf6f4', '232,228,234', 'claret'] };

  // Equal steps along the oval, not equal angles: beads do not crowd at its ends.
  const arc = [0], M = 720;
  for (let i = 1; i <= M; i++) {
    const a = (k) => -Math.PI / 2 + k / M * 2 * Math.PI;
    arc.push(arc[i - 1] + Math.hypot(RX * (Math.cos(a(i)) - Math.cos(a(i - 1))), RY * (Math.sin(a(i)) - Math.sin(a(i - 1)))));
  }
  const place = (angle) => {
    let f = ((angle + Math.PI / 2) / (2 * Math.PI)) % 1; if (f < 0) f += 1;
    const want = f * arc[M]; let lo = 0, hi = M;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (arc[m] <= want) lo = m; else hi = m; }
    const t = -Math.PI / 2 + (lo + (want - arc[lo]) / (arc[hi] - arc[lo])) / M * 2 * Math.PI;
    return { x: RX * Math.cos(t), y: RY * Math.sin(t), n: Math.atan2(Math.sin(t) / RY, Math.cos(t) / RX) };
  };
  const steps = (n) => n + Math.max(0, Math.floor((n - 1) / BEADS));
  const litOf = (n) => (n > 0 && n % BEADS === 0 ? BEADS : n % BEADS);

  // It opens part of the way round, as in the App Store picture, and turns into place once.
  let count = 21, angle = (steps(count) - (still.matches ? 0 : 3)) * STEP, speed = 0, push = 0, swing = 0, swingSpeed = 0, pulse = 0, done = 0, clock = 0, last = 0, seen = true;
  const RIM = { oltu: '176,198,224', zumrut: '140,245,203', ametist: '205,176,247' }; // keeps a dark imame apart from the sky
  let look = LOOKS.kehribar, rim = '', art = null, turn = 0;

  const load = (src) => new Promise((ok, no) => { const i = new Image(); i.onload = () => ok(i); i.onerror = no; i.src = src; });
  async function setStone(name) {
    const mine = ++turn, d = button.dataset, files = await Promise.all(['', '-on', '-off'].map((k) => load(d.art.replace('{}', name + k))));
    if (mine !== turn) return; // another bead was picked while this one was loading
    look = LOOKS[name]; rim = RIM[name]; art = files; paint();
  }

  function size() {
    const r = Math.min(devicePixelRatio || 1, 2.5), w = canvas.clientWidth;
    canvas.width = Math.round(w * r); canvas.height = Math.round(w * TALL / WIDE * r);
    ctx.setTransform(canvas.width / WIDE, 0, 0, canvas.width / WIDE, canvas.width / 2, canvas.height / 2);
    paint();
  }

  function physics(dt) {
    const target = steps(count) * STEP, K = 140, C = 2 * Math.sqrt(140) * 0.92, n = Math.max(1, Math.ceil(dt / 0.004)), h = dt / n;
    for (let i = 0; i < n; i++) {
      push = K * (target - angle) - C * speed; speed += push * h; angle += speed * h;
      const a = -Math.PI / 2 - BEADS * STEP + angle, R = RX + 30, w2 = speed * speed;
      const ax = R * (-Math.sin(a) * push - Math.cos(a) * w2), ay = R * (Math.cos(a) * push - Math.sin(a) * w2);
      swingSpeed += ((-1900 * Math.sin(swing) - ax * Math.cos(swing) + ay * Math.sin(swing)) / 30 - 2.6 * swingSpeed) * h;
      swing += swingSpeed * h;
    }
    swing = Math.atan2(Math.sin(swing), Math.cos(swing));
    pulse = Math.max(0, pulse - dt / 0.5); done = Math.max(0, done - dt / 0.7);
  }

  function glow(x, y, r, color, a) {
    const g = ctx.createRadialGradient(x, y, 0, x, y, r);
    [[0.3, 1], [0.45, 0.7], [0.6, 0.38], [0.75, 0.15], [0.88, 0.04], [1, 0]].forEach(([t, k]) => g.addColorStop(t, `rgba(${color},${a * k})`));
    ctx.fillStyle = g; ctx.beginPath(); ctx.arc(x, y, r, 0, 7); ctx.fill();
  }

  function paint() {
    if (!art) return;
    ctx.clearRect(-WIDE, -TALL, 2 * WIDE, 2 * TALL);
    const [big, on, off] = art, [metal, mark, halo, thread] = look, [hi, lo, knot, cord] = THREADS[thread];
    const breath = still.matches ? 1 : 1.02 - 0.02 * Math.cos(clock * 2 * Math.PI / 5.5), R = 60 * breath;
    ctx.globalCompositeOperation = 'lighter'; glow(0, 0, R * 2.6, halo, 0.22 + 0.16 * pulse); ctx.globalCompositeOperation = 'source-over';
    const sh = ctx.createRadialGradient(R * 0.16, R * 0.3, 0, R * 0.16, R * 0.3, R * 1.18);
    [[0, 0.5], [0.55, 0.42], [0.75, 0.2], [0.9, 0.06], [1, 0]].forEach(([t, k]) => sh.addColorStop(t, `rgba(2,10,8,${k})`));
    ctx.fillStyle = sh; ctx.beginPath(); ctx.arc(R * 0.16, R * 0.3, R * 1.18, 0, 7); ctx.fill();
    ctx.drawImage(big, -R, -R, 2 * R, 2 * R);
    if (pulse) { ctx.globalAlpha = pulse * 0.16; ctx.fillStyle = mark; ctx.beginPath(); ctx.arc(0, 0, R, 0, 7); ctx.fill(); ctx.globalAlpha = 1; }

    ctx.strokeStyle = `rgba(${cord},.34)`; ctx.lineWidth = 1.2; ctx.beginPath(); ctx.ellipse(0, 0, RX, RY, 0, 0, 7); ctx.stroke();

    const q = place(-Math.PI / 2 - BEADS * STEP + angle), cx = Math.cos(q.n), sy = Math.sin(q.n);
    const px = q.x + 23.5 * cx, py = q.y + 23.5 * sy, kx = px + Math.sin(swing) * 7, ky = py + Math.cos(swing) * 7, L = 26, open = Math.min(0.5, Math.abs(swingSpeed) * 0.06);
    ctx.lineCap = 'round'; ctx.strokeStyle = `rgba(${cord},.9)`; ctx.lineWidth = 1.4; ctx.beginPath(); ctx.moveTo(px, py); ctx.lineTo(kx, ky); ctx.stroke();
    ctx.lineWidth = 1.1;
    for (let i = 0; i < 15; i++) {
      const f = i / 14 - 0.5, k = 0.88 + 0.12 * Math.cos(i * 1.7), t = swing + f * (0.42 + open), m = swing + f * 0.15;
      const ex = kx + Math.sin(t) * L * k, ey = ky + Math.cos(t) * L * k, g = ctx.createLinearGradient(kx, ky, ex, ey);
      g.addColorStop(0, `rgba(${hi},.95)`); g.addColorStop(1, `rgba(${lo},.35)`);
      ctx.strokeStyle = g; ctx.beginPath(); ctx.moveTo(kx, ky); ctx.quadraticCurveTo(kx + Math.sin(m) * L * 0.5, ky + Math.cos(m) * L * 0.5, ex, ey); ctx.stroke();
    }
    ctx.fillStyle = knot; ctx.beginPath(); ctx.arc(kx, ky, 3.2, 0, 7); ctx.fill();

    const lit = litOf(count);
    for (let i = 0; i < BEADS; i++) {
      const b = place(-Math.PI / 2 - i * STEP + angle);
      ctx.drawImage(i < lit ? on : off, b.x - 7.5, b.y - 7.5, 15, 15);
      if (done && i < lit) { ctx.globalCompositeOperation = 'lighter'; glow(b.x, b.y, 7.5 * (1.4 + done), halo, 0.5 * done); ctx.globalCompositeOperation = 'source-over'; }
    }

    ctx.save(); ctx.translate(q.x + 14 * cx, q.y + 14 * sy); ctx.rotate(q.n);
    const body = new Path2D('M-13 -3.5Q-13 -5.5 -10 -5.5L8 -4Q13 0 8 4L-10 5.5Q-13 5.5 -13 3.5Z'), g = ctx.createLinearGradient(0, -5.5, 0, 5.5);
    g.addColorStop(0, metal[0]); g.addColorStop(0.45, metal[1]); g.addColorStop(1, metal[2]);
    ctx.fillStyle = g; ctx.fill(body); if (rim) { ctx.strokeStyle = `rgba(${rim},.35)`; ctx.lineWidth = 0.7; ctx.stroke(body); } ctx.fillStyle = 'rgba(255,245,220,.55)'; ctx.fillRect(-9, -3.5, 14, 1.6); ctx.restore();

    ctx.save(); ctx.shadowColor = mark; ctx.shadowBlur = 10; ctx.fillStyle = mark; ctx.beginPath(); ctx.roundRect(-1, -RY - 24.5, 2, 12, 1); ctx.fill(); ctx.restore();
  }

  let running = false;
  const start = () => { if (!running && seen && !still.matches) { running = true; last = performance.now(); requestAnimationFrame(frame); } };
  function frame(now) {
    running = seen && !still.matches;
    if (!running) return;
    requestAnimationFrame(frame);
    const dt = Math.min(0.05, Math.max(0, (now - last) / 1000)); last = now;
    clock += dt; physics(dt); paint();
  }

  button.addEventListener('click', () => {
    count += 1; pulse = 1;
    if (count % BEADS === 0) done = 1;
    number.textContent = litOf(count); said.textContent = `${litOf(count)} / ${BEADS}`;
    if (still.matches) settle();
  });
  function settle() { angle = steps(count) * STEP; speed = swing = swingSpeed = pulse = done = 0; paint(); }
  still.addEventListener('change', () => { if (still.matches) settle(); start(); });
  new ResizeObserver(size).observe(canvas);
  new IntersectionObserver(([e]) => { seen = e.isIntersecting; start(); }).observe(canvas);
  window.ring = { setStone, get state() { return { count, angle, target: steps(count) * STEP, swing }; } };
  setStone('kehribar').catch(() => {});
  start();
})();
