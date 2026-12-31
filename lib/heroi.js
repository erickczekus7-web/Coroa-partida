// Progressão do herói: nível, experiência, talentos em constelação e habilidades de cada caminho.
// No jogo fica dentro do progresso (S.heroi). O protótipo do painel de teste guarda à parte (coroa_campo).
window.HEROI=(()=>{
const VAZIO=()=>({l:1,xp:0,no:{},eq:{}}),TETO=30;let P=VAZIO(),jogo=1;const grava=()=>{if(jogo)return save();try{localStorage.setItem('coroa_campo',JSON.stringify(P))}catch(e){}};
// progresso do jogo: quem já tinha criaturas treinadas começa no nível delas, com os pontos para gastar
const liga=()=>{jogo=1;if(!S.heroi)S.heroi={...VAZIO(),l:S.guia>8&&S.team.length?Math.max(1,Math.min(TETO,Math.max(...S.team.map(m=>m.l)))):1};P=S.heroi};
const prot=()=>{jogo=0;P=VAZIO();try{const q=JSON.parse(localStorage.getItem('coroa_campo'));if(q&&q.l>0)P={...VAZIO(),...q}}catch(e){}};
// confere o que veio de um progresso guardado
const limpo=q=>{if(!q||!(q.l>0))return undefined;const l=Math.min(TETO,Math.floor(q.l)),o={l,xp:Math.max(0,+q.xp||0),no:{},eq:{}};let g=0;for(const k in q.no||{})if(NO[k]){const n=Math.max(0,Math.min(3,q.no[k]|0));if(n&&(g+=n)<l)o.no[k]=n}for(const k in HAB)if(Array.isArray((q.eq||{})[k]))o.eq[k]=q.eq[k].filter(i=>HAB[k][i]).slice(0,2);if(HAB[q.via])o.via=q.via;return o};
// ---- habilidades: nível em que abre, custo em brasas ----
const HAB={
guardiao:[
 {nome:'Provocar',nv:1,ic:'M4 9v6l5 1 5 4V4L9 8zM17 8c2 2 2 6 0 8M19.500 5c4 4 4 10 0 14',c:1,usa:'Todos atacam você e o escudo sobe. Bloquear na hora certa atordoa.'},
 {nome:'Investida',nv:5,ic:'M4 5l7 2.500v5c0 4-3.500 6.500-7 7.500zM14 8h7M14 12h5M14 16h7',c:2,usa:'Avança com o escudo, empurra e deixa quase tonto.'},
 {nome:'Muralha',nv:10,ic:'M3 20V9h3V6h3v3h6V6h3v3h3v11zM3 14h18M9 9v5M15 14v6',c:2,usa:'Você e o monstro sofrem metade do dano por 5 segundos.'},
 {nome:'Terremoto',nv:16,ic:'M12 2v8M8 7l4 4 4-4M3 14l5 2-2 5M21 14l-5 2 2 5M12 14v7',c:3,usa:'Salta e quebra o chão: fere, para e tonteia todos em volta.'},
 {nome:'Bastião',nv:24,ic:'M12 2l9 3v6c0 6-4 9-9 11-5-2-9-5-9-11V5zM12 7l1.500 3.500 3.500.3-2.700 2.300.9 3.600-3.200-2-3.200 2 .9-3.600L7 10.800l3.500-.3z',c:4,usa:'Por 6 segundos você não cai, chama todos e devolve parte do dano.'}],
curandeiro:[
 {nome:'Raio de luz',nv:1,ic:'M3 21 14 10M14 10l1-5 1.500 3.500L20 10l-3.500 1.500L15 15zM5 13l2 .5M10 18l.5 2',c:1,usa:'Atravessa os inimigos e cura vocês dois por acerto.'},
 {nome:'Bênção',nv:5,ic:'M12 21C5 16 3 12 3 8.500 3 5 8 3 12 8c4-5 9-3 9 .5 0 3.500-2 7.500-9 12.500zM12 10v6M9 13h6',c:2,usa:'Círculo no chão que cura quem estiver dentro.'},
 {nome:'Laço de vida',nv:10,ic:'M7 12c0-3 4-3 5 0s5 3 5 0-4-3-5 0-5 3-5 0zM3 12h2M19 12h2',c:2,usa:'Por 8 segundos, seu dano cura o monstro e um pouco você.'},
 {nome:'Prisão de luz',nv:16,ic:'M5 21V8M10 21V5M14 21V5M19 21V8M3 21h18M5 8c0-6 14-6 14 0',c:3,usa:'Prende o alvo e quem estiver perto dele por 2,4 segundos.'},
 {nome:'Renascer',nv:24,ic:'M12 21v-9M12 12c-5 0-8-3-8-8 5 0 8 3 8 8zM12 12c5 0 8-3 8-8-5 0-8 3-8 8M7 21h10',c:4,usa:'Levanta os monstros caídos e cura todo mundo.'}],
cacador:[
 {nome:'Giro',nv:1,ic:'M20 12a8 8 0 1 1-3-6.200M20 3v5h-5M12 9v6M9 12h6',c:1,usa:'Corta todos em volta de você.'},
 {nome:'Salto',nv:5,ic:'M13 2 5 13h6l-1 9 9-12h-6z',c:2,usa:'Golpe forte de longe. Dói quase o dobro em inimigo tonto.'},
 {nome:'Adagas',nv:10,ic:'M3 21l3-3M5 16l3 3L21 5l-1-1zM12 21l2-2M3 12l2-2',c:2,usa:'Lança três lâminas em leque, de longe.'},
 {nome:'Marca da caça',nv:16,ic:'M12 5a7 7 0 1 0 0 14 7 7 0 0 0 0-14M12 2v5M12 17v5M2 12h5M17 12h5',c:2,usa:'Por 8 segundos o alvo sofre 35% a mais de todo mundo.'},
 {nome:'Tempestade',nv:24,ic:'M4 6h13a3 3 0 1 0-3-3M3 11h17M5 16h10a3 3 0 1 1-3 3',c:4,usa:'Vira um redemoinho de lâminas. Você anda enquanto corta.'}]};
// ---- talentos: [nome, texto de cada ponto, x, y, ligações] ----
const NO={
g1:['Couro duro','+8% de vida',180,196,[]],g2:['Casca grossa','−5% de dano sofrido',92,142,['g1']],g3:['Voz de comando','monstro sofre −8% de dano',268,142,['g1']],g4:['Reflexo','mais tempo para a defesa perfeita',92,62,['g2']],g5:['Golpe pesado','inimigo fica tonto 10% mais rápido',268,62,['g3']],g6:['Vingança','+25% de dano por 4 s após defesa perfeita',180,26,['g4','g5']],
c1:['Mão leve','+10% em toda cura',180,196,[]],c2:['Fé','+10% de energia ganha',92,132,['c1']],c3:['Elo','seus acertos curam 1,2% do monstro',268,132,['c1']],c4:['Alcance','+8% de alcance do cajado',104,44,['c2']],c5:['Fôlego longo','efeitos duram 10% a mais',256,44,['c3']],c6:['Luz severa','+8% de dano do cajado',180,86,['c4','c5']],
k1:['Lâmina','+6% de dano',62,192,[]],k2:['Pés leves','esquiva volta 12% antes',146,142,['k1']],k3:['Emboscada','+25% de dano em quem não viu você',86,68,['k2']],k4:['Sede','derrotar cura 5% da sua vida',250,188,['k2']],k5:['Dupla mortal','+12% no golpe em dupla',220,92,['k2']],k6:['Fúria','+15% de dano com pouca vida',300,30,['k5']]};
const LETRA={guardiao:'g',curandeiro:'c',cacador:'k'},falta=()=>26+P.l*32,gastos=()=>Object.values(P.no).reduce((a,b)=>a+b,0),pontos=()=>P.l-1-gastos(),t=id=>P.no[id]||0;
const pode=id=>pontos()>0&&t(id)<3&&(!NO[id][4].length||NO[id][4].some(k=>t(k)>0));
const abertas=via=>HAB[via].map((h,i)=>i).filter(i=>HAB[via][i].nv<=P.l);
// as duas da luta: as que o jogador escolheu ou, na falta, as primeiras abertas
const eq=via=>{const a=abertas(via),e=(P.eq[via]||[]).filter(i=>a.includes(i));for(const i of a)if(e.length<2&&!e.includes(i))e.push(i);return P.eq[via]=e.slice(0,2)};
function ganha(xp){const r=[];if(P.l>=TETO)return r;P.xp+=Math.round(xp);while(P.xp>=falta()&&P.l<TETO){P.xp-=falta();P.l++;r.push(P.l)}if(P.l>=TETO)P.xp=0;grava();return r}
const poe=l=>{const n={...VAZIO(),l};if(jogo)P=S.heroi=Object.assign(n,{via:P.via});else P=n;grava()};
const soma=id=>{if(!pode(id))return false;P.no[id]=t(id)+1;grava();return true},zera=()=>{P.no={};grava()};
const troca=(via,i)=>{const e=eq(via);if(e.includes(i)||HAB[via][i].nv>P.l)return false;P.eq[via]=e.length<2?[...e,i]:[e[1],i];grava();return true};
// ---- tela: constelação de um lado, habilidades do outro ----
const CEU=[...Array(46)].map((_,i)=>[(i*83.7+17)%356+2,(i*47.3+31)%226+2,.5+(i*7%5)*.22]);
let ab='guardiao',sel_=null;
function tela(pain,VIA,via,fim,segue){ab=via;sel_=LETRA[via]+'1';const pinta=()=>{const L=LETRA[ab],ids=Object.keys(NO).filter(k=>k[0]==L),pt=pontos(),cor=VIA[ab].cor;
const linhas=ids.flatMap(id=>NO[id][4].map(k=>`<line x1="${NO[k][2]}" y1="${NO[k][3]}" x2="${NO[id][2]}" y2="${NO[id][3]}" class="${t(k)&&t(id)?'v':t(k)?'q':''}"/>`)).join('');
const est=ids.map(id=>{const[n,,x,y]=NO[id],r=t(id);return`<g data-n="${id}" class="${r?'v':pode(id)?'q':''}${sel_==id?' s':''}" role="button" aria-label="${n}, ${r} de 3"><circle cx="${x}" cy="${y}" r="26" class="t"/><circle cx="${x}" cy="${y}" r="16" class="a"/><path d="M${x} ${y-11}l2.700 8.300 8.300 2.700-8.300 2.700L${x} ${y+11}l-2.700-8.300-8.300-2.700 8.300-2.700z"/>${[0,1,2].map(i=>`<circle cx="${x-8+i*8}" cy="${y+22}" r="2.700" class="p${i<r?' c':''}"/>`).join('')}<text x="${x}" y="${y+37}">${n}</text></g>`}).join('');
const e=eq(ab),s=NO[sel_]?sel_:L+'1';
pain.innerHTML=`<div class="cx he" style="--c:${cor}"><div class="cab"><b>Nível ${P.l}</b><i class="vx"><s style="transform:scaleX(${P.l>=TETO?1:P.xp/falta()})"></s></i><span class="${pt?'on':''}">${pt==1?'1 ponto':pt+' pontos'}</span>${Object.entries(VIA).map(([k,v])=>`<button data-v="${k}" class="${k==ab?'a':''}">${v.nome}</button>`).join('')}</div>
<div class="du"><div><svg class="ct" viewBox="0 0 360 240">${CEU.map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" class="f"/>`).join('')}${linhas}${est}</svg><div class="ex"><p><b>${NO[s][0]}</b> ${t(s)} de 3<br>${NO[s][1]} por ponto</p><button class="mais" ${pode(s)?'':'disabled'}>${t(s)>2?'Completo':pt<1?'Sem pontos':pode(s)?'Pôr ponto':'Acenda a anterior'}</button></div></div>
<div class="hs">${HAB[ab].map((h,i)=>{const f=h.nv>P.l;return`<button data-h="${i}" class="${e.includes(i)?'a':''}${f?' f':''}"><svg viewBox="0 0 24 24"><path d="${h.ic}"/></svg><span><b>${h.nome}</b> <em>${'●'.repeat(h.c)}</em><br>${f?'Abre no nível '+h.nv:h.usa}</span>${e.includes(i)?'<u>em uso</u>':''}</button>`}).join('')}</div></div>
<div class="bs"><button class="a" data-f="1">Voltar</button><button data-z="1" ${gastos()?'':'disabled'}>Refazer pontos</button>${segue&&ab!=via?`<button data-c="1">Lutar como ${VIA[ab].nome}</button>`:''}</div></div>`};
pinta();pain.onclick=v=>{const q=k=>v.target.closest('['+k+']');let x;if(x=q('data-n'))sel_=x.dataset.n;else if(x=q('data-v')){ab=x.dataset.v;sel_=LETRA[ab]+'1'}else if(x=q('data-h'))troca(ab,+x.dataset.h)&&SOM.toca('esquiva',.2,0,0,1.5);else if(v.target.closest('.mais')){if(soma(sel_))[659,880,1175].forEach((f,i)=>tom(f,.22,'sine',.05,i*.06))}else if(q('data-z'))zera();else if(q('data-c')){via=ab;segue(ab);toca([523,659,784])}else if(q('data-f')){pain.onclick=null;return fim()}else return;pinta()}}
const CSS=`#cp .he{width:min(880px,97vw);max-width:none;padding:8px 12px}#cp .he button{font:700 14px Georgia,serif}#cp .cab{display:flex;align-items:center;gap:8px;margin-bottom:6px;flex-wrap:wrap}#cp .cab>b{color:#ffe08a;font-size:18px}#cp .cab .vx{width:84px;height:7px;background:#0b0814;border:1px solid #7a6aa0;border-radius:5px;overflow:hidden}#cp .cab .vx s{display:block;height:100%;background:#7fd0ff;transform-origin:0 0}#cp .cab span{margin-right:auto;opacity:.75;font-size:14px}#cp .cab span.on{opacity:1;color:#2a1400;background:#ffd860;border-radius:9px;padding:1px 9px;font-weight:700}#cp .cab button{min-height:36px;padding:4px 12px;opacity:.7}#cp .cab button.a{opacity:1;box-shadow:0 0 0 2px #ffd860}
#cp .du{display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:12px;text-align:left}#cp .ct{width:100%;height:auto;max-height:53vh;display:block;background:radial-gradient(ellipse at 50% 60%,color-mix(in srgb,var(--c) 34%,#0c0a1c),#0a0818 78%);border-radius:10px;border:1px solid #4a3f70;touch-action:manipulation}.ct .f{fill:#cfd8ff;opacity:.45}.ct line{stroke:#5a5480;stroke-width:1.5;stroke-dasharray:3 4}.ct line.q{stroke:#a99ad8}.ct line.v{stroke:#ffe9a0;stroke-width:2.4;stroke-dasharray:none}.ct .t{fill:#0000}.ct .a{fill:#1a1533;stroke:#5a5480;stroke-width:1.5}.ct path{fill:#6a6390}.ct .q .a{stroke:#ffe08a}.ct .q path{fill:#cdbff5}.ct .v .a{fill:var(--c);stroke:#ffe9a0}.ct .v path{fill:#fff8d8}.ct .s .a{stroke:#fff;stroke-width:3}.ct g{cursor:pointer}.ct .p{fill:#3a3360}.ct .p.c{fill:#ffe08a}.ct text{fill:#eee4ff;font:700 12px Georgia,serif;text-anchor:middle;paint-order:stroke;stroke:#0a0818;stroke-width:3px}
#cp .ex{display:flex;align-items:center;gap:8px;margin-top:6px}#cp .ex p{flex:1;margin:0;font-size:14px;line-height:1.25}#cp .ex p b{color:#ffe08a}#cp .ex button{flex:none}#cp .hs{display:flex;flex-direction:column;gap:5px}#cp .hs button{display:flex;align-items:center;gap:9px;text-align:left;padding:4px 9px;min-height:50px;color:#fff4d8;background:linear-gradient(#352c54,#1d1636);font-weight:400;font-size:13px;line-height:1.22;position:relative;border:1.5px solid #4a3f70}#cp .hs button.a{border-color:#ffd860;background:linear-gradient(#54431f,#2c2140)}#cp .hs button.f{opacity:.55}#cp .hs svg{flex:none;width:36px;height:36px;padding:7px;box-sizing:border-box;border-radius:50%;background:radial-gradient(circle at 50% 55%,var(--c),#120c1e 128%);border:2px solid #e6c56a;fill:none;stroke:#fffaf0;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}#cp .hs span{flex:1}#cp .hs b{color:#ffe08a;font-size:14px}#cp .hs em{font-style:normal;color:#7fd8ff;letter-spacing:1px;font-size:11px}#cp .hs u{text-decoration:none;font-size:12px;color:#ffd860;font-weight:700;white-space:nowrap}#cp .he .bs{margin-top:7px}
@media(orientation:portrait){#cp .du{grid-template-columns:1fr}}`;
return{liga,prot,limpo,get l(){return P.l},get xp(){return P.xp},HAB,NO,LETRA,TETO,t,falta,pontos,abertas,eq,ganha,poe,soma,zera,troca,tela,CSS}})();
