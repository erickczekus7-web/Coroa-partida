// compacta GLB sem mudar o desenho: malha em meshopt + texturas em WebP.  uso: node compacta.mjs entrada.glb saida.glb  (npm i sharp meshoptimizer)
import fs from 'fs';import zlib from 'zlib';import sharp from 'sharp';import {MeshoptEncoder as E} from 'meshoptimizer';await E.ready;
const [,,ent,sai]=process.argv,b=fs.readFileSync(ent),pronto=b[0]==31&&b[1]==139&&(ent==sai||fs.copyFileSync(ent,sai),process.exit()),n=b.readUInt32LE(12),j=JSON.parse(b.subarray(20,20+n)),bin=b.subarray(28+n);
if((j.extensionsUsed||[]).includes('EXT_meshopt_compression')){if(ent!=sai)fs.copyFileSync(ent,sai);process.exit()}
const CT={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},NC={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16};
const bv=j.bufferViews.map(v=>Buffer.from(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength))),uso=bv.map(()=>[]);j.accessors.forEach((a,i)=>uso[a.bufferView].push(i));
const pap={};for(const m of j.meshes)for(const p of m.primitives){pap[p.indices]='i';for(const k in p.attributes)pap[p.attributes[k]]=k}
const arr=i=>{const a=j.accessors[i],v=bv[a.bufferView];return new CT[a.componentType](v.buffer,v.byteOffset,v.byteLength/CT[a.componentType].BYTES_PER_ELEMENT)};
for(let i=0;i<bv.length;i++){const c=Buffer.alloc(bv[i].length);bv[i].copy(c);const u=new Uint8Array(c.length);u.set(c);bv[i]=Buffer.from(u.buffer)}
// vértices na ordem em que os triângulos os usam (a ordem dos triângulos não muda)
for(const m of j.meshes)for(const p of m.primitives){
  const ats=Object.values(p.attributes);if(p.indices==null||[p.indices,...ats].some(i=>uso[j.accessors[i].bufferView].length>1||j.accessors[i].byteOffset))continue;
  const I=arr(p.indices),N=j.accessors[ats[0]].count,mp=new Int32Array(N).fill(-1);let q=0;for(let k=0;k<I.length;k++){if(mp[I[k]]<0)mp[I[k]]=q++;I[k]=mp[I[k]]}for(let k=0;k<N;k++)if(mp[k]<0)mp[k]=q++;
  for(const i of ats){const v=bv[j.accessors[i].bufferView],s=v.length/N,o=Buffer.from(v);for(let k=0;k<N;k++)o.copy(v,mp[k]*s,k*s,k*s+s)}}
const arred=(A,q)=>{for(let k=0;k<A.length;k++)A[k]=Math.round(A[k]*q)/q};
j.accessors.forEach((a,i)=>{const k=pap[i];if(k=='POSITION'&&a.componentType==5126){arred(arr(i),8192);const A=arr(i),mn=[9e9,9e9,9e9],mx=[-9e9,-9e9,-9e9];for(let t=0;t<A.length;t++){mn[t%3]=Math.min(mn[t%3],A[t]);mx[t%3]=Math.max(mx[t%3],A[t])}a.min=mn;a.max=mx}
  if(k&&k.startsWith('TEXCOORD')&&a.componentType==5126)arred(arr(i),16384);
  if(k&&k.startsWith('COLOR')&&a.componentType==5123){const A=arr(i);for(let t=0;t<A.length;t++)A[t]=Math.min(65535,Math.round(A[t]/64)*64)}
  if(!k&&a.componentType==5126&&a.type=='VEC4')arred(arr(i),65536)});
const im=new Set((j.images||[]).map(x=>x.bufferView)),nm=new Set();(j.materials||[]).forEach(m=>m.normalTexture&&nm.add(j.textures[m.normalTexture.index].source));
const saida=[];let o=0,fb=0;const poe=x=>{const r=o;saida.push(x);o+=x.length;const p=-o&3;if(p){saida.push(Buffer.alloc(p));o+=p}return r};
for(let i=0;i<bv.length;i++){const v=j.bufferViews[i];
  if(im.has(i)){const g=j.images.findIndex(x=>x.bufferView==i);let w=await sharp(bv[i]).webp({quality:nm.has(g)?84:86,smartSubsample:true,effort:6}).toBuffer();if(w.length<bv[i].length)j.images[g].mimeType='image/webp';else w=bv[i];v.byteOffset=poe(w);v.byteLength=w.length;v.buffer=0;continue}
  const a=uso[i].length==1&&j.accessors[uso[i][0]];let ok=0;
  if(a){const s=v.byteStride||CT[a.componentType].BYTES_PER_ELEMENT*NC[a.type],tri=pap[uso[i][0]]=='i',L=a.count*s;
    if(tri?(a.count%3==0&&s>1):(s%4==0&&s<=256)){const x=Buffer.from(E.encodeGltfBuffer(new Uint8Array(bv[i].subarray(0,L)),a.count,s,tri?'TRIANGLES':'ATTRIBUTES'));
      if(x.length<L){v.extensions={EXT_meshopt_compression:{buffer:0,byteOffset:poe(x),byteLength:x.length,byteStride:s,count:a.count,mode:tri?'TRIANGLES':'ATTRIBUTES'}};v.buffer=1;v.byteOffset=fb;v.byteLength=L;fb+=L+(-L&3);ok=1}}}
  if(!ok){v.byteOffset=poe(bv[i]);v.byteLength=bv[i].length;v.buffer=0}}
j.buffers=[{byteLength:o},{byteLength:fb,extensions:{EXT_meshopt_compression:{fallback:true}}}];for(const k of['extensionsUsed','extensionsRequired'])j[k]=[...new Set([...(j[k]||[]),'EXT_meshopt_compression'])];
let J=Buffer.from(JSON.stringify(j));J=Buffer.concat([J,Buffer.alloc(-J.length&3,32)]);const B=Buffer.concat(saida),h=Buffer.alloc(20),h2=Buffer.alloc(8);h.writeUInt32LE(0x46546c67,0);h.writeUInt32LE(2,4);h.writeUInt32LE(28+J.length+B.length,8);h.writeUInt32LE(J.length,12);h.writeUInt32LE(0x4e4f534a,16);h2.writeUInt32LE(B.length,0);h2.writeUInt32LE(0x4e4942,4);
const z=zlib.gzipSync(Buffer.concat([h,J,h2,B]),{level:9});fs.writeFileSync(sai,z);console.log(sai.split('/').pop(),(b.length/1e6).toFixed(2),'->',(z.length/1e6).toFixed(2));
