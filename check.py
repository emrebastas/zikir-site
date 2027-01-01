"""Run: python3 check.py   Checks the built site. Prints one line per problem and exits 1 if there is any."""
import glob, os, re, sys

ROOT = os.path.dirname(os.path.abspath(__file__))
HOST = 'amberlume.emrebastas.com'
errors = []


def read(path):
    return open(os.path.join(ROOT, path), encoding='utf-8').read()


def exists(url):
    path = url.split('#')[0].split('?')[0].lstrip('/')
    full = os.path.join(ROOT, path)
    return os.path.isfile(os.path.join(full, 'index.html') if os.path.isdir(full) else full)


pages = sorted(os.path.relpath(p, ROOT) for p in glob.glob(ROOT + '/**/*.html', recursive=True))
for page in pages:
    text = read(page)
    bad = lambda why: errors.append(f'{page}: {why}')
    for url in re.findall(r'(?:href|src)="([^"]*)"', text):
        if url.startswith('/') and not exists(url): bad(f'broken link {url}')
        if not re.match(r'/|#|https://|mailto:', url): bad(f'odd link {url}')
    for url in re.findall(r'<link rel="(?:canonical|alternate)"[^>]*href="([^"]*)"', text):
        if not url.startswith(f'https://{HOST}/'): bad(f'wrong address {url}')
    if not re.search(rf'og:image" content="https://{HOST}/img/og.jpg', text) or not exists('/img/og.jpg'): bad('og:image')
    if any('\u00a0' in tag for tag in re.findall(r'<(?!meta|title|img|button)[^>]+>', text)): bad('no-break space inside markup')
    for word in ('/zikir-site', 'github.io', '—', '–'):
        if word in text: bad(f'contains {word}')

sys.path.insert(0, ROOT)
from content.home import HOME, LANGS, STONES, STOPS
from content.legal import TEXT, UI


GLASS = ('kehribar', 'ates', 'ametist', 'yesim', 'zumrut')


def shape(v):
    if isinstance(v, dict): return {k: shape(x) for k, x in v.items() if k != 'pro'}
    return len(v) if isinstance(v, list) else type(v).__name__


for lang in LANGS:
    if shape(HOME[lang]) != shape(HOME['en']): errors.append(f'{lang}: home copy has a different shape')
    if UI[lang].keys() != UI['en'].keys(): errors.append(f'{lang}: labels differ')
    for page in TEXT:
        tags = [re.findall(r'<(?:h2|p|li|a)\b', TEXT[page][l][3]) for l in (lang, 'en')]
        if tags[0] != tags[1]: errors.append(f'{lang} {page}: structure differs from English')
    pre = UI[lang]['base'].lstrip('/')
    for page in ('', 'privacy/', 'terms/', 'support/'):
        path = pre + page + 'index.html'
        if path not in pages: errors.append(f'{path}: missing'); continue
        if len(re.findall(r'<link rel="alternate" hreflang=', read(path))) != len(LANGS) + 1: errors.append(f'{path}: hreflang')
    text = read(pre + 'index.html')
    if lang == 'tr' and re.search(r'tesbih(?!at)', text, re.I): errors.append('tr: "tesbih"')
    if lang == 'tr' and re.search(r'\bvird|evrat(?!-\d)', text, re.I): errors.append('tr: "vird" or "evrat"')
    if lang == 'en' and 'tesbihat' in text.lower(): errors.append('en: "tesbihat"')
    if lang == 'id' and 'siri' in text.lower(): errors.append('id: Siri is not offered in Indonesian')
    stops = re.findall(r'<section class="stop" id="([^"]+)" data-side="[^"]+">(.*?)</section>', text, re.S)
    if [s[0] for s in stops] != [k.replace('_', '-') for k in STOPS]: errors.append(f'{lang}: sections {[s[0] for s in stops]}')
    if 'Pro' in re.sub(r'<small>Pro</small>', '', ''.join(s[1] for s in stops)): errors.append(f'{lang}: Pro is explained only in its own section')
    for pattern in re.findall(r'data-(?:glass|solid|tail|art)="([^"]+)"', text):
        for s in STONES:
            if 'string' in pattern and s not in GLASS: continue
            for k in ('', '-on', '-off') if '/app/' in pattern else ('',):
                if not exists(pattern.replace('{}', s + k)): errors.append(f'{lang}: missing {pattern} for {s}{k}')
    lazy = re.findall(r'<img [^>]*>', text)
    for img in lazy:
        if not all(a in img for a in (' alt="', ' width="', ' height="') + (() if 'icon-180' in img else ('loading="lazy"',))): errors.append(f'{lang}: {img[:80]}')
    files = {u.split('?')[0].lstrip('/') for u in re.findall(r'/(?:img|fonts)/[^"\s]+|/[\w.]+\.(?:css|js)\?[^"]+', text)} | {'fonts/manrope.woff2', 'fonts/amiri.woff2', 'img/beads/sonuk.webp', 'img/string/kehribar.webp', 'img/imame/kehribar.webp'} | {f'img/app/kehribar{k}.webp' for k in ('', '-on', '-off')}
    files = {n for n in files if '{}' not in n}
    later = {u.split('?')[0].lstrip('/') for img in lazy for u in re.findall(r'/img/[^"\s]+', img)}
    size = lambda names: sum(os.path.getsize(os.path.join(ROOT, n)) for n in names)
    first, total = size(files - later), size(n for n in files if not n.endswith('-440.webp') and 'og.jpg' not in n)
    if first > 450_000: errors.append(f'{lang}: first screen {first} bytes')
    if total > 1_800_000: errors.append(f'{lang}: whole page {total} bytes')
    print(f'{lang}: first screen {first // 1000} KB, whole page {total // 1000} KB')

if not os.path.isfile(ROOT + '/CNAME') or read('CNAME').strip() != HOST: errors.append('CNAME: missing or wrong')

print('\n'.join(errors) or f'ok: {len(pages)} pages')
sys.exit(1 if errors else 0)
