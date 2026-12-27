# mdn-web-docs — service worker cache api pwa offline fetch event

- Category: Web_Frontend_TS_MDN
- Library ID: /mdn/content
- Source: Context7 MCP

### Cache assets during service worker install and serve responses on fetch

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/cachestorage/index.md

Pre-caches static assets during the service worker `install` event with `caches.open()` and `cache.addAll()`. In the `fetch` event, matches requests against the cache and falls back to network fetching, cloning, and caching new responses.

```javascript
self.addEventListener("install", (event) => {
  event.waitUntil(
    caches
      .open("v1")
      .then((cache) =>
        cache.addAll([
          "/",
          "/index.html",
          "/style.css",
          "/app.js",
          "/image-list.js",
          "/star-wars-logo.jpg",
          "/gallery/bountyHunters.jpg",
          "/gallery/myLittleVader.jpg",
          "/gallery/snowTroopers.jpg",
        ]),
      ),
  );
});

self.addEventListener("fetch", (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      // caches.match() always resolves
      // but in case of success response will have value
      if (response !== undefined) {
        return response;
      }
      return fetch(event.request)
        .then((response) => {
          // response may be used only once
          // we need to save clone to put one copy in cache
          // and serve second one
          let responseClone = response.clone();

          caches
            .open("v1")
            .then((cache) => cache.put(event.request, responseClone));
          return response;
        })
        .catch(() => caches.match("/gallery/myLittleVader.jpg"));
    }),
  );
});
```

--------------------------------

### Respond to fetch events with cached or network responses in a service worker

Source: https://github.com/mdn/content/blob/main/files/en-us/learn_web_development/extensions/client-side_apis/client-side_storage/index.md

Add this listener to a service worker to intercept network requests. It logs the requested URL and responds with a cached match if available, otherwise fetches from the network. Requires the service worker to be registered and installed with assets cached.

```javascript
self.addEventListener("fetch", (e) => {
  console.log(e.request.url);
  e.respondWith(
    caches.match(e.request).then((response) => response || fetch(e.request)),
  );
});
```

--------------------------------

### Match requests in a service worker fetch event

Source: https://github.com/mdn/content/blob/main/files/en-us/web/api/cachestorage/match/index.md

Intercepts fetch events to check for cached responses using caches.match(). If not cached, it fetches the resource from the network, stores a clone in the v1 cache, and falls back to a cached fallback asset if the network request fails.

```javascript
self.addEventListener("fetch", (event) => {
  event.respondWith(
    caches.match(event.request).then((response) => {
      // caches.match() always resolves
      // but in case of success response will have value
      if (response !== undefined) {
        return response;
      }
      return fetch(event.request)
        .then((response) => {
          // response may be used only once
          // we need to save clone to put one copy in cache
          // and serve second one
          let responseClone = response.clone();

          caches
            .open("v1")
            .then((cache) => cache.put(event.request, responseClone));
          return response;
        })
        .catch(() => caches.match("/gallery/myLittleVader.jpg"));
    }),
  );
});
```

--------------------------------

### Offline caching in a service worker (cache-first fetch handler)

Source: https://github.com/mdn/content/blob/main/files/en-us/web/progressive_web_apps/tutorials/js13kgames/offline_service_workers/index.md

From the js13kGames PWA tutorial: the service worker's fetch handler serves cached responses when the PWA is offline; if a resource isn't in the Cache API yet, it fetches it from the network, stores a clone in the cache for next time, and returns it. This is the core pattern for PWA offline support via service worker caching.

```javascript
self.addEventListener("fetch", (e) => {
  e.respondWith(
    (async () => {
      const r = await caches.match(e.request);
      console.log(`[Service Worker] Fetching resource: ${e.request.url}`);
      if (r) {
        return r;
      }
      const response = await fetch(e.request);
      const cache = await caches.open(cacheName);
      console.log(`[Service Worker] Caching new resource: ${e.request.url}`);
      cache.put(e.request, response.clone());
      return response;
    })(),
  );
});
```

--------------------------------

### PWA service worker: install, activate, fetch, caching, and offline support

Source: https://github.com/mdn/content/blob/main/files/en-us/web/progressive_web_apps/tutorials/cycletracker/service_workers/index.md

The complete sw.js from MDN's CycleTracker PWA tutorial. On install it opens a versioned cache and caches the app's static resources; on activate it deletes stale caches and claims clients; on fetch it intercepts requests and serves cached responses (falling back to the cached home page for navigations, and a 404 otherwise), so the installed PWA works fully offline.

```javascript
// The version of the cache.
const VERSION = "v1";

// The name of the cache
const CACHE_NAME = `period-tracker-${VERSION}`;

// The static resources that the app needs to function.
const APP_STATIC_RESOURCES = [
  "./",
  "./index.html",
  "./app.js",
  "./style.css",
  "./icons/wheel.svg",
];

// On install, cache the static resources
self.addEventListener("install", (event) => {
  event.waitUntil(
    (async () => {
      const cache = await caches.open(CACHE_NAME);
      cache.addAll(APP_STATIC_RESOURCES);
    })(),
  );
});

// delete old caches on activate
self.addEventListener("activate", (event) => {
  event.waitUntil(
    (async () => {
      const names = await caches.keys();
      await Promise.all(
        names.map((name) => {
          if (name !== CACHE_NAME) {
            return caches.delete(name);
          }
          return undefined;
        }),
      );
      await clients.claim();
    })(),
  );
});

// On fetch, intercept server requests
// and respond with cached responses instead of going to network
self.addEventListener("fetch", (event) => {
  // As a single page app, direct app to always go to cached home page.
  if (event.request.mode === "navigate") {
    event.respondWith(caches.match("./"));
    return;
  }

  // For all other requests, go to the cache first, and then the network.
  event.respondWith(
    (async () => {
      const cache = await caches.open(CACHE_NAME);
      const cachedResponse = await cache.match(event.request.url);
      if (cachedResponse) {
        // Return the cached response if it's available.
        return cachedResponse;
      }
      // If resource isn't in the cache, return a 404.
      return new Response(null, { status: 404 });
    })(),
  );
});
```
