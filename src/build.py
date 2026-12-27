import gzip,re,base64,hashlib
old = open('index.html').read()
fonts = re.findall(r'data:font/woff2;base64,[A-Za-z0-9+/=]+', old)[:4]
page = gzip.open('src/plat.gz', 'rt', encoding='utf8').read()
for n, d in zip(['rakkas-ar', 'rakkas-la', 'readex-ar', 'readex-la'], fonts):
    page = page.replace(n + '.woff2', d)
names = dict(l.split()[::1] for l in open('src/sums.txt') if l.strip())
for x in re.findall(r'data:image/[a-z]+;base64,([A-Za-z0-9+/=]+)', open('brain.html').read()):
    raw = base64.b64decode(x)
    n = names.get(hashlib.sha256(raw).hexdigest())
    if n:
        open(n, 'wb').write(raw)
open('index.html', 'w').write(page)
