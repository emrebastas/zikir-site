"""Run: python3 build.py   Writes every page of the site from content/ (EN at /, the others at /tr/, /fr/, /id/)."""
import hashlib, html, os, re

from content.home import HOME, LANGS, STONES, STOPS
from content.legal import TEXT, UI

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = 'https://amberlume.emrebastas.com'
STORE_URL = None  # the App Store page; until it is set, the page says "coming soon"
NAMES = {'en': 'English', 'tr': 'Türkçe', 'fr': 'Français', 'id': 'Bahasa Indonesia'}
SCREENS = {'close_up': 'yakin', 'home_screen': 'ana-ekran', 'prayer': 'namaz', 'adhkar': 'evrat', 'stones': 'gorunum'}


def ver(name):
    return hashlib.md5(open(os.path.join(ROOT, name), 'rb').read()).hexdigest()[:8]


def asset(name):
    return f'/{name}?v={ver(name)}'


def bead(stone):
    return asset(f'img/beads/{stone}.webp')


def art(pattern):
    """An address with {} for the stone's name; the version covers the whole folder."""
    folder = os.path.dirname(pattern)
    both = ''.join(ver(f'{folder}/{n}') for n in sorted(os.listdir(os.path.join(ROOT, folder))) if n.endswith('.webp'))
    return f'/{pattern}?v={hashlib.md5(both.encode()).hexdigest()[:8]}'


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
<a class="brand" href="{u['base']}"><img src="{asset('img/icon-180.png')}" alt="" width="40" height="40">Amberlume</a>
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


def store(c):
    """A button once the app is out; until then the same shape, without pretending to be a link."""
    return f'<p class="store"><a href="{STORE_URL}">{c["get"]}</a></p>' if STORE_URL else f'<p class="store"><span>{c["soon"]}</span></p>'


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
    return f'''<section class="stop" id="{key.replace('_', '-')}" data-side="{'start' if i % 2 else 'end'}"><div class="frame">
<div class="words"><h2>{c['h']}</h2><p class="sub">{c['sub']}</p>{body}</div>
<div class="phone"><img src="{asset(img + '-440.webp')}" srcset="{asset(img + '-440.webp')} 440w, {asset(img + '-880.webp')} 880w" sizes="(max-width: 800px) 62vw, 320px" alt="{html.escape(c['alt'])}" width="440" height="956" loading="lazy" decoding="async"></div>
</div></section>
'''


def home(lang):
    c, f = HOME[lang], HOME[lang]['free']
    beads = {'free_items': ['kehribar'] * 7, 'pro_items': ['ates', 'kaplan', 'ametist', 'yesim', 'zumrut', 'sedef', 'inci']}
    items = lambda k: ''.join(f'<li><img src="{asset(f"img/app/{b}-on.webp")}" alt="" width="26" height="26" loading="lazy"><span>{x}</span></li>' for b, x in zip(beads[k], f[k]))
    main = f'''<div class="rope" aria-hidden="true" data-glass="{art('img/string/{}.webp')}" data-solid="{art('img/beads/{}.webp')}" data-tail="{art('img/imame/{}.webp')}"></div>
<section class="hero"><div class="frame">
<div class="words"><h1>{c['h1']}</h1><p class="lead">{c['lead']}</p>{store(c)}</div>
<button class="rosary" type="button" aria-label="{c['label']}">
<span class="ar" lang="ar" dir="rtl">سُبْحَانَ اللّٰهِ</span><canvas data-art="" width="356" height="396"></canvas><span class="count"><span class="n">21</span> / 33</span><span class="how">{c['tap']}</span></button>
<p class="said" role="status"></p>
</div></section>
{''.join(stop(lang, i, k) for i, k in enumerate(STOPS))}<section id="free"><div class="frame">
<h2>{f['h']}</h2>
<div class="plans"><div class="plan"><h3>{f['free_h']}</h3><ul>{items('free_items')}</ul></div>
<div class="plan pro"><h3>{f['pro_h']}</h3><ul>{items('pro_items')}</ul><p>{f['pro_note']}</p></div></div>
<div class="stays"><h3>{f['keep_h']}</h3><p>{f['keep']}</p></div>
</div></section>
<section id="closing"><div class="frame"><div class="hang"></div><h2>{c['closing']['h']}</h2>{store(c)}</div></section>'''.replace('data-art=""', '').replace('<button class="rosary"', f'<button class="rosary" data-art="{art("img/app/{}.webp")}"')
    script = '<noscript><style>.pick, .rosary { display: none; }</style></noscript>\n' + ''.join(f'<script src="{asset(n)}"></script>\n' for n in ('sky.js', 'ring.js', 'rope.js'))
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
