// Magyar Kaland offline cache (5cb54beb70)
const CACHE = "mk-5cb54beb70";
const SHELL = ["./", "index.html", "app.js?v=5cb54beb70", "manifest.webmanifest", "icons/icon-180.png", "icons/icon-192.png", "icons/icon-512.png", "packs/index.json?v=162af076b3", "packs/pics.json", "assets/node_modules/@expo-google-fonts/baloo-2/400Regular/Baloo2_400Regular.20f6d0043a8ab7fd4a6466f6f6611685.ttf", "assets/node_modules/@expo-google-fonts/baloo-2/500Medium/Baloo2_500Medium.cf867a5944fb838010f772a139620a75.ttf", "assets/node_modules/@expo-google-fonts/baloo-2/600SemiBold/Baloo2_600SemiBold.61e1563819bc0ab5fc68673fc4909c99.ttf", "assets/node_modules/@expo-google-fonts/baloo-2/700Bold/Baloo2_700Bold.f57ab981c1dec25a04bea3cce20ea18c.ttf", "assets/node_modules/@expo-google-fonts/baloo-2/800ExtraBold/Baloo2_800ExtraBold.15e8199eb1b3d423d8642f1837b3a9c4.ttf"];
self.addEventListener("install", (e) => { e.waitUntil(caches.open(CACHE).then((c) => c.addAll(SHELL)).then(() => self.skipWaiting())); });
self.addEventListener("activate", (e) => {
  // Lesson sound packs are named by their content, so the ones already downloaded stay valid: carry them into
  // the new cache instead of downloading every chapter again after each update.
  e.waitUntil((async () => {
    const fresh = await caches.open(CACHE);
    for (const k of await caches.keys()) {
      if (k === CACHE) continue;
      try {
        const old = await caches.open(k);
        for (const req of await old.keys()) {
          if (!/\/packs\/lf-ch\d+-[0-9a-f]+\.mp3$/.test(req.url) || (await fresh.match(req))) continue;
          const res = await old.match(req);
          if (res) await fresh.put(req, res);
        }
      } catch (err) {}
      await caches.delete(k);
    }
    await self.clients.claim();
  })());
});
self.addEventListener("fetch", (e) => {
  if (e.request.method !== "GET") return;
  // The page's own "is there a new version?" check must reach the network and must not fill the cache.
  if (e.request.url.indexOf("nocache=") >= 0) return;
  // The start page goes to the network first so a new version shows on the next open; offline it comes from the cache.
  if (e.request.mode === "navigate") {
    e.respondWith(fetch(e.request).then((res) => { const copy = res.clone(); caches.open(CACHE).then((c) => c.put("./", copy)); return res; })
      .catch(() => caches.match("./")));
    return;
  }
  e.respondWith(caches.match(e.request).then((hit) => hit || fetch(e.request).then((res) => {
    if (res.ok && new URL(e.request.url).origin === location.origin) { const copy = res.clone(); caches.open(CACHE).then((c) => c.put(e.request, copy)); }
    return res;
  })));
});
