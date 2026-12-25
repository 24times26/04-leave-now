// Opens the app without a connection. Always tries the network first, so updates arrive at once.
// Only this folder's own files; timetable, location and routing requests are never touched.
const CACHE = 'leavenow-v1';
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.add('./'))); self.skipWaiting(); });
self.addEventListener('activate', e => e.waitUntil(
  caches.keys().then(ks => Promise.all(ks.filter(k => k.startsWith('leavenow-') && k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim())));
self.addEventListener('fetch', e => {
  const u = new URL(e.request.url);
  if (e.request.method !== 'GET' || !u.href.startsWith(self.registration.scope)) return;
  const nav = e.request.mode === 'navigate', key = nav ? './' : e.request;
  e.respondWith(fetch(e.request).then(r => {
    if (r.ok) { const copy = r.clone(); e.waitUntil(caches.open(CACHE).then(c => c.put(key, copy))); }
    return r;
  }).catch(async err => { const hit = await (await caches.open(CACHE)).match(key); if (hit) return hit; throw err; }));
});
