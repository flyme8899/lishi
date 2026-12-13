#!/usr/bin/env python3
"""Rebuild single-file index.html from page.html + tex/ + assets.json."""
import json, os, base64, hashlib
HERE = os.path.dirname(os.path.abspath(__file__))
page = open(os.path.join(HERE, "page.html"), encoding="utf-8").read()
meta = json.load(open(os.path.join(HERE, "assets.json"), encoding="utf-8"))
for a in meta["assets"]:
    raw = open(os.path.join(HERE, "tex", a["file"]), "rb").read()
    page = page.replace(a["tok"], "data:image/%s;base64,%s" % (a["mime"], base64.b64encode(raw).decode()))
out = os.path.join(HERE, "..", "index.html")
open(out, "w", encoding="utf-8").write(page)
sha = hashlib.sha256(page.encode("utf-8")).hexdigest()
print("built", out, len(page.encode("utf-8")), "sha256", sha)
if meta.get("source_sha256") and sha != meta["source_sha256"]:
    raise SystemExit("hash mismatch: rebuilt file differs from recorded source")
