
const CACHE_NAME = 'sistema-saude-v2';

const FILES_TO_CACHE = [
    '/static/pwa/manifest.json',
    '/static/pwa/icon-192.png',
    '/static/pwa/icon-512.png',
    '/static/style.css'
];

// Instalação e armazenamento dos arquivos estáticos
self.addEventListener('install', event => {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then(cache => cache.addAll(FILES_TO_CACHE))
    );

    self.skipWaiting();
});

// Ativação e limpeza de caches antigos
self.addEventListener('activate', event => {
    event.waitUntil(
        caches.keys().then(cacheNames => {
            return Promise.all(
                cacheNames
                    .filter(name => name !== CACHE_NAME)
                    .map(name => caches.delete(name))
            );
        })
    );

    self.clients.claim();
});

// Cache apenas para arquivos estáticos
self.addEventListener('fetch', event => {
    const request = event.request;
    const url = new URL(request.url);

    if (
        request.method === 'GET' &&
        url.origin === self.location.origin &&
        url.pathname.startsWith('/static/')
    ) {
        event.respondWith(
            caches.match(request).then(cachedResponse => {
                return cachedResponse || fetch(request);
            })
        );
    }
});
