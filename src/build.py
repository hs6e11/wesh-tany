import gzip, re, os, base64, subprocess, glob
os.makedirs('f', exist_ok=True)
names = ['rakkas-ar', 'rakkas-la', 'readex-ar', 'readex-la']
if not os.path.exists('f/readex-la.woff2'):
    found = re.findall(r'data:font/woff2;base64,([A-Za-z0-9+/=]+)', open('index.html').read())[:4]
    for n, d in zip(names, found):
        open('f/' + n + '.woff2', 'wb').write(base64.b64decode(d))
for k, v in {'home': 'index.html', 'admin': 'admin/index.html', 'track': 't/index.html', 'crew': 'p/index.html', 'sup': 'sup/index.html'}.items():
    os.makedirs(os.path.dirname(v) or '.', exist_ok=True)
    parts = sorted(glob.glob('src/' + k + '.part*'))
    data = b''.join(open(x, 'rb').read() for x in parts) if parts else open('src/' + k + '.gz', 'rb').read()
    open(v, 'wb').write(gzip.decompress(data))
if os.path.exists('src/og.jpg'):
    open('og.jpg', 'wb').write(open('src/og.jpg', 'rb').read())
    subprocess.run(['git', 'add', 'og.jpg'], check=True)
subprocess.run(['git', 'add', 'f', 'admin', 't', 'sup', 'p'], check=True)
