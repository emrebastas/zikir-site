"""Run: python3 build.py   Writes every page of the site from content/ (EN at /, the others at /tr/, /fr/, /id/)."""
import hashlib, html, math, os, re

from content.home import HOME, LANGS, STONES, STOPS
from content.legal import TEXT, UI

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://amberlume.emrebastas.com'
STORE_URL = None  # the App Store page; until it is set, the page says "coming soon"
NAMES = {'en': 'English', 'tr': 'Türkçe', 'fr': 'Français', 'id': 'Bahasa Indonesia'}
SCREENS = {'close_up': 'yakin', 'home_screen': 'ana-ekran', 'prayer': 'namaz', 'adhkar': 'evrat', 'stones': 'gorunum'}
FRONT = ('close_up', 'prayer')  # the string passes in front of the lower edge of these phones, behind the others


def ver(name):
    return hashlib.md5(open(os.path.join(ROOT, name), 'rb').read()).hexdigest()[:8]


def asset(name):
    return f'/{name}?v={ver(name)}'


def bead(stone):
    return asset(f'img/beads/{stone}.webp')


def shell(lang, path, title, desc, main, script='', lost=False, kind='text'):
    u = UI[lang]
    here = {l: UI[l]['base'] + path for l in LANGS}
    cur = lambda l: ' aria-current="page"' if l == lang and not lost else ''
    links = ''.join(f'<a href="{u["base"]}{p}/">{u[p]}</a>' for p in ('privacy', 'terms', 'support'))
    langs = ''.join(f'<a href="{here[l]}" lang="{l}" hreflang="{l}" aria-label="{NAMES[l]}"{cur(l)}>{l.upper()}</a>' for l in LANGS)
    seo = '<meta name="robots" content="noindex">' if lost else '\n'.join(
        [f'<link rel="canonical" href="{SITE}{here[lang]}">', f'<meta property="og:url" content="{SITE}{here[lang]}">']
        + [f'<link rel="alternate" hreflang="{l}" href="{SITE}{here[l]}">' for l in LANGS]
        + [f'<link rel="alternate" hreflang="x-default" href="{SITE}{here["en"]}">'])
    return f'''<!doctype html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
{seo}
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="preload" href="/fonts/manrope.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset('styles.css')}">
<meta property="og:title" content="{html.escape(title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:image" content="{SITE}/img/og.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="apple-touch-icon" href="{asset('img/icon-180.png')}">
<meta name="theme-color" content="#04130f">
</head>
<body class="{kind}">
<a class="skip" href="#main">{u['skip']}</a>
<header class="site-header"><div class="frame">
<a class="brand" href="{u['base']}">Amberlume</a>
<nav class="langs" aria-label="{u['lang']}">{langs}</nav>
</div></header>
<main id="main">
{main}
</main>
<footer class="site-footer"><div class="frame"><div>
<nav aria-label="{u['nav']}">{links}</nav>
<p>{u['foot']}</p>
</div></div></footer>
{script}</body>
</html>
'''


def rosary():
    """33 beads on a ring that opens at the bottom, where the imame and the tassel hang."""
    cx, cy, r, gap = 250, 250, 212, 0.17
    span = 2 * math.pi - 2 * gap
    beads = ''
    for i in range(33):
        a = math.pi / 2 - gap - 0.02 - (span - 0.04) * i / 32  # from the right of the imame, upwards
        x, y = cx + r * math.cos(a), cy + r * math.sin(a)
        at = f'x="{x - 16:.1f}" y="{y - 16:.1f}" width="32" height="32"'
        beads += f'<g class="b"><image {at} href="{bead("sonuk")}"/><image class="lit" {at} href="{bead("kehribar")}"/></g>'
    threads = ''
    for i in range(15):
        f = i / 14 - 0.5
        n = 72 * (0.88 + 0.12 * math.cos(i * 1.7))
        threads += f'<path d="M250 520Q{250 + math.sin(f * .15) * 36:.1f} 556 {250 + math.sin(f * .42) * n:.1f} {520 + math.cos(f * .42) * n:.1f}"/>'
    return f'''<svg viewBox="0 0 500 600" aria-hidden="true"><defs>
<linearGradient id="imame"><stop offset="0" stop-color="#ffcf86"/><stop offset=".45" stop-color="#e08a24"/><stop offset="1" stop-color="#6a2a05"/></linearGradient>
<linearGradient id="tassel" gradientUnits="userSpaceOnUse" x1="0" y1="520" x2="0" y2="592"><stop offset="0" stop-color="#d6a05a"/><stop offset="1" stop-color="#965a28" stop-opacity=".35"/></linearGradient></defs>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#be8c50" stroke-opacity=".35" stroke-width="2"/>
<path d="M250 500V520" stroke="#be8c50" stroke-width="3"/>
<g fill="none" stroke="url(#tassel)" stroke-width="2.4" stroke-linecap="round">{threads}</g>
<circle cx="250" cy="520" r="7.5" fill="#d9a25a"/>
<path d="M238 446Q250 440 262 446L258 496Q250 506 242 496Z" fill="url(#imame)"/>
{beads}</svg>'''


def store(c):
    return f'<p class="soon"><a href="{STORE_URL}">{c["get"]}</a></p>' if STORE_URL else f'<p class="soon">{c["soon"]}</p>'


def picker(c):
    """Nine bead styles to choose from. Needs rope.js, so it is hidden when scripts are off."""
    items = ''.join(
        f'<label><input type="radio" name="stone" value="{s}"{" checked" if i == 0 else ""}>'
        f'<img src="{bead(s)}" alt="" width="40" height="40" loading="lazy"><span>{n}<small>{c["free"] if i == 0 else c["pro_tag"]}</small></span></label>'
        for i, (s, n) in enumerate(zip(STONES, c['names'])))
    return f'<div class="pick"><p>{c["body"]}</p><fieldset><legend>{c["legend"]}</legend>{items}</fieldset></div>'


def stop(lang, i, key):
    c, img = HOME[lang][key], f'img/{lang}/{SCREENS[key]}'
    body = picker(c) if key == 'stones' else f'<p>{c["body"]}</p>'
    pro = f'<p class="pro">{c["pro"]}</p>' if c['pro'] else ''
    return f'''<section class="stop" id="{key.replace('_', '-')}" data-side="{'start' if i % 2 else 'end'}" data-pass="{'front' if key in FRONT else 'back'}"><div class="frame">
<div class="words"><h2>{c['h']}</h2><p class="sub">{c['sub']}</p>{body}{pro}</div>
<div class="phone"><img src="{asset(img + '-440.webp')}" srcset="{asset(img + '-440.webp')} 440w, {asset(img + '-880.webp')} 880w" sizes="(max-width: 800px) 62vw, 320px" alt="{html.escape(c['alt'])}" width="440" height="956" loading="lazy" decoding="async"></div>
</div></section>
'''


def home(lang):
    c, f = HOME[lang], HOME[lang]['free']
    items = lambda k: ''.join(f'<li>{x}</li>' for x in f[k])
    main = f'''<div class="rope" aria-hidden="true"></div>
<section class="hero"><div class="frame">
<div class="words"><h1>{c['h1']}</h1><p class="lead">{c['lead']}</p>{store(c)}</div>
<button class="rosary" type="button" aria-label="{c['label']}">{rosary()}
<span class="inside"><span class="ar" lang="ar" dir="rtl">سُبْحَانَ اللّٰهِ</span><span class="n">0</span><span class="how">{c['tap']}</span></span></button>
<p class="said" role="status"></p>
</div></section>
{''.join(stop(lang, i, k) for i, k in enumerate(STOPS))}<section id="free"><div class="frame">
<h2>{f['h']}</h2>
<div class="plans"><div><h3>{f['free_h']}</h3><ul>{items('free_items')}</ul></div>
<div><h3>{f['pro_h']}</h3><ul>{items('pro_items')}</ul><p class="pro">{f['pro_note']}</p></div></div>
<div class="stays"><h3>{f['keep_h']}</h3><p>{f['keep']}</p></div>
</div></section>
<section id="closing"><div class="frame"><div class="hang"></div><h2>{c['closing']['h']}</h2>{store(c)}</div></section>'''
    script = '<noscript><style>.pick, .inside .n, .inside .how { display: none; } .rosary { pointer-events: none; }</style></noscript>\n' + ''.join(f'<script src="{asset(n)}"></script>\n' for n in ('count.js', 'rope.js'))
    return shell(lang, '', c['title'], c['desc'], main, script, kind='home')


def write(path, text):
    # A number stays with its word, and a name like Al-Ikhlas is not broken at its hyphen. Only visible text: markup uses spaces between numbers too.
    text = re.sub(r'>[^<]+', lambda m: re.sub(r'\b((?:[Aa]l|An|eyes|iPhone)-\w+)', r'<span class="nb">\1</span>', re.sub(r'(?<![\w.])(\d+) (?=\w)', '\\1\u00a0', m[0])), text)
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, 'w', encoding='utf-8').write(text)


for lang in LANGS:
    pre = UI[lang]['base'].lstrip('/')
    write(pre + 'index.html', home(lang))
    for page, by_lang in TEXT.items():
        title, desc, date, body = by_lang[lang]
        dated = f'<p class="date">{date}</p>' if date else ''
        write(f'{pre}{page}/index.html', shell(lang, page + '/', f'{title}: Amberlume', desc,
              f'<div class="frame"><article class="prose"><h1>{title}</h1>{dated}{body}</article></div>'))
lost = ''.join(f'<p lang="{l}">{"" if l == "en" else UI[l]["lost"] + ". "}<a href="{UI[l]["base"]}">{UI[l]["back"]}</a></p>' for l in LANGS)
write('404.html', shell('en', '', 'Page not found: Amberlume', 'Page not found', f'<div class="frame"><article class="prose"><h1>{UI["en"]["lost"]}</h1>{lost}</article></div>', lost=True))
