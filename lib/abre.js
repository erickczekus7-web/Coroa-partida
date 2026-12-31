// Trabalha em segundo plano: descompacta o modelo e já entrega a geometria pronta, para o jogo não travar enquanto carrega.
importScripts('meshopt_decoder.js');
onmessage=async e=>{let[id,b]=e.data,kb=0;try{if(typeof b=='string'){const q=await fetch(b,self.AbortSignal&&AbortSignal.timeout?{signal:AbortSignal.timeout(120000)}:{});if(!q.ok)throw 0;b=await q.arrayBuffer();kb=b.byteLength/1024|0;const k=new Uint8Array(b);if(!(k[0]==31&&k[1]==139)&&k[0]!=0x67)throw 0}let r=b;const c=new Uint8Array(b);
if(c[0]==31&&c[1]==139)r=await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('gzip'))).arrayBuffer();
await MeshoptDecoder.ready;r=abre(r);postMessage([id,r,kb],r.partes||[r])}catch(x){postMessage([id,null])}};
function abre(b){const v=new DataView(b);if(v.getUint32(0,true)!=0x46546c67)return b;const X='EXT_meshopt_compression',n=v.getUint32(12,true),J=JSON.parse(new TextDecoder().decode(new Uint8Array(b,20,n))),bin=28+n;
if(!J.bufferViews||!J.bufferViews.some(w=>w.extensions&&w.extensions[X]))return b;
const partes=J.bufferViews.map(w=>{const x=w.extensions&&w.extensions[X];if(!x)return b.slice(bin+(w.byteOffset||0),bin+(w.byteOffset||0)+w.byteLength);
const r=new Uint8Array(x.count*x.byteStride);MeshoptDecoder.decodeGltfBuffer(r,x.count,x.byteStride,new Uint8Array(b,bin+(x.byteOffset||0),x.byteLength),x.mode,x.filter);return r.buffer});
const limpa=J.bufferViews.map((w,i)=>{const k={...w,buffer:0,byteOffset:0,byteLength:partes[i].byteLength};if(k.extensions){k.extensions={...k.extensions};delete k.extensions[X];if(!Object.keys(k.extensions).length)delete k.extensions}return k});
const tira=l=>{l=l&&l.filter(k=>k!=X);return l&&l.length?l:undefined};
return{partes,json:JSON.stringify({...J,bufferViews:limpa,buffers:[{byteLength:0}],extensionsUsed:tira(J.extensionsUsed),extensionsRequired:tira(J.extensionsRequired)})}}
