// trilha original do jogo: partituras + instrumentos calculados num Worker; cada tema vira um laço contínuo guardado na memória
(()=>{
const FONTE=function(){
const SR=22050,TAU=6.283185307,NT={C:0,D:2,E:4,F:5,G:7,A:9,B:11};
const midi=n=>{const m=/^([A-G])([#b]?)(\d)$/.exec(n);return NT[m[1]]+(m[2]=='#'?1:m[2]=='b'?-1:0)+12*(+m[3]+1)},hz=m=>440*Math.pow(2,(m-69)/12);
let sem=1;const rnd=()=>(sem=sem*16807%2147483647)/2147483647;
const AC={m:[0,3,7],M:[0,4,7]};const acorde=s=>{const m=/^([A-G][#b]?)(m?)$/.exec(s),r=midi(m[1]+'3');return{r,t:AC[m[2]||'M']}};
// ---- partituras: acordes por compasso; melodia "nota duração" em colcheias, "-" = pausa, "|" = compasso
const T={
vale:{bpm:92,cc:8,ac:'Dm C Dm G F C Am Dm|F C Dm Am F C G A',forma:'ABA',
A:'D5 2 A4 1 D5 1 E5 1 F5 1 E5 1 D5 1|C5 3 D5 1 E5 2 C5 2|D5 2 F5 2 A5 3 G5 1|G5 2 F5 1 E5 1 D5 4|F5 2 A5 2 C6 2 A5 2|G5 3 F5 1 E5 2 C5 2|E5 2 D5 1 C5 1 A4 2 C5 2|D5 6 - 2',
B:'A5 3 G5 1 F5 2 A5 2|G5 3 E5 1 C5 4|F5 2 E5 1 D5 1 A4 2 D5 2|E5 6 C5 1 D5 1|F5 2 G5 1 A5 1 C6 2 A5 2|G5 2 A5 1 G5 1 E5 4|D5 2 G5 2 B5 2 A5 1 G5 1|A5 6 - 2'},
vila:{bpm:150,cc:6,ac:'G C G D G C D G|Em C G D Em C D G',forma:'AABA',
A:'B4 2 D5 1 G5 2 F#5 1|E5 2 C5 1 E5 2 G5 1|D5 1 B4 1 G4 1 B4 2 D5 1|A4 3 D5 3|B4 2 D5 1 G5 2 A5 1|G5 2 E5 1 C5 2 E5 1|D5 1 C5 1 B4 1 A4 2 F#4 1|G4 4 - 2',
B:'G5 2 F#5 1 E5 2 B4 1|C5 2 E5 1 G5 3|D5 2 B4 1 G4 2 B4 1|A4 3 F#5 3|G5 1 F#5 1 G5 1 E5 2 G5 1|A5 2 G5 1 E5 2 C5 1|D5 2 E5 1 F#5 2 A5 1|G5 4 - 2'},
pantano:{bpm:66,cc:8,ac:'Em F Em Dm Em F Am Em',forma:'AA',
A:'- 2 B4 3 C5 1 B4 2|A4 2 F4 2 A4 1 G4 1 F4 2|E4 6 - 2|- 2 D4 2 F4 2 A4 2|B4 4 G4 2 E4 2|C5 3 B4 1 A4 2 F4 2|E4 2 A4 2 C5 2 B4 1 A4 1|B4 6 - 2'},
serra:{bpm:82,cc:8,ac:'Am F C G Am F G Am|F C G Am F C E Am',forma:'AB',
A:'A4 3 E5 1 E5 4|F5 2 E5 1 D5 1 C5 4|G5 3 E5 1 C5 2 E5 2|D5 6 - 2|A4 3 E5 1 E5 2 A5 2|A5 2 G5 1 F5 1 C5 4|B4 2 D5 2 G5 2 B4 2|A4 6 - 2',
B:'C5 2 F5 2 A5 3 G5 1|G5 4 E5 4|D5 2 G5 2 B5 2 A5 1 G5 1|A5 4 E5 4|F5 2 E5 1 D5 1 C5 2 A4 2|G4 2 C5 2 E5 4|E5 2 D5 1 B4 1 G#4 4|A4 6 - 2'},
ermos:{bpm:74,cc:6,ac:'Dm Bb F C Gm Dm A A|Dm Bb Gm A Bb C Dm Dm',forma:'AB',
A:'F5 4 E5 2|D5 4 F5 2|A5 4 G5 2|E5 6|D5 2 G5 2 Bb5 2|A5 4 F5 2|E5 2 C#5 2 E5 2|A4 6',
B:'F5 4 G5 2|F5 2 D5 2 Bb4 2|D5 2 Bb4 2 G4 2|A4 2 C#5 2 E5 2|F5 4 D5 2|G5 4 E5 2|D5 6|- 6'},
batalha:{bpm:150,cc:8,ac:'Dm Dm Bb C Dm Dm Gm A|Bb C Dm Dm Bb C A A',forma:'AABA',
A:'D5 2 D5 1 E5 1 F5 2 A5 2|G5 1 F5 1 E5 2 D5 4|F5 2 F5 1 G5 1 Bb5 2 A5 2|G5 2 E5 2 C5 4|D5 2 D5 1 E5 1 F5 2 A5 2|D6 3 C6 1 A5 4|Bb5 2 A5 1 G5 1 Bb5 2 D6 2|C#6 4 A5 4',
B:'F5 6 D5 1 F5 1|G5 6 E5 1 G5 1|A5 4 F5 2 D5 2|A5 8|Bb5 4 F5 2 Bb5 2|C6 4 G5 2 C6 2|C#6 4 E5 2 A5 2|A5 8'},
chefe:{bpm:138,cc:8,ac:'Cm Cm Db Cm Cm Ab Db G|Fm Cm G Cm Ab Bb Db G',forma:'ABAB',
A:'C5 4 G5 4|Ab5 2 G5 2 Eb5 4|F5 4 Db5 4|C5 8|C5 2 Eb5 2 G5 2 C6 2|C6 4 Ab5 4|Ab5 2 F5 2 Db5 2 F5 2|G5 4 B4 4',
B:'Ab5 4 F5 2 C5 2|G5 4 Eb5 4|B4 2 D5 2 G5 2 F5 2|Eb5 4 C5 4|C6 4 Eb5 2 Ab5 2|D5 4 F5 2 Bb5 2|Ab5 4 Db5 2 F5 2|G5 8'},
vitoria:{bpm:132,cc:8,ac:'D G',forma:'A',so:1,A:'D5 1 D5 1 D5 1 F#5 1 A5 2 F#5 1 A5 1|B5 1 A5 1 B5 1 C#6 1 D6 4'},
// tema da coroa: o mesmo desenho de notas (ré-lá-sol-fá) em menor na abertura, em maior no final, e inteiro no pedaço que volta
coroa:{bpm:66,cc:8,ac:'Dm Bb C Dm Gm Dm A A|F C Bb F Gm Dm A Dm',forma:'AB',
A:'D5 3 A5 1 G5 2 F5 2|F5 2 D5 2 Bb4 4|E5 2 G5 2 C5 2 E5 2|F5 3 E5 1 D5 4|Bb5 3 A5 1 G5 2 D5 2|F5 3 E5 1 D5 4|E5 2 C#5 2 A4 2 E5 2|A5 6 - 2',
B:'A5 3 C6 1 A5 2 F5 2|G5 3 E5 1 C5 4|D5 2 F5 2 Bb5 2 A5 2|A5 6 - 2|G5 2 Bb5 2 D6 2 Bb5 2|A5 3 F5 1 D5 4|C#5 2 E5 2 G5 2 E5 2|D5 6 - 2'},
casa:{bpm:96,cc:6,ac:'F Dm Bb C F Dm Gm C|Bb F Gm Dm Bb F C F',forma:'AAB',
A:'A4 3 C5 1 F5 2|A5 3 G5 1 F5 2|D5 3 F5 1 Bb5 2|G5 4 E5 2|F5 3 C5 1 A4 2|D5 2 F5 2 A5 2|Bb5 2 G5 2 D5 2|C5 4 - 2',
B:'D5 2 F5 2 Bb5 2|A5 4 F5 2|G5 2 Bb5 2 D6 2|A5 6|F5 2 D5 2 Bb4 2|C5 2 F5 2 A5 2|G5 2 E5 2 C5 2|F5 4 - 2'},
ameaca:{bpm:76,cc:8,ac:'Dm Dm Eb Dm Dm Gm Eb A',forma:'A',
A:'D5 4 Eb5 2 D5 2|A4 6 - 2|Bb4 3 G4 1 Eb5 4|D5 6 - 2|F5 4 Eb5 2 D5 2|D5 4 Bb4 4|G5 3 Eb5 1 Bb4 4|C#5 4 E5 4'},
rei:{bpm:88,cc:8,ac:'D G A D G D A A|Bm F#m G D Em D A D',forma:'ABA',
A:'D5 3 A5 1 G5 2 F#5 2|G5 2 B5 2 D6 4|C#6 2 A5 2 E5 2 A5 2|F#5 3 E5 1 D5 4|B5 3 A5 1 G5 2 B5 2|A5 3 F#5 1 D5 4|E5 2 F#5 2 G5 2 E5 2|A5 6 - 2',
B:'D6 3 C#6 1 B5 2 F#5 2|A5 3 F#5 1 C#5 4|B5 2 A5 2 G5 2 D5 2|F#5 6 - 2|G5 2 F#5 2 E5 2 G5 2|F#5 2 A5 2 D6 4|C#6 2 B5 2 A5 2 E5 2|D5 6 - 2'},
quebra:{bpm:150,cc:8,ac:'A Dm Dm Dm',forma:'A',so:1,A:'- 8|D6 1 A5 1 F5 1 D5 1 Bb4 1 F4 1 D4 2|A5 4 F5 4|D5 6 - 2'},
pedaco:{bpm:96,cc:8,ac:'Bb C D D',forma:'A',so:1,A:'F5 2 Bb5 2 D6 4|E5 2 G5 2 C6 4|D5 3 A5 1 G5 2 F#5 2|A5 2 D6 6'},
captura:{bpm:140,cc:8,ac:'G',forma:'A',so:1,A:'G5 1 B5 1 D6 1 G5 1 D6 4'}};
let L,R,EL,ER,N,laco;
const soma=(b,t,v,p=0,e=.25)=>{let k=Math.round(t*SR);const l=v*Math.min(1,1-p),r=v*Math.min(1,1+p);for(let i=0;i<b.length;i++){let j=k+i;if(j<0)continue;if(j>=N){if(!laco)break;j%=N}const x=b[i];L[j]+=x*l;R[j]+=x*r;EL[j]+=x*l*e;ER[j]+=x*r*e}};
const mem=new Map,um=(k,f)=>{let b=mem.get(k);if(!b)mem.set(k,b=f());return b},buf=s=>new Float32Array(Math.ceil(s*SR));
// ---- instrumentos (nota midi, duração em s)
const corda=(m,d,br=.5,dec=.996)=>um('c'+[m,d.toFixed(2),br,dec],()=>{const f=hz(m),b=buf(d+.25),P=SR/f-.5,n=Math.floor(P),fr=P-n,D=new Float32Array(n+1);let lp=0;for(let i=0;i<=n;i++){const x=rnd()*2-1;lp+=(x-lp)*br;D[i]=lp}const D2=D.slice(),q=Math.max(1,Math.floor(n*.18));for(let i=0;i<=n;i++)D[i]=D2[i]-D2[(i+q)%(n+1)]*.8;
let k=0,a=0,c1=0,c2=0;const g=Math.pow(dec,220/f*1.0);for(let i=0;i<b.length;i++){const x=D[k],y=D[(k+1)%(n+1)],v=x*fr+y*(1-fr);a=(v+a)*.5;D[k]=(v*.55+a*.45)*g;k=(k+1)%(n+1);c1+=(v-c1)*.09;c2+=(c1-c2)*.09;const t=i/SR;b[i]=(v+c2*1.4)*(t>d?Math.max(0,1-(t-d)/.25):1)}return norma(b)});
const norma=b=>{let m=0;for(const x of b)m=Math.max(m,Math.abs(x));if(m)for(let i=0;i<b.length;i++)b[i]/=m;return b};
const sopro=(m,d,ar=.05,h=[1,.32,.14,.04],vib=.006,at=.05)=>um('s'+[m,d.toFixed(2),ar,h],()=>{const f=hz(m),b=buf(d+.12);let p=rnd(),l=0,bp=0;for(let i=0;i<b.length;i++){const t=i/SR,v=1+vib*Math.min(1,Math.max(0,t-.18)*4)*Math.sin(t*TAU*5.1)-.02*Math.exp(-t*40);p+=f*v/SR;let x=0;for(let k=0;k<h.length;k++)if(f*(k+1)<SR*.45)x+=h[k]*Math.sin(p*TAU*(k+1));const n=rnd()*2-1,F=.5;l+=F*bp*.9;bp+=F*(n-l-bp);x+=bp*ar*(1+3*Math.exp(-t*30));b[i]=x*Math.min(1,t/at)*(t>d?Math.max(0,1-(t-d)/.12):1-.15*Math.min(1,t/d))}return norma(b)});
// cordas de arco e coro: serras desafinadas + filtros
const arco=(m,d,o={})=>um('a'+[m,d.toFixed(2),JSON.stringify(o)],()=>{const{n=3,cut=2200,at=.09,rel=.25,vib=.005,form=0,des=.004,cr=0}=o,f=hz(m),b=buf(d+rel),P=[...Array(n)].map(()=>rnd()),df=P.map((_,i)=>1+des*(n>1?(i/(n-1)*2-1):0));let s1=0,s2=0;const fo=form?form.map(([c,g,q])=>[2*Math.sin(Math.PI*c/SR),g,1/q,0,0]):0;for(let i=0;i<b.length;i++){const t=i/SR;let x=0;for(let k=0;k<n;k++){const dt=f*df[k]*(1+vib*Math.min(1,t*3)*Math.sin(t*TAU*(4.8+k*.37)+k*2))/SR;P[k]+=dt;P[k]-=Math.floor(P[k]);let u=P[k],y=2*u-1;if(u<dt){u/=dt;y-=u+u-u*u-1}else if(u>1-dt){u=(u-1)/dt;y-=u*u+u+u+1}x+=y}
if(fo){let y=0;for(const q of fo){const h=x-q[3]-q[4]*q[2];q[4]+=q[0]*h;q[3]+=q[0]*q[4];y+=q[4]*q[1]}x=y+(rnd()-.5)*.05}else{const c=1-Math.exp(-TAU*cut*(1+cr*Math.min(1,t/d))/SR);s1+=(x-s1)*c;s2+=(s1-s2)*c;x=s2}
b[i]=x*Math.min(1,t/at)*(t>d?Math.pow(Math.max(0,1-(t-d)/rel),1.5):1)}return norma(b)});
const AH=[[730,1,6],[1150,.55,8],[2700,.18,10]],coro=(m,d)=>arco(m,d,{n:4,at:.22,rel:.5,form:AH,des:.007,vib:.006}),orq=(m,d)=>arco(m,d,{n:4,cut:1500,at:.12,rel:.35,des:.006}),stac=(m,d)=>arco(m,d,{n:3,cut:2400,at:.012,rel:.09,des:.006}),viela=(m,d)=>arco(m,d,{n:1,cut:2600,at:.06,rel:.14,vib:.009}),zumb=(m,d)=>arco(m,d,{n:3,cut:700,at:.8,rel:1,des:.003});
const trompa=(m,d,br=1)=>um('t'+[m,d.toFixed(2),br],()=>{const f=hz(m),b=buf(d+.2);let p=0;for(let i=0;i<b.length;i++){const t=i/SR,e=Math.min(1,t/.045)*(.72+.28*Math.exp(-t*5));p+=f*(1+.004*Math.min(1,t)*Math.sin(t*31)-.015*Math.exp(-t*35))/SR;let x=0;const I=(1.1+1.3*br)*e;x=Math.sin(p*TAU+I*Math.sin(p*TAU))+.35*Math.sin(p*TAU*2+I*.7*Math.sin(p*TAU));b[i]=x*e*(t>d?Math.max(0,1-(t-d)/.2):1)}return norma(b)});
const sino=(m,d=2.5)=>um('b'+[m,d],()=>{const f=hz(m),b=buf(d);[[.5,.5,1],[1,1,.8],[1.19,.5,.6],[2,.55,.45],[2.74,.35,.3],[4.1,.2,.2]].forEach(([r,g,q])=>{if(f*r<SR*.45)for(let i=0;i<b.length;i++){const t=i/SR;b[i]+=g*Math.sin(t*TAU*f*r)*Math.exp(-t/(d*q*.35))}});for(let i=0;i<SR*.05;i++)b[b.length-1-i]*=i/(SR*.05);return norma(b)});
const cel=(m,d=1.6)=>um('z'+[m,d],()=>{const f=hz(m),b=buf(d);for(let i=0;i<b.length;i++){const t=i/SR;b[i]=(Math.sin(t*TAU*f)*Math.exp(-t*3.2)+.35*Math.sin(t*TAU*f*3)*Math.exp(-t*9)+.12*Math.sin(t*TAU*f*6.2)*Math.exp(-t*22))*Math.min(1,(d-t)*20)}return b});
const PE={bombo:()=>{const b=buf(.55);let p=0;for(let i=0;i<b.length;i++){const t=i/SR;p+=(48+75*Math.exp(-t*32))/SR;b[i]=Math.sin(p*TAU)*Math.exp(-t*7)+(rnd()-.5)*.6*Math.exp(-t*160)}return norma(b)},
tarol:()=>{const b=buf(.22);let l=0;for(let i=0;i<b.length;i++){const t=i/SR,n=rnd()*2-1;l+=(n-l)*.35;b[i]=(n-l)*.7*Math.exp(-t*20)+Math.sin(t*TAU*190)*.7*Math.exp(-t*30)}return norma(b)},
aro:()=>{const b=buf(.3);let p=0;for(let i=0;i<b.length;i++){const t=i/SR;p+=(118+60*Math.exp(-t*50))/SR;b[i]=Math.sin(p*TAU)*Math.exp(-t*15)+(rnd()-.5)*.5*Math.exp(-t*90)}return norma(b)},
guizo:()=>{const b=buf(.16);let l=0;for(let i=0;i<b.length;i++){const t=i/SR,n=rnd()*2-1;l+=(n-l)*.75;b[i]=(n-l)*Math.exp(-t*26)*(1+.6*Math.sin(t*TAU*4300)+.5*Math.sin(t*TAU*6100))}return norma(b)},
tambor:()=>{const b=buf(1.1);let p=0,l=0;for(let i=0;i<b.length;i++){const t=i/SR;p+=(39+50*Math.exp(-t*24))/SR;l+=(rnd()*2-1-l)*.06;b[i]=Math.sin(p*TAU)*Math.exp(-t*4)+l*1.6*Math.exp(-t*14)}return norma(b)},
prato:()=>{const b=buf(1.8);let l=0;for(let i=0;i<b.length;i++){const t=i/SR,n=rnd()*2-1;l+=(n-l)*.6;b[i]=(n-l)*(Math.exp(-t*2.6)*.6+Math.exp(-t*18))*Math.min(1,(1.8-t)*6)}return norma(b)}};
const per=n=>um(n,PE[n]);
const notas=s=>s.split('|').map(c=>{const o=[],k=c.trim().split(/\s+/);let t=0;for(let i=0;i<k.length;i+=2){const d=+k[i+1];if(k[i]!='-')o.push([t,midi(k[i]),d]);t+=d}o.total=t;return o});
function gera(nome){const S=T[nome];if(!S)return null;sem=nome.length*7919+nome.charCodeAt(0);mem.clear();const q=60/S.bpm/2,cc=S.cc,acs=S.ac.split('|').map(x=>x.split(' ')),partes=[...S.forma];const comp=[];partes.forEach((P,v)=>{const m=notas(S[P]),h=acs[P=='B'?1:0];m.forEach((n,i)=>comp.push({n,a:acorde(h[i]),P,v,i}))});
laco=!S.so;const dur=comp.length*cc*q;N=Math.round((dur+(S.so?1.6:0))*SR);L=new Float32Array(N);R=new Float32Array(N);EL=new Float32Array(N);ER=new Float32Array(N);const nc=comp.length;
const hum=()=>(rnd()-.5)*.012;
comp.forEach((c,b)=>{const t0=b*cc*q,{r,t:tr}=c.a,at=k=>r+tr[((k%3)+3)%3]+12*Math.floor(k/3),ult=c.i==7,v=c.v;
const mel=(f,g,p,e,tr_=0,leg=.95)=>c.n.forEach(([t,m,d])=>soma(f(m+tr_,d*q*leg),t0+t*q+hum()*.6,g*(t%4==0?1:.88),p,e));
if(nome=='vale'){[0,1,2,3,2,1,4,2].forEach((k,i)=>soma(corda(at(k)+(k<1?0:0),q*3,.5),t0+i*q+hum(),.20*(i%4?.8:1),-.35,.3));soma(corda(r-12,q*7,.35),t0,.26,-.1,.2);mel((m,d)=>sopro(m,d),.20,.2,.5);if(v>0)tr.forEach((x,i)=>soma(orq(r+x,cc*q*.98),t0,.055,(i-1)*.5,.6));if(v==1)mel(viela,.09,-.25,.5,-12);if(v==2)soma(viela(at(4),cc*q*.9),t0,.06,-.4,.6);if(v>0){soma(per('bombo'),t0,.22,0,.15);soma(per('aro'),t0+3*q,.12,.15,.2);soma(per('aro'),t0+5*q,.10,.15,.2);soma(per('aro'),t0+6*q,.13,.15,.2);for(let i=1;i<8;i+=2)soma(per('guizo'),t0+i*q,.035,.4,.2)}}
else if(nome=='vila'){[0,2,1,3,2,1].forEach((k,i)=>soma(corda(at(k),q*2.5,.6),t0+i*q+hum(),.19*(i%3?.75:1),-.35,.25));soma(corda(r-12,q*5,.4),t0,.25,0,.15);soma(corda(r-5,q*3,.4),t0+3*q,.17,0,.15);mel((m,d)=>sopro(m+12,d,.06,[1,.18,.06],.005,.03),v==2?.09:.15,.25,.4);if(v>=1)mel(viela,v==2?.13:.07,-.2,.35);soma(per('bombo'),t0,.20,0,.1);soma(per('aro'),t0+2*q,.09,.1,.15);soma(per('aro'),t0+3*q,.15,.1,.15);soma(per('aro'),t0+5*q,.10,.1,.15);[0,2,3,5].forEach(i=>soma(per('guizo'),t0+i*q,i%3?.035:.06,.45,.15));if(v==3)c.n.forEach(([t,m,d])=>soma(corda(m,d*q+.2,.8),t0+t*q,.10,.5,.3))}
else if(nome=='pantano'){soma(zumb(28+12,cc*q),t0,.14,-.2,.4);soma(zumb(35+12,cc*q),t0,.08,.25,.4);tr.forEach((x,i)=>soma(orq(r+x-12,cc*q*.98),t0,.05,(i-1)*.6,.7));mel((m,d)=>v?sopro(m,d,.14,[1,.2,.25,.05],.012,.09):viela(m-12,d),v?.17:.16,.1,.7);[[1,4],[3.5,6],[6,5],[7,3]].forEach(([t,k],i)=>rnd()<.8&&soma(corda(at(k),1.4,.9,.994),t0+t*q+hum(),.10,i%2?.6:-.6,.9));soma(per('tambor'),t0,.16,0,.5);if(b%2)soma(per('aro'),t0+5*q,.07,.3,.8);if(b%4==3)soma(sino(52,4),t0+4*q,.06,.5,.9)}
else if(nome=='serra'){tr.forEach((x,i)=>soma(orq(r+x,cc*q*.98),t0,.085,(i-1)*.6,.6));soma(orq(r-12,cc*q*.98),t0,.11,0,.4);mel((m,d)=>trompa(m-12,d,.5),.19,.15,.65);if(v)mel((m,d)=>orq(m,d),.09,-.3,.6);[0,2,1,2,3,2,1,2].forEach((k,i)=>soma(corda(at(k)+12,q*3,.7),t0+i*q+hum(),.075,-.5,.5));soma(per('tambor'),t0,.24,0,.4);soma(per('tambor'),t0+3*q,.13,0,.4);if(v){soma(per('tambor'),t0+6*q,.16,0,.4);soma(per('tambor'),t0+7*q,.12,0,.4)}if(ult)for(let i=0;i<4;i++)soma(per('tarol'),t0+(6+i*.5)*q,.04+.02*i,.2,.5)}
else if(nome=='ermos'){tr.forEach((x,i)=>soma(coro(r+x+(i?0:12),cc*q),t0,.085,(i-1)*.7,.8));soma(orq(r-12,cc*q),t0,.09,0,.5);[0,1,2,3,4,5].forEach((k,i)=>soma(corda(at(k)+12*(k<2?0:0),q*4,.75,.997),t0+i*q+hum(),.12,-.6+i*.24,.7));mel((m,d)=>cel(m+12,2),.12,.3,.9);if(v)mel((m,d)=>sopro(m,d,.12,[1,.12,.06],.01,.12),.11,-.2,.8);if(b%4==0)soma(sino(r-12+12,4.5),t0,.09,.4,.9)}
else if(nome=='batalha'){for(let i=0;i<8;i++){const k=[0,0,1,0,0,2,1,2][i];soma(stac(r-12+(k==2?12:k==1?tr[2]:0),q*.55),t0+i*q,.20*(i%4?.8:1.05),-.15,.2)}for(let i=0;i<16;i++)soma(corda(at([0,2,3,2,4,2,3,2][i%8]),q*1.4,.7),t0+i*q/2,.095*(i%4?.75:1.1),.45,.2);
if(c.P=='A'){mel((m,d)=>trompa(m-12,d,1),v==0?.16:.14,.1,.45,0,.85);if(v)mel(viela,.09,-.35,.4);if(v==3)mel(orq,.10,.35,.5)}else{mel(orq,.15,-.2,.5);mel((m,d)=>trompa(m-12,d,.7),.10,.25,.5);tr.forEach((x,i)=>soma(coro(r+x+12,cc*q*.98),t0,.05,(i-1)*.7,.7))}
[0,3,4,7].forEach(i=>soma(per('bombo'),t0+i*q,i%4?.17:.28,0,.12));[2,6].forEach(i=>soma(per('tarol'),t0+i*q,.17,.1,.25));for(let i=0;i<8;i++)soma(per('guizo'),t0+i*q,i%2?.03:.05,.45,.1);if(ult){for(let i=0;i<6;i++)soma(per('tambor'),t0+(5+i*.5)*q,.10+.025*i,-.3+.12*i,.3)}if(c.i==0)soma(per('prato'),t0,.10,-.3,.4)}
else if(nome=='chefe'){tr.forEach((x,i)=>soma(coro(r+x+(c.P=='B'?12:0),cc*q*.98),t0,.10,(i-1)*.7,.7));for(let i=0;i<8;i++)soma(stac(r-12+(i==3?1:i==7?tr[2]:0),q*.6),t0+i*q,.21*([1,.6,.8,.7,1,.6,.8,.8][i]),0,.2);for(let i=0;i<16;i++)i%4&&soma(stac(at([3,4,5,4][i%4])+12,q*.32),t0+i*q/2,.04,.5,.3);mel((m,d)=>trompa(m-24,d,1.4),.18,-.15,.45,0,.9);mel((m,d)=>trompa(m-12,d,1),v>1?.13:.09,.2,.5,0,.9);if(v>=1)mel(orq,.10,.35,.5);
[0,1.5,3,4,6].forEach(i=>soma(per('tambor'),t0+i*q,i%4?.17:.30,0,.3));[2,6].forEach(i=>soma(per('tarol'),t0+i*q,.13,.1,.35));if(c.i%4==0){soma(sino(36+12,4.5),t0,.15,-.3,.8);soma(per('prato'),t0,.10,.3,.4)}if(ult)for(let i=0;i<8;i++)soma(per('tarol'),t0+(4+i*.5)*q,.05+.02*i,.2,.4)}
else if(nome=='coroa'){tr.forEach((x,i)=>soma(coro(r+x+(c.P=='B'?12:0),cc*q*.98),t0,.055,(i-1)*.7,.9));soma(orq(r-12,cc*q*.98),t0,.10,0,.6);[0,1,2,3,4,3,2,1].forEach((k,i)=>soma(corda(at(k),q*4,.6,.997),t0+i*q+hum(),.13*(i%4?.8:1),-.35+i*.06,.6));mel((m,d)=>viela(m-12,d),.13,-.2,.7);mel((m,d)=>cel(m+12,2),c.P=='B'?.06:.035,.35,.9);if(c.P=='B')mel(orq,.07,.3,.7);if(b%4==0)soma(sino(r-12+12,4.5),t0,.08,.4,.9)}
else if(nome=='casa'){[0,2,1,3,2,1].forEach((k,i)=>soma(corda(at(k),q*4,.45,.997),t0+i*q+hum(),.17*(i%3?.75:1),-.3,.35));soma(corda(r-12,q*5.5,.35),t0,.20,0,.25);mel((m,d)=>sopro(m,d,.05,[1,.22,.08],.005,.07),v==1?.09:.16,.2,.45);if(v)mel((m,d)=>viela(m-(v==2?12:0),d),v==1?.10:.08,-.25,.5);if(v)tr.forEach((x,i)=>soma(orq(r+x,cc*q*.98),t0,.035,(i-1)*.5,.6));if(v==2)mel((m,d)=>cel(m+12,1.8),.035,.4,.7)}
else if(nome=='ameaca'){soma(zumb(38,cc*q),t0,.15,-.2,.4);soma(zumb(45,cc*q),t0,.07,.25,.4);tr.forEach((x,i)=>soma(coro(r+x-12,cc*q*.98),t0,.07,(i-1)*.6,.7));mel((m,d)=>trompa(m-24,d,1.2),.20,-.1,.5);mel((m,d)=>orq(m-12,d),.06,.3,.6);[0,1,2,3,4,5,6,7].forEach(i=>soma(stac(r-12+(i==7?1:0),q*.5),t0+i*q,.09*(i%4?.7:1.1),.2,.3));[0,3,4].forEach(i=>soma(per('tambor'),t0+i*q,i?.13:.26,0,.5));if(b%4==0)soma(sino(38,5),t0,.13,-.4,.9);if(ult)for(let i=0;i<6;i++)soma(per('tarol'),t0+(5+i*.5)*q,.02+.015*i,.2,.5)}
else if(nome=='rei'){tr.forEach((x,i)=>soma(coro(r+x+12,cc*q*.98),t0,v==1?.045:.07,(i-1)*.7,.8));tr.forEach((x,i)=>soma(orq(r+x,cc*q*.98),t0,.06,(1-i)*.6,.6));soma(orq(r-12,cc*q*.98),t0,.12,0,.4);[0,2,1,2,3,2,4,2].forEach((k,i)=>soma(corda(at(k)+12,q*3,.7),t0+i*q+hum(),.08,-.5,.5));if(v!=1)mel((m,d)=>trompa(m-12,d,.9),.19,.1,.55);if(v!=0)mel(orq,.14,-.25,.6);mel((m,d)=>sopro(m+(v==2?12:0),d),v==1?.13:.05,.3,.5);soma(per('tambor'),t0,.24,0,.4);soma(per('tambor'),t0+4*q,.14,0,.4);[3,7].forEach(i=>soma(per('tarol'),t0+i*q,.05,.15,.4));if(c.i%4==0){soma(per('prato'),t0,.09,.3,.5);soma(sino(r+12,4),t0,.10,-.35,.8)}if(ult)for(let i=0;i<8;i++)soma(per('tarol'),t0+(4+i*.5)*q,.02+.012*i,.2,.5)}
else if(nome=='quebra'){if(!b){for(let i=0;i<16;i++){soma(per('tarol'),t0+i*q/2,.02+.012*i,.15,.4);soma(stac(57+(i>>1),q*.4),t0+i*q/2,.05+.012*i,-.3+i*.04,.4)}soma(zumb(33,cc*q),t0,.2,0,.4)}else{if(b==1){soma(per('prato'),t0,.34,-.2,.7);soma(per('tambor'),t0,.55,0,.5);soma(sino(50,4),t0,.22,0,.9);for(let i=0;i<14;i++)soma(cel(98-i*2-(i%3),1.6),t0+i*.055,.10,-.7+i*.1,.9)}tr.forEach((x,i)=>soma(coro(r+x,cc*q*1.1),t0,.10/b,(i-1)*.7,.9));mel((m,d)=>cel(m+12,2),.12,.2,.9)}}
else if(nome=='pedaco'){tr.forEach((x,i)=>soma(coro(r+x+12,cc*q),t0,.07,(i-1)*.7,.9));soma(orq(r-12,cc*q),t0,.12,0,.5);[0,1,2,3,4,5,6,7].forEach((k,i)=>soma(corda(at(k),q*4,.8,.997),t0+i*q*.5,.13,-.6+i*.17,.7));mel((m,d)=>cel(m+12,2.2),.15,.25,.9);mel((m,d)=>trompa(m-12,d,.6),b<2?.09:.17,-.1,.6);if(b==2){soma(per('prato'),t0,.13,.3,.6);soma(per('tambor'),t0,.25,0,.4);soma(sino(62,4),t0,.14,-.3,.9)}}
else{mel((m,d)=>trompa(m-(nome=='vitoria'?12:0),d,.9),.22,-.1,.5);mel((m,d)=>sopro(m+12,d),.10,.3,.5);tr.forEach((x,i)=>[0,2,4].forEach(k=>soma(corda(r+x+12,q*4,.7),t0+k*q+i*.02,.10,(i-1)*.5,.4)));if(nome=='vitoria'){soma(per('bombo'),t0,.28,0,.2);[4,6].forEach(k=>soma(per('tarol'),t0+k*q,.12,0,.3));if(b)soma(per('prato'),t0+4*q,.14,0,.5)}else soma(cel(91,2),t0+4*q,.10,.2,.8)}});
// reverberação: pentes + difusores; dá duas voltas para o laço emendar sem corte
const rev=(E,O,ds)=>{const P=[1116,1188,1277,1356,1422,1491].map(n=>({d:new Float32Array(Math.round((n+ds)*SR/44100*1.25)),i:0,l:0})),A=[556,441,341].map(n=>({d:new Float32Array(Math.round((n+ds)*SR/44100)),i:0}));let h=0;for(let volta=laco?0:1;volta<2;volta++)for(let j=laco&&!volta?Math.max(0,N-SR*3):0;j<N;j++){const x=E[j];let y=0;for(const p of P){const o=p.d[p.i];p.l=o*.68+p.l*.32;p.d[p.i]=x+p.l*.83;if(++p.i>=p.d.length)p.i=0;y+=o}for(const a of A){const o=a.d[a.i],z=y+o*.5;a.d[a.i]=z;if(++a.i>=a.d.length)a.i=0;y=o-z*.5}h+=(y-h)*.02;if(volta)O[j]+=(y-h)*.20}};rev(EL,L,0);rev(ER,R,23);
let s=0,pk=0;for(let i=0;i<N;i++){s+=L[i]*L[i]+R[i]*R[i];pk=Math.max(pk,Math.abs(L[i]),Math.abs(R[i]))}const g=.13/Math.sqrt(s/N/2);for(let i=0;i<N;i++){L[i]=Math.tanh(L[i]*g);R[i]=Math.tanh(R[i]*g)}if(S.so)for(let i=0;i<SR*.4;i++){L[N-1-i]*=i/SR/.4;R[N-1-i]*=i/SR/.4}mem.clear();EL=ER=null;return[L,R]}
return{gera,SR,T,notas}};
if(typeof module!='undefined')module.exports=FONTE;
if(typeof window=='undefined')return;
let ac=null,mestre=null,W=null,motor=null,atual=null,quer='',ocup=null;const buf=new Map,fila=[],pos={};
const chega=(n,a)=>{ocup=null;if(a){const b=ac.createBuffer(2,a[0].length,22050);b.getChannelData(0).set(a[0]);b.getChannelData(1).set(a[1]);buf.set(n,b);
// guarda no máximo 5 temas; larga o que não toca há mais tempo
for(const k of buf.keys())if(buf.size>6&&k!=n&&k!=quer&&k!='batalha'&&k!='vitoria'&&k!='captura'&&k!='pedaco'&&k!='quebra'&&(!atual||atual.n!=k)){buf.delete(k);break}}segue();if(n==quer)poe(n)};
const segue=()=>{if(ocup||!fila.length)return;ocup=fila.shift();if(buf.has(ocup)){ocup=null;return segue()}if(W)W.postMessage(ocup);else{const n=ocup;setTimeout(()=>{motor=motor||FONTE();chega(n,motor.gera(n))},50)}};
const pede=(n,ja)=>{if(buf.has(n)||ocup==n)return;const i=fila.indexOf(n);if(i>=0){if(!ja)return;fila.splice(i,1)}ja?fila.unshift(n):fila.push(n);segue()};
const solta=(x,s)=>{const t=ac.currentTime;pos[x.n]=((t-x.t0)%x.b.duration+x.b.duration)%x.b.duration;x.g.gain.cancelScheduledValues(t);x.g.gain.setTargetAtTime(0,t,s/3);x.s.stop(t+s*2)};
function poe(n){if(!ac||MUSICA.mudo()||atual&&atual.n==n)return;const b=buf.get(n);if(!b)return pede(n,1);const luta=n=='batalha'||n=='chefe',s=ac.createBufferSource(),g=ac.createGain(),t=ac.currentTime,o=luta?0:(pos[n]||0);if(atual)solta(atual,luta?.35:1.1);s.buffer=b;s.loop=true;s.connect(g);g.connect(mestre);g.gain.setValueAtTime(0,t);g.gain.linearRampToValueAtTime(1,t+(luta?.25:1.6));s.start(t,o);atual={n,s,g,b,t0:t-o}}
const cala=()=>{if(atual){solta(atual,.3);atual=null}};
window.MUSICA={mudo:()=>false,
liga(c){if(ac)return;ac=c;mestre=c.createGain();mestre.gain.value=.55;mestre.connect(c.destination);try{W=new Worker(URL.createObjectURL(new Blob(['const M=('+FONTE+')();onmessage=e=>{const a=M.gera(e.data);postMessage([e.data,a],a?[a[0].buffer,a[1].buffer]:[])}'],{type:'text/javascript'})));W.onmessage=e=>chega(...e.data);W.onerror=()=>{W=null;const n=ocup;ocup=null;if(n)fila.unshift(n);segue()}}catch(x){W=null}
document.addEventListener('visibilitychange',()=>document.hidden?ac.suspend():ac.resume())},
tema(n){if(!ac)return;if(MUSICA.mudo())return cala();if(n!=quer){quer=n;if(buf.has(n))poe(n);else pede(n,1)}else if(!atual)poe(n);if(n!='batalha'&&n!='chefe'&&buf.has(n)){pede('batalha');pede('vitoria');pede('captura')}},
prepara:n=>ac&&!MUSICA.mudo()&&pede(n),
// música curta por cima, com o tema mais baixo
toque(n){const b=buf.get(n);if(!ac||MUSICA.mudo()||!b)return false;const s=ac.createBufferSource(),g=ac.createGain(),t=ac.currentTime;s.buffer=b;g.gain.value=.9;s.connect(g);g.connect(ac.destination);s.start();mestre.gain.cancelScheduledValues(t);mestre.gain.setTargetAtTime(.12,t,.06);mestre.gain.setTargetAtTime(.55,t+b.duration*.7,.6);return true},
get agora(){return atual&&atual.n},get prontos(){return[...buf.keys()]}};
})();
