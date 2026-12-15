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

// The detector downloads only public model assets. Images never enter the cache.
const visionFiles=new Set([
 'https://cdn.jsdelivr.net/npm/@tensorflow/tfjs@4.22.0/dist/tf.min.js',
 'https://cdn.jsdelivr.net/npm/@tensorflow-models/coco-ssd@2.2.3/dist/coco-ssd.min.js',
 ...['model.json',...Array.from({length:5},(_,i)=>'group1-shard'+(i+1)+'of5')].map(file=>'https://storage.googleapis.com/tfjs-models/savedmodel/ssdlite_mobilenet_v2/'+file)
]);
self.addEventListener('fetch',event=>{
 const req=event.request;
 if(req.method!=='GET'||!visionFiles.has(req.url))return;
 event.respondWith((async()=>{
  const cache=await caches.open('vision-lite-v1').catch(()=>null);
  const local=await cache?.match(req);
  if(local)return local;
  const response=await fetch(req);
  if(response.ok&&cache)await cache.put(req,response.clone()).catch(()=>{});
  return response;
 })());
});
