/* Nandi Service Worker: macht gelesene Texte offline verfügbar.
   - Seite (index.html) und version.json: zuerst Netz, sonst Zwischenspeicher (so kommen Updates sofort an).
   - data/*.json und fonts/*: zuerst Zwischenspeicher. Dateinamen enthalten einen Inhalts-Hash, ändern sich also bei jeder neuen Fassung. */
const CACHE = "nandi-v1";
const SHELL = ["./", "./index.html", "./fonts/fonts.css", "./favicon.svg", "./apple-touch-icon.png", "./manifest.webmanifest", "./icon-192.png", "./icon-512.png"];

self.addEventListener("install", e => {
  e.waitUntil(caches.open(CACHE).then(c => c.addAll(SHELL)).then(() => self.skipWaiting()));
});

self.addEventListener("activate", e => {
  e.waitUntil(caches.keys().then(keys => Promise.all(keys.filter(k => k !== CACHE).map(k => caches.delete(k))))
    .then(() => self.clients.claim()));
});

const networkFirst = async req => {
  const c = await caches.open(CACHE);
  try {
    const res = await fetch(req, { cache: "no-store" });
    if (res.ok) c.put(req.mode === "navigate" ? "./index.html" : req, res.clone());
    return res;
  } catch (err) {
    return (await c.match(req.mode === "navigate" ? "./index.html" : req, { ignoreSearch: true })) || Response.error();
  }
};

const cacheFirst = async req => {
  const c = await caches.open(CACHE);
  const hit = await c.match(req);
  if (hit) return hit;
  const res = await fetch(req);
  if (res.ok) c.put(req, res.clone());
  return res;
};

self.addEventListener("fetch", e => {
  const url = new URL(e.request.url);
  if (e.request.method !== "GET" || url.origin !== location.origin) return;
  if (/\/(data|fonts)\//.test(url.pathname)) e.respondWith(cacheFirst(e.request));
  else if (e.request.mode === "navigate" || url.pathname.endsWith("/version.json") || url.pathname.endsWith("/index.html"))
    e.respondWith(networkFirst(e.request));
});
