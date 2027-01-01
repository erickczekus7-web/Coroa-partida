// Gestos das pessoas: mãos levadas por alvos (em metros do corpo), cabeça que acompanha quem chega, fala com as mãos e afazeres de quem está parado.
// Entra por cima da pose normal (lib/mapa.js). Eixos do corpo: x + = esquerda da pessoa, y = altura, z + = frente. Ombro a .78, queixo perto de .88, testa perto de 1.0.
window.GESTOS=(()=>{const T=THREE,S=Math.sin,V=()=>new T.Vector3,Q=()=>new T.Quaternion,lim=(v,a,b)=>Math.max(a,Math.min(b,v)),volta=a=>Math.atan2(Math.sin(a),Math.cos(a));
// mãos que já seguram alguma coisa não fazem gesto
const OCUPA={D:/damiao|valdo|jacira|otavio|iolanda|anselmo|abadessa|bruxa|baldo|guarda|isolda|morvane/,E:/campones|nair|ciro|guarda|baldo|isolda/};
// cada gesto: duração e função (tempo, lado livre: 1 esquerda ou -1 direita, as duas livres?) -> mãos m (do lado livre) e o (a outra), c coluna, p peito, n cabeça, po cotovelo para fora
const A={
testa:[2.6,(t,s)=>({m:[s*(.055-.10*lim((t-.7)/.9,0,1)),1.0,.135],c:[-.05,0,0],n:[-.10,0,s*-.10],po:[s,.1,.1]})],
coca:[2.4,(t,s)=>({m:[s*.10,1.055+S(t*15)*.012,-.03+S(t*15)*.014],n:[.10,s*-.10,s*.16],po:[s,.3,0]})],
queixo:[4.2,(t,s,d)=>({m:[s*.02,.845,.155],o:d?[s*.07,.64,.16]:null,c:[.03,0,0],n:[.08,S(t*1.1)*.18,s*-.07],po:[s*.5,-1,.2]})],
cintura:[4.6,(t,s,d)=>({m:[s*.165,.56,.035],o:d?[s*-.165,.56,.035]:null,c:[-.05,0,S(t*.9)*.03],p:[-.03,S(t*.7)*.10,0],n:[0,S(t*.7)*.25,0],po:[s,.05,-.55]})],
cruza:[5,(t,s,d)=>({m:[s*-.085,.665,.165],o:d?[s*.085,.635,.150]:null,c:[-.03,0,0],n:[.03,S(t*.8)*.22,0],po:[s,-.45,.25]})],
longe:[3.6,(t,s)=>({m:[s*.045,1.005,.15],c:[.07,S(t*.9)*.12,0],p:[.04,S(t*.9)*.16,0],n:[-.04,S(t*.9)*.35,0],po:[s,.0,.15]})],
estica:[3.2,(t,s,d)=>{const k=S(lim(t/2.9,0,1)*3.1416);return{m:[s*(.12+.10*k),.74+.33*k,.10-.13*k],o:d?[s*-(.12+.10*k),.74+.33*k,.10-.13*k]:null,c:[-.13*k,0,S(t*2.4)*.05*k],p:[-.16*k,0,0],n:[-.22*k,0,0],po:[s,.2,-.4]}}],
boceja:[2.8,(t,s)=>{const k=S(lim(t/2.5,0,1)*3.1416);return{m:[s*.02,.885,.17],c:[-.06*k,0,0],n:[-.26*k,0,s*.06],po:[s*.8,-.6,.1]}}],
acena:[1.9,(t,s)=>({m:[s*(.235+S(t*11)*.055),1.0,.07],c:[0,0,s*-.05],n:[-.05,0,s*-.06],po:[s,-.35,-.1]})],
chama:[2.8,(t,s,d)=>({m:[s*(.22+S(t*5)*.03),.80+S(t*5)*.09,.20],o:d?[s*-(.24-S(t*5+1)*.03),.74-S(t*5)*.06,.18]:null,c:[-.04,S(t*2.5)*.10,0],p:[-.03,0,0],n:[-.06,S(t*1.7)*.35,0],po:[s,-.6,-.2]})],
conta:[3.4,(t,s,d)=>({m:[s*(.045+S(t*9)*.012),.665,.205],o:d?[s*-.045,.635,.20]:null,c:[.06,0,0],n:[.26,S(t*9)*.03,0],po:[s,-.9,-.2]})],
cesta:[3.2,(t,s)=>({m:[s*-.10,.60+S(t*6)*.022,.175+S(t*3)*.02],c:[.07,s*-.10,0],n:[.26,s*-.34,0],po:[s,-.7,.1]})],
reza:[5,(t,s,d)=>({m:[s*.022,.735,.18],o:d?[s*-.022,.735,.18]:null,c:[.05,0,0],n:[.24+S(t*1.1)*.03,0,0],po:[s*.8,-1,-.1]})],
vigia:[5,(t,s)=>({c:[-.02,0,0],p:[-.04,S(t*.8)*.18,0],n:[-.02,S(t*.8)*.60,0]})],
cabelo:[2.6,(t,s)=>({m:[s*(.115+S(t*4)*.008),.965-.10*lim((t-.5)/1.5,0,1),.03],n:[.05,s*-.22,s*.12],po:[s,-.3,-.1]})],
saúda:[1.8,(t,s)=>{const k=S(lim(t/1.7,0,1)*3.1416);return{m:[s*.01,.70,.165],c:[.22*k,0,0],p:[.16*k,0,0],n:[.14*k,0,0],po:[s,-.8,-.1]}}],
capa:[2.4,(t,s)=>({m:[s*(.10+.03*S(t*4)),.86,.07],c:[0,s*.08,0],n:[.14,s*.38,0],po:[s,-.6,0]})],
carinho:[2.6,(t,s)=>({m:[s*(.27+S(t*6)*.03),.52,.16],c:[.10,0,s*-.16],p:[.08,0,s*-.10],n:[.18,s*.55,0],po:[s,-.2,-.2]})]};
const ROTINA={aldeao:['testa','cintura','estica','longe','coca'],alde_:['cintura','queixo','cabelo','longe','boceja'],jurandir:['chama','conta','cintura','chama'],mercador:['conta','cintura','queixo','chama'],ciro:['chama','testa','longe'],otavio:['chama','queixo','cintura'],campones:['cesta','testa','longe'],nair:['cesta','testa','cabelo'],damiao:['longe','queixo','boceja'],iolanda:['cabelo','longe','queixo'],anselmo:['testa','cintura','coca'],guarda:['vigia'],baldo:['vigia'],isolda:['vigia'],morvane:['vigia'],freira:['reza','queixo'],abadessa:['reza','queixo'],bruxa:['queixo','cabelo'],cavalarico:['testa','cintura','longe','boceja'],tecela:['conta','cabelo','queixo'],marceneiro:['testa','queixo','cintura'],marta:['testa','cintura','conta'],pescador:['longe','boceja','coca'],valdo:['queixo','boceja','longe'],jacira:['cabelo','longe'],mensageiro:['testa','longe','cintura'],heroi:['longe','cintura','estica','capa','coca','queixo']},OI={guarda:'vigia',baldo:'vigia',isolda:'vigia',morvane:'vigia',freira:'saúda',abadessa:'saúda',bruxa:'saúda',mercador:'chama',jurandir:'chama',ciro:'acena'};
// falar com as mãos: a cada pedaço da frase, um jeito diferente, sempre no mesmo compasso da voz
const DIZ=[(b,s,d)=>({m:[s*(.15+.03*b),.63+.05*b,.235]}),(b,s,d)=>({m:[s*(.23+.04*b),.67+.04*b,.20],o:d?[s*-(.23+.04*b),.66+.04*b,.20]:null,c:[-.03,0,0],n:[-.05,0,0]}),(b,s,d)=>({m:[s*.015,.705+.012*b,.165],n:[.06,0,s*.05]}),(b,s,d)=>({m:[s*(.14+.02*b),.90+.05*b,.20],n:[-.04,0,s*-.05]}),(b,s,d)=>({m:[s*.10,.72+.04*b,.30],c:[.05,0,0]}),(b,s,d)=>({m:[s*(.16+.02*b),.60+.05*b,.22],o:d?[s*-(.10+.02*b),.68-.05*b,.24]:null})];
const qa=Q(),quad=Q(),tron=Q(),ba=V(),om=V(),pu=V(),v=V(),al=V(),po=V(),zero=[0,0,0];
function braco(q,n,s,w,P,polo){const o=q.o,a=o['braco'+n],b=o['ante'+n],c=o['mao'+n];om.copy(a.position).applyQuaternion(tron).add(ba);qa.copy(tron).multiply(a.quaternion);pu.copy(b.position).applyQuaternion(qa).add(om);qa.multiply(b.quaternion);v.copy(c.position).applyQuaternion(qa);pu.add(v);al.set(P[0],P[1],P[2]);al.sub(pu).multiplyScalar(w).add(pu);po.set(polo[0],polo[1],polo[2]).normalize();q.po_=q.po_||{};const pp=q.po_[n]=q.po_[n]||po.clone();pp.lerp(po,.2);po.copy(pp).normalize();
// no começo do gesto o cotovelo ainda está onde a pose o deixou
const e0=a.quaternion.clone(),e1=b.quaternion.clone();POSE.dois(o,'braco'+n,'ante'+n,'mao'+n,om,tron,al,po);const k=Math.min(1,w*3);if(k<1){a.quaternion.slerp(e0,1-k);b.quaternion.slerp(e1,1-k)}c.rotation.x*=1-w*.6}
// ctx: dx,dz para o herói · perto (distância) · fala (1 falando, 2 só na conversa) · parado
function aplica(q,t,dt,x){const nome=q.nome,eu=nome=='heroi',oE=!eu&&OCUPA.E.test(nome),oD=!eu&&OCUPA.D.test(nome),s=oD&&!oE?1:oE&&!oD?-1:q.lado=q.lado||(Math.random()<.5?1:-1),livre=!(oE&&oD),duas=!oE&&!oD,G=q.ge=q.ge||{E:{w:0,p:null},D:{w:0,p:null},c:[0,0,0],p:[0,0,0],n:[0,0,0],oy:0,prox:t+1+Math.random()*5,x:0};
let g=null;const par=1-q.a;
if(x.anda||q.a>.5){G.at=null;G.prox=Math.max(G.prox,t+1.5+Math.random()*3)}
// quem chega é visto: um aceno ou uma reverência, uma vez
else if(!eu&&x.perto<4.2&&!x.fala&&!(G.viu>t-45)){G.viu=t;G.at=[OI[nome]||'acena',t]}else if(!eu&&x.perto<4.6&&G.viu)G.viu=Math.max(G.viu,t-20);
if(x.fala==1){const b=(S(t*6.1+q.t0)+.6*S(t*9.7))*.62,i=(Math.floor((t+q.t0)/1.35)*7+(q.t0*10|0))%DIZ.length;g=DIZ[i](b,s,duas);g.po=[s,-.75,-.35];g.n=[(g.n||zero)[0]+b*.035,S(t*1.9)*.10,(g.n||zero)[2]];g.c=[(g.c||zero)[0]+b*.012,S(t*1.3)*.05,0];G.at=null;G.prox=t+4}
else if(x.fala==2){// ouvindo: um aceno de cabeça de vez em quando
const k=(t*.42+q.t0)%1;g={n:[k<.22?S(k/.22*6.283)*.5*.16:0,0,.03]};G.at=null;G.prox=t+3}
else if(!x.anda&&par>.6){if(G.at){const a=A[G.at[0]],u=t-G.at[1];if(u>a[0]){G.at=null;G.prox=t+(eu?7:2.5)+Math.random()*(eu?8:5)}else if(u<a[0]-.35)g=a[1](u,s,duas)}else if(t>G.prox){const l=ROTINA[nome]||ROTINA[q.tipo]||['cintura','longe'];let i=Math.random()*l.length|0;if(l[i]==G.ul)i=(i+1)%l.length;G.ul=l[i];if(!oE&&!oD)q.lado=Math.random()<.5?1:-1;G.at=[l[i],t]}}
// a mão livre e a outra chegam ao alvo com atraso de gente, não de máquina
const kk=1-Math.exp(-dt*(x.fala==1?8:6.5)),kw=1-Math.exp(-dt*6);const põe=(n,P)=>{const h=G[n];if(P&&!(n=='E'?oE:oD)){if(!h.p||h.w<.04)h.p=P.slice();else for(let i=0;i<3;i++)h.p[i]+=(P[i]-h.p[i])*(G.at&&/acena|coca/.test(G.at[0])?Math.min(1,kk*2.4):kk);h.w+=(par-h.w)*kw}else h.w+=(0-h.w)*kw};
const m=livre&&g&&g.m,o2=duas&&g&&g.o;põe(s>0?'E':'D',m);põe(s>0?'D':'E',o2);for(const c of['c','p','n']){const a=g&&g[c]||zero;for(let i=0;i<3;i++)G[c][i]+=(a[i]-G[c][i])*kw}
// cabeça e um pouco do peito seguem quem está perto
let oy=0;if(x.perto<5.5&&(x.fala||!eu)){const d=volta(Math.atan2(x.dx,x.dz)-q.g);if(Math.abs(d)<2.1)oy=lim(d,-1.05,1.05)*(G.at&&x.perto>3.2?.25:1)}G.oy+=(oy*par-G.oy)*(1-Math.exp(-dt*4.5));
const o=q.o,C=o.coluna.rotation,P=o.peito.rotation,N=o.pescoco.rotation,K=o.cabeca.rotation;
// peso de uma perna para a outra
const ps=(S(t*.55+q.t0*3)>0?1:-1);G.x+=((par>.8?ps*.016:0)-G.x)*(1-Math.exp(-dt*1.6));o.quadril.position.x=G.x;const z=-G.x/.46;o.coxaE.rotation.z+=z;o.coxaD.rotation.z+=z;C.z+=G.x*1.3+G.c[2];P.z+=-G.x*1.5+G.p[2];
C.x+=G.c[0];C.y+=G.c[1]+G.oy*.10;P.x+=G.p[0];P.y+=G.p[1]+G.oy*.16;const so=1-Math.min(1,Math.abs(G.oy)*2);N.x+=G.n[0]*.4;N.y=N.y*so+G.n[1]*.4+G.oy*.34;K.x+=G.n[0]*.6;K.y=K.y*so+G.n[1]*.6+G.oy*.42;K.z+=G.n[2];
if(G.E.w>.01||G.D.w>.01){quad.copy(o.quadril.quaternion);tron.copy(quad).multiply(o.coluna.quaternion);ba.copy(o.coluna.position).applyQuaternion(quad).add(o.quadril.position);v.copy(o.peito.position).applyQuaternion(tron);ba.add(v);tron.multiply(o.peito.quaternion);const p0=g&&g.po||G.po||[s,-.7,-.3];G.po=p0;for(const[n,k]of[['E',1],['D',-1]])if(G[n].w>.01)braco(q,n,k,G[n].w,G[n].p,[Math.abs(p0[0])*k,p0[1],p0[2]])}}
return{aplica,A,ROTINA}})();
