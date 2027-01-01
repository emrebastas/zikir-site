// Paste into the console of the local page. Opens every language at every width and measures the string, with its beads both
// at rest and pulled: beads over text, outside the page or touching, its tightest turn, and where the tassel hangs.
window.checkRope = async (langs = ['', 'tr/', 'fr/', 'id/'], sizes = [[320, 640], [375, 812], [768, 1024], [1024, 768], [1440, 900]], zoom = 1) => {
  const wait = (ms) => new Promise((r) => setTimeout(r, ms)), out = [];
  for (const lang of langs) for (const [w, h] of sizes) {
    const f = document.createElement('iframe');
    f.style.cssText = `position:fixed;left:0;top:0;width:${w}px;height:${h}px;border:0;opacity:0;pointer-events:none`;
    f.src = `/${lang}`;
    document.body.append(f);
    await new Promise((r) => { f.onload = r; });
    for (let i = 0; i < 4 && !f.contentWindow.rope?.beads[0].at.length; i++) { // the small local server sometimes drops a file
      await wait(300);
      if (!f.contentWindow.rope) { f.contentWindow.location.reload(); await new Promise((r) => { f.onload = r; }); }
    }
    const win = f.contentWindow, d = f.contentDocument;
    await d.fonts.ready;
    if (zoom !== 1) for (const el of d.querySelectorAll('h1,h2,h3,p,li,label span')) el.style.fontSize = `${parseFloat(win.getComputedStyle(el).fontSize) * zoom}px`;
    await wait(zoom === 1 ? 300 : 1500); // a background tab resizes late
    const top = d.querySelector('main').getBoundingClientRect(), beads = win.rope.beads, text = [];
    const walk = d.createTreeWalker(d.querySelector('main'), NodeFilter.SHOW_TEXT);
    while (walk.nextNode()) {
      if (!walk.currentNode.data.trim() || walk.currentNode.parentElement.closest('legend, .said, noscript')) continue;
      const g = d.createRange(); g.selectNodeContents(walk.currentNode);
      for (const r of g.getClientRects()) text.push([r, walk.currentNode.data.trim().slice(0, 24)]);
    }
    const hits = (b, r, bottom = r.bottom) => {
      const x = b.x + top.left, y = b.y + top.top;
      return Math.hypot(x - Math.min(Math.max(x, r.left), r.right), y - Math.min(Math.max(y, r.top), bottom)) < b.r - 1;
    };
    const over = [...new Set(beads.flatMap((b) => b.at.flatMap((q) => text.filter(([r]) => hits({ ...q, r: b.r + 3 }, r)).map((t) => t[1]))))];
    const path = win.rope.path, k = 6; let bend = 1e9; // the tightest turn of the string, as a radius
    for (let i = k; i < path.length - k; i++) {
      const [p, q, r] = [path[i - k], path[i], path[i + k]], A = Math.hypot(q.x - p.x, q.y - p.y), B = Math.hypot(r.x - q.x, r.y - q.y), C = Math.hypot(r.x - p.x, r.y - p.y);
      const area = Math.abs((q.x - p.x) * (r.y - p.y) - (q.y - p.y) * (r.x - p.x)); if (area > 1e-6) bend = Math.min(bend, A * B * C / (2 * area));
    }
    const tail = d.querySelector('.rope .tail'), mid = tail.offsetLeft + tail.offsetWidth / 2, h2 = d.querySelector('#closing h2').getBoundingClientRect();
    out.push([lang || 'en/', w, 'beads', beads.length, 'd', Math.round(beads[0].r * 2), 'overText', over.length ? over : 0,
      'outside', beads.filter((b) => b.at.some((q) => q.x < b.r || q.x > top.width - b.r)).length, 'touching', beads.filter((b, i) => i && Math.hypot(b.at[0].x - beads[i - 1].at[1].x, b.at[0].y - beads[i - 1].at[1].y) < 2 * b.r - 1).length,
      'bend', Math.round(bend), 'tassel', Math.round(h2.top - top.top - tail.offsetTop - tail.offsetHeight), 'centred', Math.round(Math.abs(mid - path.at(-1).x) + Math.abs(mid - (h2.left + h2.width / 2 - top.left))), 'scrollX', d.documentElement.scrollWidth - w].join(' '));
    f.remove();
  }
  return out;
};
