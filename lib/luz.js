// Luz de pintura, a mesma para mapa, arena, pessoas e criaturas: luz quente e sombra fria, nuvens que passam, feixes de sol.
window.LUZ3=(()=>{const T=THREE,gL={value:new T.Vector3(1,1,1)},gS={value:new T.Vector3(1,1,1)},gK={value:new T.Vector4(0,0,0,1)},gCeu={value:new T.Vector3(.5,.7,1)},gOn={value:0};
const ruido=(()=>{const d=new Uint8Array(64*64*4);let k=7;for(let i=0;i<d.length;i++){k=k*48271%2147483647;d[i]=k>>8&255}const x=new T.DataTexture(d,64,64,T.RGBAFormat);x.wrapS=x.wrapT=T.RepeatWrapping;x.magFilter=x.minFilter=T.LinearFilter;x.needsUpdate=true;return{value:x}})(),RUI='uniform sampler2D rz;float n(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return texture2D(rz,(i+f+.5)*.015625).r;}';
const PAL={vale:[[1.09,1.03,.88],[.82,.93,1.10],[1.32,.95,.62],[.74,.68,1.08],[.88,.97,1.14],[.62,.72,1.02]],pantano:[[1.06,1.10,.86],[.66,.90,.98],[1.28,1.02,.60],[.56,.66,.96],[.80,1.08,1.10],[.42,.62,.96]],serra:[[1.02,1.02,1.04],[.80,.91,1.12],[1.34,.98,.74],[.70,.66,1.14],[.86,.98,1.22],[.54,.64,1.08]],ermos:[[1.16,.98,1.02],[.74,.70,1.14],[1.36,.86,.72],[.68,.52,1.10],[.98,.90,1.24],[.52,.46,1.06]],interior:[[1.04,1.01,.95],[.86,.84,.95],[1.04,1.01,.95],[.86,.84,.95],[1.04,.99,.93],[.80,.80,.98]]};
const CEUS=[[.46,.70,.98],[1.0,.62,.42],[.10,.16,.40]];
// nuvens e feixes: no chão a conta é por ponto; nas malhas densas é por vértice, bem mais leve
const NUV=`uniform vec4 gK;float onda(float x){x=fract(x)*2.-1.;return 4.*x*(1.-abs(x));}
vec2 nuv(vec2 w){vec2 d=w+vec2(gK.z*.26,gK.z*.11);float nu=onda(d.x*.084+.24*onda(d.y*.065))+onda(d.y*.107-d.x*.046);float so=smoothstep(-.40,.75,nu);return vec2(so,smoothstep(.55,1.,onda(w.x*.30+w.y*.12+gK.z*.008))*so*gK.y);}
`,GRV=`uniform mediump vec3 gL,gS;
mediump vec3 grau(mediump vec3 c,mediump vec2 nf){mediump float l=dot(c,vec3(.30,.59,.11));c*=mix(vec3(1.),mix(vec3(.70,.77,.90),vec3(1.07,1.05,1.),nf.x),gK.x)*mix(gS,gL,min(1.,l*1.9));c*=.79+c*(.76-.52*c);return c+vec3(1.,.86,.60)*(nf.y*(.35+l));}
`,GU={gL,gS,gK,rz:ruido};

// no: 0 dia, 0.4 entardecer, 1 noite. nuvem e feixe: força de cada um. Devolve quanto há de entardecer
function mistura(nome,no,t,nuvem,feixe,dentro){const Q=PAL[nome]||PAL.vale,ta=dentro?0:Math.max(0,1-Math.abs(no-.40)/.40),nt=dentro?no:Math.max(0,Math.min(1,(no-.45)/.5)),di=1-Math.max(ta,nt),so=ta+nt+di||1,mi=(v,a,b,c)=>v.set(...[0,1,2].map(i=>(a[i]*di+b[i]*ta+c[i]*nt)/so));
mi(gL.value,Q[0],Q[2],Q[4]);mi(gS.value,Q[1],Q[3],Q[5]);mi(gCeu.value,CEUS[0],CEUS[1],CEUS[2]);gK.value.set(dentro?0:nuvem*(1-nt*.7),dentro?0:(.10+.20*ta)*(1-nt)*feixe,t%4000,ta*.6);return ta}
// criaturas: soma o acabamento ao material que já existe; gOn fica em 0 nos retratos e no modo 2D
function veste(m){if(m.luz3||m.isMeshBasicMaterial)return m;m.luz3=1;const antes=m.onBeforeCompile,chave=m.customProgramCacheKey!==T.Material.prototype.customProgramCacheKey?m.customProgramCacheKey():'';
m.onBeforeCompile=(s,r)=>{antes&&antes.call(m,s,r);Object.assign(s.uniforms,GU,{gOn});s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying vec3 vNu;'+NUV).replace('#include <fog_vertex>','#include <fog_vertex>\nvec3 nB=normalize(transformedNormal);float bB=1.-max(0.,dot(nB,normalize(-mvPosition.xyz)));vNu=vec3(nuv((modelMatrix*vec4(transformed,1.)).xz),pow(bB,2.4)*smoothstep(-.35,.70,nB.y*.8+nB.x*.45));');s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying vec3 vNu;uniform vec4 gK;uniform float gOn;'+GRV).replace('#include <fog_fragment>','#include <fog_fragment>\ngl_FragColor.rgb=mix(gl_FragColor.rgb,grau(gl_FragColor.rgb,vNu.xy)+vNu.z*(gl_FragColor.rgb*.38+.07)*mix(vec3(.80,.90,1.10),gL,.35),gOn);')};m.customProgramCacheKey=()=>'luz3'+chave;return m}
return{gL,gS,gK,gCeu,gOn,ruido,RUI,NUV,GRV,GU,mistura,veste}})();
