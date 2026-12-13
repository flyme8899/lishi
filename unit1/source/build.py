import base64, json, hashlib, io, os, sys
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
