const CACHE_NAME = 'laporan-pkl-v2';
const ASSETS_TO_CACHE = [
  '/',
  '/static/manifest.json',
  '/assets/Guide-1.jpg',
  '/assets/Guide-2.jpg'
];

self.addEventListener('install', (e) => {
  e.waitUntil(
    caches.open(CACHE_NAME).then((cache) => cache.addAll(ASSETS_TO_CACHE)),
  );
});

self.addEventListener('activate', (e) => {
  e.waitUntil(
    caches.keys().then((keys) => {
      return Promise.all(keys.map((key) => {
        if (key !== CACHE_NAME) return caches.delete(key);
      }));
    })
  );
});

self.addEventListener('fetch', (e) => {
  e.respondWith(
    caches.match(e.request).then((response) => {
      return response || fetch(e.request).catch(() => {
        // Fallback or just let it fail if not in cache/network
      });
    }),
  );
});
