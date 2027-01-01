// One string of 99 beads runs down the page, around the phones. Beads light up as you scroll past them.
(() => {
  const COUNT = 99;
  const main = document.querySelector('main');
  const back = main.querySelector('.rope');
  const front = back.cloneNode();
  front.classList.add('front');
  main.append(front);

  const still = matchMedia('(prefers-reduced-motion: reduce)');
  const narrow = matchMedia('(max-width: 800px)');
  const lit = document.querySelector('.b .lit').getAttribute('href');
  const dark = document.querySelector('.b image').getAttribute('href');
  const beads = Array.from({ length: COUNT }, () => {
    const el = document.createElement('i');
    for (const src of [dark, lit]) {
      const img = new Image();
      img.src = src; img.alt = ''; img.decoding = 'sync';
      el.append(img);
    }
    return { x: 0, y: 0, r: 0, layer: 'back', el, on: false };
  });

  const box = (el) => {
    const r = el.getBoundingClientRect(), m = main.getBoundingClientRect();
    return { l: r.left - m.left, r: r.right - m.left, t: r.top - m.top, b: r.bottom - m.top, w: r.width, h: r.height, cx: (r.left + r.right) / 2 - m.left };
  };

  const TAIL = 146; // from the imame's top to the tassel's end, before scaling
  const tailScale = (r) => Math.max(0.8, r / 22);

  /** Points the string passes through, top to bottom. `f` marks the ones in front of a phone. */
  function route(r) {
    const p = [], go = (x, y, f = false) => p.push({ x, y, f });
    const rail = narrow.matches ? 26 : Math.max(40, box(document.querySelector('#free h2')).l / 2);
    const beside = (el) => {
      const w = box(el), n = Math.max(2, Math.round(w.h / 260));
      for (let i = 0; i <= n; i++) go(rail, w.t + w.h * i / n);
    };
    // It starts with its own first bead, clear of the small rosary's tassel.
    if (narrow.matches) beside(document.querySelector('.hero .words'));
    else { const f = box(document.querySelector('.phone')); go(f.cx - f.w * 0.52, f.t - r * 2.6); }
    for (const stop of document.querySelectorAll('.stop')) {
      const f = box(stop.querySelector('.phone')), over = stop.dataset.pass === 'front';
      const s = narrow.matches || stop.dataset.side === 'end' ? 1 : -1, w = f.w / 2, x = (k) => f.cx + s * k;
      if (narrow.matches) beside(stop.querySelector('.words'));
      go(x(-w * 0.45), f.t - r * 1.75);
      go(x(w * 0.35), f.t - r * 1.55);
      go(x(w * 0.95), f.t + r * 0.6);
      go(x(w + r * 0.45), f.t + f.h * 0.2);
      go(x(w + r * 0.45), f.t + f.h * 0.5);
      go(x(w + r * 0.45), f.t + f.h * 0.78);
      if (over) {
        go(x(w + r * 1.25), f.b - r * 1.9, true); // clear of the phone here, so the string changes layers unseen
        go(x(w * 0.92), f.b + r * 0.05, true);
        go(x(w * 0.35), f.b + r * 0.15, true);
        go(x(-w * 0.35), f.b + r * 0.35, true);
        go(x(-w * 0.9), f.b + r * 1.5, true);
      } else {
        go(x(w * 0.9), f.b + r * 0.5);
        go(x(w * 0.3), f.b + r * 1.6);
        go(x(-w * 0.6), f.b + r * 2);
      }
    }
    beside(document.querySelector('#free .frame'));
    const end = box(document.querySelector('.hang'));
    const last = end.b - TAIL * tailScale(r) - r - 40; // leaves the same room under the tassel at every size
    go(end.cx - Math.min(120, end.w / 4), (end.t + last) / 2);
    go(end.cx, last);
    return p;
  }

  /** Centripetal Catmull-Rom through the points, sampled with running length. */
  function curve(k, edge) {
    const q = [{ x: 2 * k[0].x - k[1].x, y: 2 * k[0].y - k[1].y }, ...k, { x: k.at(-1).x, y: k.at(-1).y + 40 }], out = [];
    let len = 0;
    for (let i = 1; i < q.length - 2; i++) {
      const [a, b, c, d] = [q[i - 1], q[i], q[i + 1], q[i + 2]];
      const step = (u, v) => Math.max(1e-3, Math.sqrt(Math.hypot(u.x - v.x, u.y - v.y)));
      const t1 = step(a, b), t2 = t1 + step(b, c), t3 = t2 + step(c, d);
      const mix = (u, v, s, e, t) => ({ x: (u.x * (e - t) + v.x * (t - s)) / (e - s), y: (u.y * (e - t) + v.y * (t - s)) / (e - s) });
      for (let j = 0; j <= 48; j++) {
        if (j === 0 && i > 1) continue;
        const t = t1 + (t2 - t1) * j / 48;
        const A = mix(a, b, 0, t1, t), B = mix(b, c, t1, t2, t), C = mix(c, d, t2, t3, t);
        const P = mix(mix(A, B, 0, t2, t), mix(B, C, t1, t3, t), t1, t2, t), last = out.at(-1);
        P.x = Math.min(Math.max(P.x, edge), main.clientWidth - edge);
        if (last) len += Math.hypot(P.x - last.x, P.y - last.y);
        out.push({ ...P, s: len, f: b.f && c.f });
      }
    }
    return out;
  }

  const draw = (layer, pts, width) => {
    let d = '', open = false;
    for (let i = 0; i < pts.length; i++) {
      const mine = pts[i].f === (layer === front);
      if (mine || (i && open)) d += `${open ? 'L' : 'M'}${pts[i].x.toFixed(1)} ${pts[i].y.toFixed(1)}`;
      open = mine;
    }
    layer.querySelector('svg')?.remove();
    layer.insertAdjacentHTML('afterbegin', `<svg width="100%" height="100%"><path d="${d}" stroke-width="${width}"/></svg>`);
  };

  const tail = (x, y, r) => {
    let threads = '';
    for (let i = 0; i < 15; i++) {
      const f = i / 14 - 0.5, n = 72 * (0.88 + 0.12 * Math.cos(i * 1.7));
      threads += `<path d="M0 74Q${Math.sin(f * 0.15) * 36} 110 ${Math.sin(f * 0.42) * n} ${74 + Math.cos(f * 0.42) * n}"/>`;
    }
    back.querySelector('svg').insertAdjacentHTML('beforeend',
      `<g transform="translate(${x} ${y + r}) scale(${tailScale(r)})"><path d="M0 0V74" class="cord"/><path d="M-12 0Q0 -6 12 0L8 50Q0 60 -8 50Z" class="imame"/><g class="tassel">${threads}</g><circle cy="74" r="7.5" class="knot"/></g>`);
  };

  function layout() {
    let r = narrow.matches ? 15 : 26, pts;
    // The size follows from the spacing and the route follows from the size, so settle it in two rounds.
    for (let i = 0; i < 2; i++) {
      pts = curve(route(r), r + 3);
      r = Math.min(narrow.matches ? 16 : 32, Math.max(13, 0.3 * pts.at(-1).s / COUNT));
    }
    pts = curve(route(r), r + 3);
    const gap = pts.at(-1).s / (COUNT - 1);
    draw(back, pts, Math.max(1.5, r / 13));
    draw(front, pts, Math.max(1.5, r / 13));
    let i = 0;
    beads.forEach((b, n) => {
      const s = gap * n;
      while (i < pts.length - 2 && pts[i + 1].s < s) i++;
      const u = pts[i], v = pts[i + 1], k = Math.min(1, (s - u.s) / (v.s - u.s || 1));
      b.x = u.x + (v.x - u.x) * k; b.y = u.y + (v.y - u.y) * k; b.r = r;
      // A bead the front string touches belongs in front too, or the string would be drawn across it.
      b.layer = pts.some((p) => p.f && Math.abs(p.s - s) < r + 2) ? 'front' : 'back';
      b.el.style.cssText = `width:${2 * r}px;height:${2 * r}px;transform:translate(${b.x - r}px,${b.y - r}px)`;
      const home = b.layer === 'front' ? front : back;
      if (b.el.parentNode !== home) home.append(b.el);
    });
    tail(pts.at(-1).x, pts.at(-1).y, r);
    light();
  }

  let waiting = false;
  function light() {
    waiting = false;
    const line = still.matches ? Infinity : innerHeight * 0.62 - main.getBoundingClientRect().top;
    for (const b of beads) {
      const on = b.y < line;
      if (on !== b.on) { b.on = on; b.el.classList.toggle('on', on); }
    }
  }
  const soon = () => { if (!waiting) { waiting = true; requestAnimationFrame(light); } };

  let stone = 'kehribar';
  async function setStone(name) {
    const src = document.querySelector(`input[name="stone"][value="${name}"]`).parentNode.querySelector('img').getAttribute('src');
    const img = new Image();
    img.src = src;
    try { await img.decode(); } catch { // could not be loaded: keep the beads and the choice as they were
      document.querySelector(`input[name="stone"][value="${stone}"]`).checked = true;
      return;
    }
    if (document.querySelector('input[name="stone"]:checked').value !== name) return; // another one was picked meanwhile
    stone = name;
    for (const b of beads) b.el.lastChild.src = src;
    for (const b of document.querySelectorAll('.b .lit')) b.setAttribute('href', src);
  }

  window.rope = { beads, layout, setStone };
  addEventListener('scroll', soon, { passive: true });
  still.addEventListener('change', light);
  new ResizeObserver(layout).observe(main);
  document.fonts.ready.then(layout);
  document.querySelector('.pick').addEventListener('change', (e) => setStone(e.target.value));
  const picked = document.querySelector('input[name="stone"]:checked'); // the browser may restore an earlier choice
  if (picked.value !== 'kehribar') setStone(picked.value);
})();
