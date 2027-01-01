// One string of 99 glass beads runs down the page in long, even curves, passing behind the phones. As you scroll, each bead
// lights up and slides down the string, like a bead pulled by hand. The imame at its end swings a little.
(() => {
  const COUNT = 99, TURNS = 16;
  const END = 0.9397, SLOPE = 0.56; // where the string leaves the screen in img/*/yakin, and how steeply
  const main = document.querySelector('main'), rope = main.querySelector('.rope');
  const still = matchMedia('(prefers-reduced-motion: reduce)'), narrow = matchMedia('(max-width: 800px)');
  const clear = ['kehribar', 'ates', 'ametist', 'yesim', 'zumrut']; // glass: the string shows through, drawn for 16 directions
  const file = (kind, name) => rope.dataset[kind].replace('{}', name);
  const tail = new Image();
  tail.className = 'tail'; tail.alt = '';
  rope.append(tail);
  const beads = Array.from({ length: COUNT }, () => {
    const el = document.createElement('i');
    el.append(document.createElement('b'));
    rope.append(el);
    return { el, on: false, p: 0, at: [], r: 0 };
  });

  const box = (el) => {
    const r = el.getBoundingClientRect(), m = main.getBoundingClientRect();
    return { l: r.left - m.left, r: r.right - m.left, t: r.top - m.top, b: r.bottom - m.top, w: r.width, h: r.height, cx: (r.left + r.right) / 2 - m.left, cy: (r.top + r.bottom) / 2 - m.top };
  };

  const tailScale = (r) => Math.max(r, 19) / 0.06; // the tail picture is 0.26 x 0.69 of this, a bead's radius is 0.06

  function route(r) {
    const p = [], go = (x, y) => p.push({ x, y }), W = main.clientWidth, slim = narrow.matches, rail = 27;
    const down = (x, t, b, sway) => { for (let y = t; y <= b; y += 30) go(x + sway * Math.sin((y - t) / (slim ? 88 : 150)), y); };
    const words = (el, lead = 62) => { const w = box(el); down(rail, w.t - lead, w.b + 62, 2.5); };
    for (const stop of document.querySelectorAll('.stop')) {
      const f = box(stop.querySelector('.phone')), s = slim || stop.dataset.side === 'end' ? 1 : -1;
      if (!p.length) {
        // It begins as the string on the first phone's screen: same end, same slope, then it swings down and under the phone.
        const e = box(stop.querySelector('.phone img')), y = e.t + e.h * END, low = f.b + r * (slim ? 5 : 4.6), out = Math.min(W - f.r - r - 8, (low - y) * 0.62) + f.r - e.r;
        const a = [e.r, y], b = [e.r + out * 1.05, y + out * 1.05 * SLOPE], c = [e.r + out * 1.45, low], d = [e.r - out * 0.35, low];
        for (let i = 0; i <= 40; i++) { const t = i / 40, u = 1 - t, m = (k) => u * u * u * a[k] + 3 * u * u * t * b[k] + 3 * u * t * t * c[k] + t * t * t * d[k]; go(m(0), m(1)); }
        continue;
      }
      if (slim) words(stop.querySelector('.words'));
      // An oval around the phone, set towards the outer side: the string dips behind the corners and bows out beside it.
      const room = (s > 0 ? W - f.r : f.l) - 2 * r - 6, bow = Math.max(r * 0.35, Math.min(room, f.w * 0.3)), x0 = f.cx + s * f.w * 0.16, rx = f.w * 0.34 + bow, ry = f.h / 2 + r * 2.5;
      for (let a = -90; a <= 90; a += 6) go(x0 + s * rx * Math.cos(a * Math.PI / 180), f.cy + ry * Math.sin(a * Math.PI / 180));
    }
    const end = box(document.querySelector('.hang')), last = end.b - tailScale(r) * 0.7 - 36;
    if (slim) { words(document.querySelector('#free .frame'), -40); down(end.cx, end.t + (last - end.t) * 0.66, last, 0); }
    else { const g = box(document.querySelector('.plans')); down(g.cx, g.t - r * 2.2, last, Math.min(12, r * 0.4)); }
    go(end.cx, last);
    return p;
  }

  /** Even samples along the points, then rounded: no corner survives, however the points fall. */
  function curve(points, edge, soft) {
    const STEP = 5, W = main.clientWidth;
    let q = [{ ...points[0] }], need = STEP;
    for (let i = 1; i < points.length; i++) {
      let a = points[i - 1]; const b = points[i];
      for (let d = Math.hypot(b.x - a.x, b.y - a.y); d >= need; d = Math.hypot(b.x - a.x, b.y - a.y)) {
        a = { x: a.x + (b.x - a.x) * need / d, y: a.y + (b.y - a.y) * need / d }; q.push(a); need = STEP;
      }
      need -= Math.hypot(b.x - a.x, b.y - a.y);
    }
    q.push(points.at(-1));
    q.forEach((v) => { v.x = Math.min(Math.max(v.x, edge), W - edge); });
    const n = Math.round(soft / STEP);
    for (let pass = 0; pass < 3; pass++) {
      const sx = [0], sy = [0];
      q.forEach((v, i) => { sx.push(sx[i] + v.x); sy.push(sy[i] + v.y); });
      q = q.map((v, i) => { const k = Math.min(n, i, q.length - 1 - i); return { x: (sx[i + k + 1] - sx[i - k]) / (2 * k + 1), y: (sy[i + k + 1] - sy[i - k]) / (2 * k + 1) }; });
    }
    let s = 0;
    q.forEach((v, i) => { if (i) s += Math.hypot(v.x - q[i - 1].x, v.y - q[i - 1].y); v.s = s; });
    return q;
  }
  const on = (q, s) => {
    let lo = 0, hi = q.length - 1;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (q[m].s <= s) lo = m; else hi = m; }
    const k = (s - q[lo].s) / (q[hi].s - q[lo].s || 1), a = q[Math.max(0, lo - 3)], b = q[Math.min(q.length - 1, hi + 3)];
    return { x: q[lo].x + (q[hi].x - q[lo].x) * k, y: q[lo].y + (q[hi].y - q[lo].y) * k, turn: Math.atan2(b.y - a.y, b.x - a.x) };
  };

  // The first bead is where the string comes into view and stays there; the next few slide a little more each.
  const spot = (n, p) => from + gap * n + slide * p * Math.min(1, n / 8);
  let path = [], from = 0, gap = 0, slide = 0;
  function put(b, n) {
    const q = on(path, spot(n, b.p)), t = ((Math.round(q.turn / (Math.PI / TURNS)) % TURNS) + TURNS) % TURNS;
    b.el.style.transform = `translate3d(${(q.x - b.r).toFixed(1)}px,${(q.y - b.r).toFixed(1)}px,0)`;
    if (t !== b.turn) { b.turn = t; b.el.firstChild.style.backgroundPositionX = `${t / (TURNS - 1) * 100}%`; }
  }

  function layout() {
    const slim = narrow.matches;
    let r = slim ? 16 : 28;
    for (let i = 0; i < 3; i++) { // the size follows from the spacing, and the route from the size
      path = curve(route(r), r + 4, slim ? 44 : 62);
      r = slim ? 16 : Math.min(32, Math.max(20, 0.3 * path.at(-1).s / COUNT));
    }
    path = curve(route(r), r + 4, slim ? 44 : 62);
    const phone = box(document.querySelector('.phone'));
    from = path.find((v) => v.x > phone.r + r * 1.2 || v.y > phone.b + r * 1.2).s;
    const all = path.at(-1).s - from;
    slide = Math.min(r * 1.5, (all / COUNT - 2 * r) * 0.7); gap = (all - slide) / (COUNT - 1);
    const k = tailScale(r), e = path.at(-1);
    const d = [...path, { x: e.x, y: e.y + 0.045 * k }].map((v, i) => `${i ? 'L' : 'M'}${v.x.toFixed(1)} ${v.y.toFixed(1)}`).join(''), w = Math.max(2, r * 0.15);
    rope.querySelector('svg')?.remove();
    rope.insertAdjacentHTML('afterbegin', `<svg width="100%" height="100%"><path d="${d}" stroke="#5f3a17" stroke-width="${w + 1}"/><path d="${d}" stroke="#c08a4a" stroke-width="${w}"/><path d="${d}" stroke="#dcae70" stroke-width="${w * 0.4}" stroke-dasharray="${w * 1.1} ${w * 0.7}" opacity=".8"/></svg>`);
    beads.forEach((b, n) => {
      b.r = r; b.at = [on(path, spot(n, 0)), on(path, spot(n, 1))];
      b.el.style.width = b.el.style.height = `${2 * r}px`;
      put(b, n);
    });
    tail.style.cssText = `width:${0.26 * k}px;height:${0.69 * k}px;left:${e.x - 0.13 * k}px;top:${e.y + 0.035 * k}px`;
    light();
  }

  let busy = false, before = 0, top = scrollY, lean = 0, rate = 0;
  function light() {
    const line = still.matches ? Infinity : innerHeight * 0.64 - main.getBoundingClientRect().top;
    beads.forEach((b, n) => {
      const lit = b.at[0].y < line;
      if (lit !== b.on) { b.on = lit; b.el.classList.toggle('on', lit); }
      if (still.matches && b.p !== 1) { b.p = 1; put(b, n); }
    });
    wake();
  }
  function wake() { if (!busy && !still.matches) { busy = true; before = performance.now(); requestAnimationFrame(frame); } }
  function frame(now) {
    const dt = Math.min(0.05, Math.max(0.001, (now - before) / 1000)); before = now;
    let moving = false;
    beads.forEach((b, n) => {
      const goal = b.on ? 1 : 0;
      if (b.p === goal) return;
      b.p += (goal - b.p) * (1 - Math.exp(-dt * 7));
      if (Math.abs(goal - b.p) < 0.004) b.p = goal;
      put(b, n); moving = true;
    });
    const v = (scrollY - top) / dt; top = scrollY;
    for (let i = 0; i < 4; i++) { rate += (-26 * lean - 2.2 * rate - Math.max(-900, Math.min(900, v)) * 0.03) * dt / 4; lean += rate * dt / 4; }
    if (Math.abs(lean) > 0.02 || Math.abs(rate) > 0.05) moving = true; else lean = rate = 0;
    tail.style.transform = `rotate(${Math.max(-7, Math.min(7, lean)).toFixed(2)}deg)`;
    if (moving) requestAnimationFrame(frame); else busy = false;
  }

  let stone = 'kehribar', asked = stone;
  async function setStone(name) {
    asked = name;
    const glass = clear.includes(name), skin = file(glass ? 'glass' : 'solid', name), end = file('tail', name);
    try {
      await Promise.all([skin, end].map((src) => { const i = new Image(); i.src = src; return i.decode(); }));
      if (asked !== name) return; // another one was picked meanwhile
      await window.ring?.setStone(name);
      if (asked !== name) return;
    } catch {
      if (asked !== name) return;
      // could not be loaded: keep the beads and the choice as they were
      document.querySelector(`input[name="stone"][value="${stone}"]`).checked = true; asked = stone;
      return;
    }
    stone = name;
    rope.style.setProperty('--skin', `url("${skin}")`); rope.style.setProperty('--wide', glass ? `${TURNS * 100}%` : '100%');
    tail.src = end;
  }

  window.rope = { beads, layout, setStone, get path() { return path; } };
  addEventListener('scroll', light, { passive: true });
  still.addEventListener('change', light);
  new ResizeObserver(layout).observe(main);
  document.fonts.ready.then(layout);
  document.querySelector('.pick').addEventListener('change', (e) => setStone(e.target.value));
  setStone(document.querySelector('input[name="stone"]:checked').value); // the browser may restore an earlier choice
})();
