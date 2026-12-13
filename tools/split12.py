import re, os, json, hashlib, shutil, base64
from pathlib import Path

pat = re.compile(r'data:image/jpeg;base64,([A-Za-z0-9+/=]+)')
BUILD = '''import base64, json, hashlib, io, os, sys
here = os.path.dirname(os.path.abspath(__file__))
meta = json.load(io.open(os.path.join(here, 'assets.json'), encoding='utf-8'))
page = io.open(os.path.join(here, 'page.html'), encoding='utf-8').read()
for a in meta['assets']:
    data = io.open(os.path.join(here, a['file']), 'rb').read()
    enc = base64.b64encode(data).decode()
    page = page.replace(a['tok'], 'data:%s;base64,%s' % (a['mime'], enc))
out = page.encode('utf-8')
sha = hashlib.sha256(out).hexdigest()
if sha != meta['source_sha256']:
    sys.exit('hash mismatch: %s != %s' % (sha, meta['source_sha256']))
dst = os.path.join(here, '..', 'index.html')
io.open(dst, 'wb').write(out)
print('built', dst, len(out), sha)
'''

for n in ('1', '2'):
    src = Path('unit%s/index.html' % n)
    if not src.exists():
        print('unit%s: index.html already removed, skip' % n)
        continue
    html = src.read_text(encoding='utf-8')
    ms = list(pat.finditer(html))
    shutil.rmtree('unit%s/source' % n, ignore_errors=True)
    tex = Path('unit%s/source/tex' % n)
    tex.mkdir(parents=True)
    files = {}
    assets = []
    toks = {}
    out = []
    last = 0
    for m in ms:
        raw = base64.b64decode(m.group(1))
        h = hashlib.sha256(raw).hexdigest()
        if h not in files:
            fn = 'p%03d.jpg' % (len(files) + 1)
            files[h] = fn
            tex.joinpath(fn).write_bytes(raw)
            assets.append({'tok': '@@TEX%s@@' % fn[1:4], 'file': 'tex/' + fn, 'mime': 'image/jpeg', 'sha256': h})
        tok = '@@TEX%s@@' % files[h][1:4]
        out.append(html[last:m.start()])
        out.append(tok)
        last = m.end()
    out.append(html[last:])
    page = ''.join(out)
    Path('unit%s/source/page.html' % n).write_text(page, encoding='utf-8')
    meta = {'source_sha256': hashlib.sha256(html.encode('utf-8')).hexdigest(), 'assets': assets}
    Path('unit%s/source/assets.json' % n).write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding='utf-8')
    Path('unit%s/source/build.py' % n).write_text(BUILD, encoding='utf-8')
    print('unit%s: imgs=%d uniq=%d page=%d total=%d' % (n, len(ms), len(files), len(page.encode()), len(html.encode())))
    src.unlink()
