// Página: sempre tenta a versão nova; sem internet, usa a guardada.
// Modelos e bibliotecas: guardados pelo código de conteúdo em arquivos.json; só o que mudou é baixado de novo.
const NOME='coroa-1',RAIZ=new URL('./',self.location).href;let mapa=null,arm='';
const chave=(f,h)=>RAIZ+f+'?v='+h;
async function lista(nova){const c=await caches.open(NOME),u=RAIZ+'arquivos.json';
  if(nova){try{const r=await fetch(u,{cache:'no-cache'});if(r.ok){await c.put(u,r.clone());const j=await r.json();mapa=j.arquivos;arm=j.armazem||'';
    const vale=new Set([RAIZ,u,...Object.entries(mapa).map(([f,h])=>chave(f,h))]);for(const k of await c.keys())if(!vale.has(k.url))await c.delete(k)}}catch(e){}}
  if(!mapa){const r=await c.match(u);if(r){const j=await r.json();mapa=j.arquivos;arm=j.armazem||''}}return mapa||{}}
// modelos podem morar em outra hospedagem (campo "armazem"); se ela falhar, tenta o próprio site
async function busca(f,h,k){if(arm&&f.startsWith('modelos/'))try{const r=await fetch(arm+f+'?v='+h,{mode:'cors',credentials:'omit'});if(r.ok)return r}catch(e){}return fetch(k)}
self.addEventListener('install',e=>{self.skipWaiting();e.waitUntil((async()=>{const c=await caches.open(NOME);const r=await fetch(RAIZ,{cache:'no-cache'});if(r.ok)await c.put(RAIZ,r);await lista(1)})())});
self.addEventListener('activate',e=>e.waitUntil(self.clients.claim()));
self.addEventListener('fetch',e=>{const u=new URL(e.request.url);if(e.request.method!='GET'||!u.href.startsWith(RAIZ))return;const f=u.href.slice(RAIZ.length).split(/[?#]/)[0];
  if(f==''||f=='index.html')e.respondWith((async()=>{const c=await caches.open(NOME);try{const r=await fetch(RAIZ,{cache:'no-cache'});if(r.ok){await c.put(RAIZ,r.clone());await lista(1);return r}}catch(x){}return await c.match(RAIZ)||fetch(e.request)})());
  else if(f=='arquivos.json')e.respondWith((async()=>{await lista(!mapa);return await(await caches.open(NOME)).match(RAIZ+f)||fetch(e.request)})());
  else e.respondWith((async()=>{const h=(await lista())[f];if(!h)return fetch(e.request);const c=await caches.open(NOME),k=chave(f,h),g=await c.match(k);if(g)return g;const r=await busca(f,h,k);if(r.status==200)e.waitUntil(c.put(k,r.clone()).catch(()=>{}));return r})())});
