const id='labstudio-v1',paths=['/','/app.webmanifest','/studio.svg'];
self.addEventListener('install',event=>event.waitUntil(caches.open(id).then(c=>c.addAll(paths)).then(()=>self.skipWaiting())));
self.addEventListener('activate',event=>event.waitUntil(self.clients.claim()));
self.addEventListener('fetch',event=>{
 const url=new URL(event.request.url);
 if(url.origin!==self.location.origin||event.request.method!=='GET')return;
 const key=url.pathname==='/index.html'?'/':url.pathname;
 if(!paths.includes(key))return;
 event.respondWith((async()=>{const c=await caches.open(id);try{
 const response=await fetch(event.request);
 if(response.ok)await c.put(key,response.clone());
 return response;
 }catch{return (await c.match(key))||Response.error()}})());
});
