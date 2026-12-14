/* Service worker : fonctionnement hors ligne, mise à jour au réseau quand c'est possible */
const CACHE = "multimetre-pro-v1.0";
const FICHIERS = ["./", "index.html", "style.css", "app.js", "data.json", "manifest.json", "icon.svg", "icon-192.png", "icon-512.png", "notice-multimetre-pro.pdf"];
self.addEventListener("install", e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(FICHIERS)).then(() => self.skipWaiting())); });
self.addEventListener("activate", e => { e.waitUntil(caches.keys().then(k => Promise.all(k.filter(x => x !== CACHE).map(x => caches.delete(x)))).then(() => self.clients.claim())); });
self.addEventListener("fetch", e => {
  if (e.request.method !== "GET") return;
  e.respondWith(fetch(e.request).then(r => { const copie = r.clone(); caches.open(CACHE).then(c => c.put(e.request, copie)); return r; })
    .catch(() => caches.match(e.request).then(r => r || caches.match("index.html"))));
});
