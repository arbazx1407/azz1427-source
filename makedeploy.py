"""Build the deploy/ folder: single-file app + PWA (installable, offline cache)."""
import base64, json, os, shutil
from PIL import Image

HERE = os.path.dirname(os.path.abspath(__file__))
DEP = os.path.join(HERE, "deploy")
os.makedirs(DEP, exist_ok=True)

html = open(os.path.join(HERE, "Azz1427-single.html"), encoding="utf-8").read()
pwa = ('<link rel="manifest" href="manifest.webmanifest">\n'
       '<meta name="theme-color" content="#060b1e">\n'
       '<meta name="mobile-web-app-capable" content="yes">\n'
       '<meta name="apple-mobile-web-app-capable" content="yes">\n'
       '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n'
       '<link rel="apple-touch-icon" href="icon-192.png">\n'
       '<script>if("serviceWorker" in navigator){window.addEventListener("load",function(){'
       'navigator.serviceWorker.register("sw.js").catch(function(){})});}</script>\n')
assert "</head>" in html
html = html.replace("</head>", pwa + "</head>", 1)
open(os.path.join(DEP, "index.html"), "w", encoding="utf-8").write(html)

manifest = {
    "name": "Azz1427 \u00b7 Physics Class 11 HY 2026-27",
    "short_name": "Azz1427",
    "description": "RBSE Class 11 Physics half-yearly mission deck: 309 solved questions, mind maps, spaced review. Fully offline.",
    "start_url": "./",
    "scope": "./",
    "display": "standalone",
    "orientation": "portrait",
    "background_color": "#060b1e",
    "theme_color": "#060b1e",
    "icons": [
        {"src": "icon-192.png", "sizes": "192x192", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png"},
        {"src": "icon-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"},
    ],
}
open(os.path.join(DEP, "manifest.webmanifest"), "w", encoding="utf-8").write(json.dumps(manifest, indent=1))

import hashlib
TAG = hashlib.md5(html.encode("utf-8")).hexdigest()[:8]
sw = '''var CACHE = "azz1427-v3-__TAG__";
var CORE = ["./", "index.html", "manifest.webmanifest", "icon-192.png", "icon-512.png"];
self.addEventListener("install", function (e) {
  e.waitUntil(caches.open(CACHE).then(function (c) { return c.addAll(CORE); }).then(function () { return self.skipWaiting(); }));
});
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (ks) {
    return Promise.all(ks.map(function (k) { if (k !== CACHE) return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener("fetch", function (e) {
  if (e.request.method !== "GET") return;
  var u = new URL(e.request.url);
  if (u.origin !== location.origin) return;
  e.respondWith(caches.match(e.request).then(function (hit) {
    return hit || fetch(e.request).then(function (res) {
      var cp = res.clone();
      caches.open(CACHE).then(function (c) { c.put(e.request, cp); });
      return res;
    }).catch(function () { return caches.match("index.html"); });
  }));
});
'''
open(os.path.join(DEP, "sw.js"), "w", encoding="utf-8").write(sw.replace("__TAG__", TAG))

mark = Image.open(os.path.join(HERE, "assets", "logo_mark.png")).convert("RGBA")
for size in (192, 512):
    bg = Image.new("RGBA", (size, size), (10, 18, 48, 255))
    m = mark.resize((int(size * 0.68), int(size * 0.68)), Image.LANCZOS)
    bg.paste(m, ((size - m.width) // 2, (size - m.height) // 2), m)
    bg.save(os.path.join(DEP, "icon-%d.png" % size), optimize=True)
print("deploy ready:", sorted(os.listdir(DEP)))
