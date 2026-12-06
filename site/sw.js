/* Offline reading. Pages you open are kept on this device so you can read them
   again with no connection. Nothing is sent anywhere. */
var CACHE = "sjo-v1";
self.addEventListener("install", function (e) { self.skipWaiting(); });
self.addEventListener("activate", function (e) {
  e.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }).then(function () { return self.clients.claim(); }));
});
self.addEventListener("fetch", function (e) {
  var req = e.request, url = new URL(req.url);
  if (req.method !== "GET" || url.origin !== location.origin) return;
  if (/\.(pdf|epub)$/.test(url.pathname)) return;  // big downloads go straight to the network
  if (req.mode === "navigate") {
    // pages: the newest copy when online, the saved copy when not
    e.respondWith(fetch(req).then(function (res) {
      var copy = res.clone();
      caches.open(CACHE).then(function (c) { c.put(url.pathname, copy); });
      return res;
    }).catch(function () {
      return caches.match(url.pathname).then(function (r) { return r || caches.match("/"); });
    }));
    return;
  }
  // fonts, drawings, styles and scripts: the saved copy first (their names change when they do)
  e.respondWith(caches.match(req).then(function (hit) {
    return hit || fetch(req).then(function (res) {
      if (res.ok) { var copy = res.clone(); caches.open(CACHE).then(function (c) { c.put(req, copy); }); }
      return res;
    });
  }));
});
