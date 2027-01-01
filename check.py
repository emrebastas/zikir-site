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
    for word in ('/zikir-site', 'github.io', '—', '–'):
        if word in text: bad(f'contains {word}')

if not os.path.isfile(ROOT + '/CNAME') or read('CNAME').strip() != HOST: errors.append('CNAME: missing or wrong')

print('\n'.join(errors) or f'ok: {len(pages)} pages')
sys.exit(1 if errors else 0)
