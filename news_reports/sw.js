// Never intercept the KhwajAI homepage or unrelated network requests.
const root = self.registration.scope
const cacheName = '60smart-reader-v1'
self.addEventListener('install', e => e.waitUntil(self.skipWaiting()))
self.addEventListener('activate', e => e.waitUntil(self.clients.claim()))
self.addEventListener('fetch', e => {
 const url = new URL(e.request.url)
 if (e.request.mode !== 'navigate' || ![root,root+'index.html'].includes(url.origin+url.pathname)) return
 const response = fetch(e.request,{cache:'no-store'})
 e.waitUntil(response.then(async res=>{
  if(res.ok && res.headers.get('content-type')?.includes('text/html')){
    const copy=res.clone()
    await (await caches.open(cacheName)).put(root,copy)
  }
 }).catch(()=>{}))
 e.respondWith(response.catch(async()=>await caches.match(root) ||
  new Response('Open 60Smart online to load the news.',{headers:{'Content-Type':'text/plain'}})))
})
