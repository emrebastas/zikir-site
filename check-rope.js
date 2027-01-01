// Paste into the console of the local page. Opens every language at every width and measures the string:
// beads over text, beads over the picture on a phone's screen, back beads crossed by the front string, room under the tassel, beads or content outside the page.
window.checkRope = async (langs = ['', 'tr/', 'fr/', 'id/'], sizes = [[320, 640], [375, 812], [768, 1024], [1024, 768], [1440, 900]], zoom = 1) => {
  const wait = (ms) => new Promise((r) => setTimeout(r, ms)), out = [];
  for (const lang of langs) for (const [w, h] of sizes) {
    const f = document.createElement('iframe');
    f.style.cssText = `position:fixed;left:0;top:0;width:${w}px;height:${h}px;border:0;opacity:0;pointer-events:none`;
    f.src = `/${lang}`;
    document.body.append(f);
    await new Promise((r) => { f.onload = r; });
    const win = f.contentWindow, d = f.contentDocument;
    await d.fonts.ready;
    if (zoom !== 1) for (const el of d.querySelectorAll('h1,h2,h3,p,li,label span')) el.style.fontSize = `${parseFloat(win.getComputedStyle(el).fontSize) * zoom}px`;
    await wait(zoom === 1 ? 300 : 1500); // a background tab resizes late
    const top = d.querySelector('main').getBoundingClientRect(), beads = win.rope.beads, text = [], screens = [];
    const walk = d.createTreeWalker(d.querySelector('main'), NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
      if (!walk.currentNode.data.trim() || walk.currentNode.parentElement.closest('legend, .said, noscript')) continue;
      const g = d.createRange(); g.selectNodeContents(walk.currentNode);
      for (const r of g.getClientRects()) text.push([r, walk.currentNode.data.trim().slice(0, 24)]);
    }
    for (const i of d.querySelectorAll('.phone img')) screens.push(i.getBoundingClientRect());
    const hits = (b, r, bottom = r.bottom) => {
      const x = b.x + top.left, y = b.y + top.top;
      return Math.hypot(x - Math.min(Math.max(x, r.left), r.right), y - Math.min(Math.max(y, r.top), bottom)) < b.r - 1;
    };
    const line = d.querySelector('.rope.front path'), front = [];
    for (let s = 0, n = line.getTotalLength(); s < n; s += 4) front.push(line.getPointAtLength(s));
    const crossed = beads.filter((b) => b.layer === 'back' && front.some((p) => Math.hypot(p.x - b.x, p.y - b.y) < b.r - 2)).length;
    const knot = d.querySelector('.rope .tassel').getBoundingClientRect(), tassel = Math.round(d.querySelector('#closing h2').getBoundingClientRect().top - knot.bottom);
    const over = [...new Set(beads.flatMap((b) => text.filter(([r]) => hits(b, r)).map((t) => t[1])))];
    out.push([lang || 'en/', w, 'beads', beads.length, 'd', Math.round(beads[0].r * 2), 'overText', over.length ? over : 0,
      'overScreen', beads.filter((b) => b.layer === 'front' && screens.some((r) => hits(b, r, r.bottom - r.height * 0.06))).length,
      'outside', beads.filter((b) => b.x < b.r || b.x > top.width - b.r).length, 'crossed', crossed, 'tassel', tassel, 'scrollX', d.documentElement.scrollWidth - w].join(' '));
    f.remove();
  }
  return out;
};
