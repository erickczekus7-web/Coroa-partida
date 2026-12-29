// sons do jogo: cada som é calculado uma vez, fora da linha principal (Worker), guardado e só tocado depois
(()=>{
const FONTE=function(){
const SR=24000,TAU=6.283185307;
function gera(nome){let sem=0;for(const c of nome)sem=(sem*31+c.charCodeAt(0))>>>0;sem=sem%2147483646+1;const rnd=()=>(sem=sem*16807%2147483647)/2147483647;
let B;const novo=s=>B=new Float32Array(Math.ceil(s*SR));
// curva: lista [tempo, valor, ...]
const cv=(L,t)=>{if(typeof L=='number')return L;if(t<=L[0])return L[1];for(let i=2;i<L.length;i+=2)if(t<L[i]){const q=(t-L[i-2])/(L[i]-L[i-2]);return L[i-1]+(L[i+1]-L[i-1])*q}return L[L.length-1]};
const env=(t,a,d,k=5)=>t<0?0:t<a?t/a:Math.exp(-(t-a)/d*k)*Math.max(0,Math.min(1,(d*1.1-(t-a))/(d*.1)));
// ruído filtrado: faixa central f (curva), largura q, tipo 0 grave 1 faixa 2 agudo
const ru=(t0,dur,v,f,q=1,tp=1,a=.005,k=5,mod)=>{let l=0,b=0;const n=Math.min(B.length,Math.floor((t0+dur*1.1+a)*SR)),FM=.85*(Math.sqrt(1/q/q+4)-1/q);for(let i=Math.max(0,Math.floor(t0*SR));i<n;i++){const t=i/SR-t0,F=Math.min(FM,2*Math.sin(Math.PI*Math.min(.16,cv(f,t)/SR))),x=rnd()*2-1;let h;for(let z=0;z<2;z++){h=x-l-b/q;b+=F*h;l+=F*b}B[i]+=v*(tp==0?l:tp==1?b*.8:h)*env(t,a,dur,k)*(mod?mod(t):1)}};
const FO=[x=>Math.sin(x*TAU),x=>{x-=Math.floor(x);return 4*Math.abs(x-.5)-1},x=>{x-=Math.floor(x);return (2*x-1)*.8},x=>Math.tanh(3*Math.sin(x*TAU))*.7];
// tom com frequência em curva; fm = [razão, profundidade]
const to=(t0,dur,v,f,w=0,a=.004,k=5,fm,vib)=>{let p=0,p2=0;const n=Math.min(B.length,Math.floor((t0+dur*1.1+a)*SR)),g=FO[w];for(let i=Math.max(0,Math.floor(t0*SR));i<n;i++){const t=i/SR-t0,q=cv(f,t)*(vib?1+vib[1]*Math.sin(t*TAU*vib[0]):1);p+=q/SR;let x=p;if(fm){p2+=q*fm[0]/SR;x+=fm[1]*Math.sin(p2*TAU)*env(t,a,dur,k)}B[i]+=v*g(x)*env(t,a,dur,k)}};
const graos=(n,t0,t1,fn)=>{for(let i=0;i<n;i++)fn(t0+(t1-t0)*rnd(),rnd(),rnd())};
const sino=(t0,f,v,d)=>[1,2.76,5.4,8.9].forEach((r,i)=>f*r<11000&&to(t0,d/(1+i*.7),v/(1+i*1.2),f*r,0,.001));
const eco=(m,fb=.4,ts=[.029,.037,.053,.071])=>{const S=B.slice();for(const s of ts){const n=Math.floor(s*SR),D=new Float32Array(n);let lp=0;for(let i=0;i<S.length;i++){const y=D[i%n];lp+=(y-lp)*.5;D[i%n]=S[i]+lp*fb;B[i]+=y*m/ts.length*1.6}}};
const batida=(t,f,v,d)=>{to(t,d,v,[0,f*2.4,.03,f,d,f*.6]);ru(t,.03,v*.6,1800,.8)};
const J={
// ---- poderes: l = lançar, i = impacto
l0(){novo(.8);ru(0,.6,.7,[0,300,.16,1500,.6,350],.9,1,.09,3,t=>.8+.2*Math.sin(t*90));ru(0,.6,.8,[0,180,.15,420,.6,120],1,0,.06,3);graos(18,.08,.6,(t,a)=>ru(t,.012,.25+.3*a,2500+3000*a,2));eco(.2)},
i0(){novo(1.1);to(0,.6,.95,[0,150,.08,62,.6,34]);ru(0,.7,1,[0,2600,.10,700,.7,140],.8,0,.003,5);ru(.02,.5,.4,[0,1800,.5,500],.8,1,.01,4);graos(26,.08,.8,(t,a)=>ru(t,.01,.35*a*(1-t),3000+3500*a,2));eco(.3)},
l1(){novo(1);ru(0,.8,.8,[0,350,.25,1100,.8,500],1.3,1,.20,3,t=>.75+.25*Math.sin(t*38+Math.sin(t*11)*2));ru(0,.75,.7,[0,160,.3,420,.7,200],1,0,.2,3);graos(14,.1,.75,(t,a,b)=>to(t,.05,.14,[0,380+700*a,.05,700+1300*b]));eco(.25)},
i1(){novo(1.1);ru(0,.55,.75,[0,5200,.12,2600,.5,1300],.7,1,.004,4);ru(0,.4,.9,[0,900,.4,240],.9,0,.004,5);to(0,.2,.6,[0,190,.2,70]);graos(20,.10,.85,(t,a,b)=>to(t,.045,.22*(1-t*.8),[0,420+800*a,.045,900+1500*b]));eco(.3)},
l2(){novo(.7);graos(26,0,.5,(t,a)=>ru(t,.035,.45,2600+3500*a,1.2,1,.008));to(0,.45,.22,[0,70,.45,125],2,.08,3,null,[23,.12]);eco(.15)},
i2(){novo(1);to(0,.3,.65,[0,120,.3,50]);for(const[t,f]of[[0,92],[.06,121],[.13,78]])to(t,.34,.30,[0,f,.34,f*1.8],2,.02,4,null,[31,.2]);graos(9,0,.4,(t,a)=>ru(t,.014,.9,1100+1500*a,2.2));graos(34,.05,.75,(t,a)=>ru(t,.03,.35*(1-t*.8),3200+3500*a,1.2,1,.006));eco(.2)},
l3(){novo(1);ru(0,.85,1.1,[0,350,.3,1150,.5,800,.85,400],2.2,1,.25,2.6,t=>.7+.3*Math.sin(t*42));ru(0,.8,.35,[0,1800,.3,3600,.8,1500],1.6,1,.22,3);eco(.3)},
i3(){novo(1.3);ru(0,1.05,1.2,[0,500,.15,1300,.5,650,.75,1200,1.05,350],2.4,1,.08,2.4,t=>.65+.35*Math.sin(t*46));ru(0,.9,.5,[0,260,.9,120],1,0,.05,3);ru(0,.9,.3,[0,3000,.4,4200,.9,1800],2,1,.12,3);eco(.3)},
l4(){novo(.7);ru(0,.5,1,[0,90,.4,210],1.2,0,.2,2.5,t=>.7+.3*Math.sin(t*70));graos(16,.05,.5,(t,a)=>ru(t,.02,.4,350+900*a,1.6));eco(.12)},
i4(){novo(1.2);for(const[t,f,v]of[[0,58,1],[.07,74,.7],[.15,50,.7]]){batida(t,f,v,.4);ru(t,.16,.9*v,[0,1300,.16,260],.8,0)}graos(44,.1,.95,(t,a)=>ru(t,.018+.02*a,.75*(1.05-t),300+1500*a*a,1.8));eco(.25)},
l5(){novo(.8);ru(0,.45,.8,[0,900,.2,3800,.45,1400],1.8,1,.12,3);to(0,.5,.16,[0,240,.4,900],2,.1,3);eco(.2)},
i5(){novo(1.1);batida(0,85,.8,.25);for(const f of[523,811,1187,1733])sino(0,f*(1+.01*rnd()),.16,.8);ru(0,.09,.8,4200,1);graos(12,.03,.35,(t,a)=>ru(t,.008,.4,5000+3000*a,3));eco(.3)},
l6(){novo(1);for(const f of[98,103.5,147,155])to(0,.85,.17,[0,f*1.5,.85,f*.8],2,.3,3);ru(0,.8,.55,[0,2400,.6,300],3,1,.45,4);eco(.45,.55)},
i6(){novo(1.3);to(0,.8,.8,[0,120,.8,33]);for(const f of[196,207,277,294])to(0,.9,.12,[0,f,.9,f*.52],1,.03,3,null,[6,.03]);ru(.02,.8,.55,[0,700,.2,1500,.8,250],4,1,.10,3);eco(.5,.6)},
l7(){novo(.9);[523,659,784,1047,1319].forEach((f,i)=>to(i*.03,.6,.13,[0,f*.94,.12,f],0,.12,3,null,[6,.006]));ru(0,.6,.3,[0,2000,.5,7000],2,1,.3,3);eco(.35,.55)},
i7(){novo(1.3);to(0,.6,.35,[0,1600,.09,520,.6,260],3,.004,4,null,[50,.03]);[523,784,1047,1568].forEach(f=>to(0,1,.13,f,0,.01,4,[2,.12]));ru(0,.5,.5,[0,6500,.5,1500],1,1,.004,4);to(0,.3,.6,[0,160,.3,55]);eco(.4,.55)},
l8(){novo(.8);graos(9,0,.35,(t,a)=>sino(t,1700+2300*a,.10,.35));ru(0,.5,.5,[0,2500,.4,6500],2,1,.2,3);eco(.35,.5)},
i8(){novo(1.2);ru(0,.05,1,3800,.8);graos(7,0,.12,(t,a)=>ru(t,.02,.9,1800+2600*a,2.5));graos(18,.01,.6,(t,a)=>sino(t,1500+3200*a,.17*(1-t),.4));to(0,.22,.6,[0,170,.22,62]);eco(.4,.5)},
l9(){novo(.8);to(0,.6,.3,[0,330,.3,660,.6,440],0,.1,3,[1.41,.6],[9,.03]);graos(10,.05,.55,(t,a)=>to(t,.06,.2,[0,250+450*a,.06,520+700*a]));eco(.35,.5)},
i9(){novo(1.2);to(0,.5,.5,[0,150,.5,60]);to(0,.8,.28,[0,392,.8,294],0,.01,4,[1.41,.9],[7,.04]);graos(26,.03,.95,(t,a,b)=>to(t,.05+.05*b,.24*(1-t*.6),[0,150+420*a,.08,360+700*a]));ru(0,.6,.35,[0,800,.6,2200],1.6,1,.08,3);eco(.35,.5)},
// ---- corpo a corpo
garra(){novo(.4);[0,.035,.07].forEach((t,i)=>{ru(t,.11,1,[0,1500+i*300,.05,4300,.11,1900],1.7,1,.018,4);ru(t+.02,.05,.5,6000,1.2)});eco(.12)},
lamina(){novo(.8);for(const t of[0,.15]){ru(t,.16,1,[0,1300,.07,5200,.16,2200],2.4,1,.04,4);sino(t+.05,2350+t*2200,.07,.45)}eco(.2)},
soco(){novo(.4);ru(0,.12,.8,[0,500,.07,1500,.12,700],1.4,1,.05,4);batida(.07,88,1,.16);ru(.07,.05,.8,1300,.9);eco(.12)},
porrada(){novo(.7);ru(0,.18,.8,[0,300,.1,900,.18,400],1.3,1,.09,4);batida(.10,58,1.1,.32);ru(.10,.14,.9,[0,1500,.14,260],.8,0);graos(10,.13,.4,(t,a)=>ru(t,.015,.35,500+900*a,1.8));eco(.2)},
mordida(){novo(.35);ru(0,.07,.5,[0,700,.07,2200],1.4,1,.04);for(const t of[.065,.085]){ru(t,.022,1,2100,2.6);to(t,.03,.6,[0,900,.03,300])}batida(.07,120,.6,.09);eco(.10)},
chifre(){novo(.5);ru(0,.12,.7,[0,400,.1,1300],1.4,1,.07);to(.08,.06,.7,[0,620,.06,410]);to(.095,.05,.5,[0,820,.05,560]);batida(.08,72,1,.2);eco(.15)},
estocada(){novo(.45);ru(0,.13,1.1,[0,1000,.08,4800,.13,3000],2.8,1,.06,5);batida(.09,130,.6,.08);sino(.09,3100,.06,.25);eco(.15)},
lingua(){novo(.4);to(0,.16,.5,[0,210,.09,760,.16,330],1,.01,4);ru(.09,.03,1,1700,1.4);to(.09,.06,.5,[0,340,.06,120]);eco(.08)},
flecha(){novo(.5);to(0,.16,.55,[0,215,.16,190],2,.001,7,null,[34,.08]);ru(.01,.02,.8,2600,1.6);ru(.02,.22,.6,[0,2600,.2,5200],4,1,.05,4);eco(.12)},
tiro(){novo(.9);ru(0,.05,1.2,4000,.6,0,.001);ru(0,.4,1.1,[0,2600,.4,200],.8,0,.001,6);to(0,.28,1,[0,170,.05,70,.28,38]);eco(.4,.5)},
bolha(){novo(.4);to(0,.12,.6,[0,150,.12,480],0,.01,4);batida(.08,95,.7,.12);ru(.08,.06,.5,900,1.2);eco(.12)},
// ---- luta
acerto(){novo(.3);batida(0,125,.9,.11);ru(0,.05,.9,[0,2600,.05,900],1)},
forte(){novo(.6);batida(0,74,1.1,.26);ru(0,.13,1,[0,3600,.13,500],.8);sino(.01,740,.13,.35);eco(.25)},
fraco(){novo(.2);batida(0,190,.5,.06);ru(0,.03,.3,1200,1)},
esquiva(){novo(.3);ru(0,.2,.8,[0,600,.08,2100,.2,900],1.6,1,.05,4)},
queda(){novo(.8);batida(.30,64,.9,.24);ru(.30,.2,.7,[0,900,.2,240],.9,0);batida(.46,80,.4,.12);to(0,.34,.22,[0,330,.34,120],1,.02,3);eco(.15)}};
if(nome[0]=='g'&&+nome.slice(1)>=0){// voz da criatura: família (timbre, sílabas) e porte (grave quando evolui)
const i=+nome.slice(1),F=VOZ[i]||['rosna',200];const[tp,f,k=1]=F,v=1+(i%5)*.02;novo(1);
const voz=(t0,d,L,fo,rg,w=2)=>{const n0=Math.floor(t0*SR),n=Math.min(B.length-n0,Math.floor(d*1.1*SR));let p=0,s1=[0,0],s2=[0,0];for(let j=0;j<n;j++){const t=j/SR,q=cv(L,t/d)*v*(1+rg*.10*(rnd()-.5)+.012*Math.sin(t*36));p+=q/SR;let x=FO[w](p)*(1-rg*.5)+(rnd()*2-1)*rg*.6;x*=1-rg*.45*(.5+.5*Math.sin(t*TAU*(26+f*.06)));let o=0;[[fo[0],s1,6],[fo[1],s2,7]].forEach(([c,s,Q])=>{const G=2*Math.sin(Math.PI*Math.min(.15,cv(c,t/d)/SR)),h=x-s[0]-s[1]/Q*2.2;s[1]+=G*h;s[0]+=G*s[1];o+=s[1]});B[n0+j]+=o*.55*Math.min(1,t/.025)*Math.min(1,(d*1.08-t)/(d*.35))}};
({mia(){voz(0,.5,[0,f,.3,f*1.55,1,f*.8],[[0,700,.4,1300,1,600],[0,1500,.4,2500,1,1300]],.18)},
rosna(){voz(0,.65,[0,f,.25,f*1.35,1,f*.7],[[0,380,.3,820,1,350],[0,1000,.3,1700,1,800]],.55);to(0,.5,.2,[0,f*.5,.5,f*.33],2,.05,3)},
ruge(){voz(0,.85,[0,f,.2,f*1.5,1,f*.6],[[0,350,.25,900,1,300],[0,900,.25,1900,1,700]],.75);to(0,.7,.35,[0,f*.6,.7,f*.35],2,.06,3)},
gane(){voz(0,.17,[0,f,.4,f*1.4,1,f],[700,1700],.2);voz(.21,.30,[0,f*1.1,.4,f*1.6,1,f*.9],[800,1900],.2)},
bale(){voz(0,.7,[0,f,.3,f*1.25,1,f*.95],[[0,600,.5,900,1,650],1800],.10,1);to(.05,.55,.12,[0,f*2,.5,f*1.9],0,.1,3,null,[9,.03])},
pia(){for(const t of[0,.14,.30])to(t,.11,.5,[0,f*3,.04,f*4.6,.11,f*3.4],0,.012,4);ru(0,.4,.05,5000,2)},
ri(){for(let j=0;j<4;j++)voz(j*.12,.10,[0,f*(1.5-j*.12),1,f*(1.1-j*.08)],[700+j*60,1900],.25)},
fala(){voz(0,.16,[0,f,1,f*1.2],[500,1300],.25);voz(.19,.32,[0,f*1.3,.3,f*1.1,1,f*.75],[[0,800,1,450],1600],.25)},
sopra(){for(const r of[1,1.5,2.01])to(0,.8,.22/r,[0,f*r,.35,f*r*1.35,.8,f*r*.9],0,.2,3,null,[5,.02]);ru(0,.7,.25,[0,900,.4,2200,.7,1000],4,1,.25,3)},
sibila(){const g=f<200?.8:1;for(const[t,k]of[[0,1],[.17,1.22]]){ru(t,.55,.9,[0,3000*g*k,.08,5600*g*k,.55,4100*g*k],1.8,1,.05,3);ru(t+.05,.45,.3,[0,1500*g*k,.45,1100*g*k],3,1,.08,3)}voz(.02,.6,[0,f*.8,.3,f,1,f*.6],[500,1500],.9)},
buzio(){for(const[r,v]of[[1,.34],[2,.17],[3,.10],[4,.05]])to(0,1.05,v,[0,f*r*.62,.10,f*r*.98,.18,f*r,.70,f*r*1.02,1.05,f*r*.80],0,.09,3,null,[5,.012]);ru(0,.9,.10,[0,500,.3,1100,.9,500],3,1,.10,3)},
mar(){voz(0,.7,[0,f,.35,f*1.7,1,f*.75],[[0,400,.4,1000,1,380],1500],.25,0);to(0,.6,.3,[0,f*.8,.3,f*1.8,.6,f*.7],0,.08,3);graos(8,.1,.7,(t,a)=>to(t,.05,.2,[0,300+500*a,.05,700+900*a]))},
estala(){graos(9,0,.5,(t,a)=>{ru(t,.014,1,1500+1700*a,3.5);to(t,.02,.4,[0,500+500*a,.02,260])});voz(.1,.4,[0,f,1,f*.7],[900,2200],.7)},
coaxa(){for(const[t,d]of[[0,.20],[.26,.34]])for(let j=0;j<d*42;j++)to(t+j/42,.022,.7,[0,f*1.6,.022,f*1.2],1,.002,3);voz(.26,.34,[0,f,.5,f*1.3,1,f],[600,1200],.4)},
pedra(){to(0,.7,.6,[0,f*.5,.3,f*.7,.7,f*.4],2,.08,3,null,[17,.10]);graos(14,0,.55,(t,a)=>ru(t,.02,.6,300+800*a,2));sino(.05,f*5,.10,.8)},
sininho(){[1,1.25,1.5,2].forEach((r,j)=>sino(j*.07,f*3*r,.16,.6))}}[tp]||(()=>{}))();eco(.18+.1*(f<130),.45)}
else if(J[nome])J[nome]();else return null;
let m=0;for(const x of B)m=Math.max(m,Math.abs(x));const fim=Math.floor(.012*SR);for(let i=0;i<B.length;i++)B[i]=Math.tanh(B[i]/(m||1)*1.25)*.85*Math.min(1,(B.length-i)/fim);let r2=0;for(const x of B)r2+=x*x;r2=Math.sqrt(r2/B.length);if(r2>.17)for(let i=0;i<B.length;i++)B[i]*=.17/r2;return B}
const VOZ={0:['mia',330],1:['bale',420],2:['mia',210],3:['bale',300],4:['bale',210],5:['gane',430],6:['gane',340],7:['gane',300],8:['rosna',190],9:['ruge',125],10:['ri',260],11:['ruge',150],12:['fala',330],13:['pia',430],14:['pia',330],15:['fala',300],16:['fala',220],17:['rosna',170],18:['ruge',105],19:['ri',300],20:['sopra',165],21:['pia',520],22:['fala',250],23:['rosna',250],24:['ruge',170],25:['ruge',95],26:['sopra',390],27:['sopra',290],28:['mar',210],29:['mar',130],30:['estala',240],31:['estala',150],32:['fala',400],33:['fala',210],34:['rosna',125],35:['coaxa',190],36:['coaxa',120],37:['estala',330],38:['estala',210],39:['fala',180],40:['sininho',210],41:['pedra',170],42:['pedra',110],43:['pedra',90],44:['coaxa',260],45:['sopra',470],46:['mia',480],47:['ruge',160],48:['ruge',110],49:['buzio',185],50:['estala',300],51:['ruge',118],52:['mar',330],53:['sininho',330],54:['pia',640],55:['pia',250],56:['pia',400],57:['mar',420],58:['sibila',230],59:['sibila',110]};
return{gera,SR}};
if(typeof module!='undefined')module.exports=FONTE;
if(typeof window=='undefined')return;
let W=null,L=null;const buf=new Map,fila=new Map;let ac=null,saida=null;
const pede=n=>{if(buf.has(n)||fila.has(n))return;fila.set(n,0);if(W)W.postMessage(n);else setTimeout(()=>chega(n,(L=L||FONTE()).gera(n)),0)};
const chega=(n,a)=>{if(!a){fila.delete(n);return}const b=ac.createBuffer(1,a.length,24000);b.getChannelData(0).set(a);buf.set(n,b);const q=fila.get(n);fila.delete(n);if(q&&performance.now()-q.t<900)toca(n,q.v,q.p,0,q.r)};
// v = volume, p = lado (-1 a 1), at = atraso em segundos, r = velocidade
const ult={};function toca(n,v=.5,p=0,at=0,r=0){if(!ac||SOM.mudo())return;const ag=performance.now();if(ag-(ult[n]||-1e9)<160)return;ult[n]=ag;const b=buf.get(n);if(!b){pede(n);if(at<.05&&fila.has(n))fila.set(n,{t:performance.now(),v,p,r});return}const s=ac.createBufferSource(),g=ac.createGain();s.buffer=b;s.playbackRate.value=r||(.94+Math.random()*.12);g.gain.value=v;let u=g;if(ac.createStereoPanner){u=ac.createStereoPanner();u.pan.value=Math.max(-.8,Math.min(.8,p));g.connect(u)}s.connect(g);u.connect(saida);s.start(ac.currentTime+at)}
const lado=x=>(x-560)/560*.6;
window.SOM={mudo:()=>false,toca,
liga(c){if(ac)return;ac=c;saida=c.createDynamicsCompressor();saida.threshold.value=-14;saida.ratio.value=5;saida.attack.value=.003;saida.release.value=.12;saida.connect(c.destination);
try{W=new Worker(URL.createObjectURL(new Blob(['const L=('+FONTE+')();onmessage=e=>{const a=L.gera(e.data);postMessage([e.data,a],a?[a.buffer]:[])}'],{type:'text/javascript'})));W.onmessage=e=>chega(...e.data);W.onerror=()=>{W=null;const l=[...fila.keys()];fila.clear();l.forEach(pede)}}catch(x){W=null}
['acerto','forte','fraco','esquiva','queda'].forEach(pede)},
prepara(ids){if(ac)for(const i of ids){pede('g'+i);const t=VISUAL(i);pede('l'+t);pede('i'+t);pede(ESTILO[i]||'soco')}},
grito(i,p=0){toca('g'+i,.55,p,0,1)},
// golpe z ficou ativo
golpe(z){const i=z.o.m.i,l=lado(z.o.x);if(z.c=='#fff')return toca(ESTILO[i]||'soco',z.mv[0]=='Investida'?.34:.5,l);const t=VISG(z);toca((z.vx||z.vy)&&!z.beam||z.follow?'l'+t:'i'+t,z.r>90?.75:.55,lado(z.x))},
dano(o,d,mv,f){const l=lado(d.x);if(mv[1]&&!d.nuvem_)toca('i'+(mv[5]??VISUAL(o.m.i)),.42,l);toca(f>1?'forte':f<1?'fraco':'acerto',f>1?.6:.42,l)}};
})();
