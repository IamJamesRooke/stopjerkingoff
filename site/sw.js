/* Offline reading. Pages you open are kept on this device so you can read them
   again with no connection. Nothing is sent anywhere. */
var CACHE = "sjo-v2";  // bump to clear every saved copy on the next visit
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
  // fonts, drawings, styles and scripts: show the saved copy at once, and fetch a fresh one in the background
  // so a redrawn picture with the same name shows up on the next visit
  e.respondWith(caches.open(CACHE).then(function (c) {
    return c.match(req).then(function (hit) {
      var fresh = fetch(req).then(function (res) {
        if (res.ok) c.put(req, res.clone());
        return res;
      }).catch(function () { return hit; });
      return hit || fresh;
    });
  }));
});
