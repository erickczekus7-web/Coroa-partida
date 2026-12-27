// alivia a versão de batalha: junta triângulos onde não muda a silhueta.  uso: node alivia.mjs entrada.glb saida.glb TETO_DE_TRIANGULOS
import fs from 'fs';import {MeshoptSimplifier as S} from 'meshoptimizer';await S.ready;S.useExperimentalFeatures=true;
const [,,ent,sai,teto]=process.argv,b=fs.readFileSync(ent),n=b.readUInt32LE(12),j=JSON.parse(b.subarray(20,20+n)),bin=b.subarray(28+n);
const CT={5120:Int8Array,5121:Uint8Array,5122:Int16Array,5123:Uint16Array,5125:Uint32Array,5126:Float32Array},NC={SCALAR:1,VEC2:2,VEC3:3,VEC4:4,MAT4:16};
const bv=j.bufferViews.map(v=>Buffer.from(bin.subarray(v.byteOffset||0,(v.byteOffset||0)+v.byteLength)));
const arr=i=>{const a=j.accessors[i],v=bv[a.bufferView],u=new Uint8Array(v.length);u.set(v);const s=j.bufferViews[a.bufferView].byteStride,T=CT[a.componentType],q=NC[a.type];if(!s||s==q*T.BYTES_PER_ELEMENT)return new T(u.buffer,0,a.count*q);const o=new T(a.count*q);for(let k=0;k<a.count;k++)o.set(new T(u.buffer,k*s,q),k*q);return o};
const ps=j.meshes.flatMap(m=>m.primitives),tri=p=>j.accessors[p.indices].count/3,tot=ps.reduce((s,p)=>s+tri(p),0);
if(tot<=+teto){fs.copyFileSync(ent,sai);console.log(sai,tot,'ok');process.exit()}
// olhos ficam como estão; o corte sai do que é mais denso
const nome=p=>j.materials[p.material].name,fixo=p=>/olho|fogo|veneno|gema/.test(nome(p)),F=ps.filter(fixo).reduce((s,p)=>s+tri(p),0),r=(teto-F)/(tot-F);
let fim=0;const uso={};
for(const p of ps){let I=Uint32Array.from(arr(p.indices));if(!fixo(p)){
  const P=Float32Array.from(arr(p.attributes.POSITION)),Na=arr(p.attributes.NORMAL),N=P.length/3,A=new Float32Array(N*3),e=j.accessors[p.attributes.NORMAL].componentType==5126?1:j.accessors[p.attributes.NORMAL].componentType==5120?127:32767,w=Na.length/N;for(let k=0;k<N;k++)for(let c=0;c<3;c++)A[k*3+c]=Na[k*w+c]/e;
  const alvo=Math.floor(I.length*r/3)*3,[o,er]=S.simplifyWithAttributes(I,P,3,A,3,[.35,.35,.35],null,alvo,.02,[]);I=o;console.log(' ',nome(p),tri(p),'->',I.length/3,'erro',er.toFixed(4))}
  const M=new Map;const J=new Uint32Array(I.length);for(let k=0;k<I.length;k++){let v=M.get(I[k]);if(v==null)M.set(I[k],v=M.size);J[k]=v}
  const V=[...M.keys()],c=j.accessors[p.indices],T=V.length>65535?Uint32Array:Uint16Array;c.componentType=T==Uint32Array?5125:5123;c.count=J.length;bv[c.bufferView]=Buffer.from(T.from(J).buffer);
  for(const i of Object.values(p.attributes)){const a=j.accessors[i],v=bv[a.bufferView],s=j.bufferViews[a.bufferView].byteStride||CT[a.componentType].BYTES_PER_ELEMENT*NC[a.type],o=Buffer.alloc(V.length*s);V.forEach((x,k)=>v.copy(o,k*s,x*s,x*s+s));bv[a.bufferView]=o;a.count=V.length;if(a.min&&a.componentType==5126){const q=NC[a.type],X=new Float32Array(new Uint8Array(o).buffer);a.min=Array(q).fill(1e9);a.max=Array(q).fill(-1e9);for(let t=0;t<X.length;t++){a.min[t%q]=Math.min(a.min[t%q],X[t]);a.max[t%q]=Math.max(a.max[t%q],X[t])}}}
  fim+=I.length/3}
let o=0;const out=[];bv.forEach((x,i)=>{j.bufferViews[i].byteOffset=o;j.bufferViews[i].byteLength=x.length;out.push(x);o+=x.length;const q=-o&3;if(q){out.push(Buffer.alloc(q));o+=q}});j.buffers=[{byteLength:o}];
let K=Buffer.from(JSON.stringify(j));K=Buffer.concat([K,Buffer.alloc(-K.length&3,32)]);const h=Buffer.alloc(20),h2=Buffer.alloc(8);h.writeUInt32LE(0x46546c67,0);h.writeUInt32LE(2,4);h.writeUInt32LE(28+K.length+o,8);h.writeUInt32LE(K.length,12);h.writeUInt32LE(0x4e4f534a,16);h2.writeUInt32LE(o,0);h2.writeUInt32LE(0x4e4942,4);fs.writeFileSync(sai,Buffer.concat([h,K,h2,...out]));console.log(sai,tot,'->',fim);
