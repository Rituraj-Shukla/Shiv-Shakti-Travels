# -*- coding: utf-8 -*-
"""Download every external image into assets/img/ and rewrite all HTML to use
local relative paths. Makes the site self-contained for upload."""
import re, os, sys, time, hashlib, urllib.request

ROOT = os.path.dirname(os.path.abspath(__file__))
IMGDIR = os.path.join(ROOT, "assets", "img")
os.makedirs(IMGDIR, exist_ok=True)

HOSTS = r"(?:upload\.wikimedia\.org|commons\.wikimedia\.org|images\.unsplash\.com|i\.pravatar\.cc)"
URL_RE = re.compile(r'https://' + HOSTS + r'[^"\'\s)]+')
EXTS = {"jpg", "jpeg", "png", "gif", "webp", "svg"}

import glob
html_files = glob.glob(os.path.join(ROOT, "*.html"))

# 1) collect unique URLs (as they appear in HTML, may contain &amp;)
urls = set()
for f in html_files:
    urls |= set(URL_RE.findall(open(f, encoding="utf-8").read()))

def real_url(u):
    return u.replace("&amp;", "&")

def local_name(u):
    base = real_url(u).split("?")[0].rstrip("/").split("/")[-1]
    ext = base.rsplit(".", 1)[-1].lower() if "." in base else ""
    if ext not in EXTS:
        ext = "jpg"
    return "img_%s.%s" % (hashlib.md5(real_url(u).encode()).hexdigest()[:16], ext)

def download(u, dest):
    for attempt in range(5):
        try:
            req = urllib.request.Request(real_url(u), headers={"User-Agent": "ShivShaktiBuild/1.0 (contact@shivshaktitoursandtravels.com)"})
            data = urllib.request.urlopen(req, timeout=30).read()
            open(dest, "wb").write(data)
            return len(data)
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(2 + attempt * 2); continue
            raise
    raise RuntimeError("429 give-up")

# 2) download
mapping = {}   # exact-HTML-url -> local relpath
print("Downloading %d unique images..." % len(urls))
ok = fail = 0
for i, u in enumerate(sorted(urls), 1):
    name = local_name(u)
    dest = os.path.join(IMGDIR, name)
    rel = "assets/img/" + name
    mapping[u] = rel
    if os.path.exists(dest) and os.path.getsize(dest) > 0:
        ok += 1; continue
    try:
        n = download(u, dest)
        ok += 1
        time.sleep(0.4)
        if i % 20 == 0: print("  %d/%d..." % (i, len(urls)))
    except Exception as e:
        fail += 1
        sys.stderr.write("FAIL %s: %s\n" % (u[:70], e))
        del mapping[u]   # keep remote URL if download failed

# 3) rewrite HTML (longest URLs first to avoid partial overlaps)
for f in html_files:
    h = open(f, encoding="utf-8").read()
    for u in sorted(mapping, key=len, reverse=True):
        h = h.replace(u, mapping[u])
    open(f, "w", encoding="utf-8").write(h)

print("Downloaded ok=%d fail=%d ; rewrote %d html files" % (ok, fail, len(html_files)))
print("img folder size: %.1f MB" % (sum(os.path.getsize(os.path.join(IMGDIR,x)) for x in os.listdir(IMGDIR))/1e6))
