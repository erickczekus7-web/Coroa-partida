// Equipamentos do herói: o que ele veste muda o corpo dele no jogo (modelos/equipa) e os números da luta.
// Progresso em S.eq: {tem:[ids], usa:{cabeca,corpo,botas,capa,arma}}
window.EQUIP=(()=>{
const E={},LUG={cabeca:'Cabeça',corpo:'Corpo',botas:'Botas',capa:'Capa',arma:'Arma'},BASE={cabeca:'',corpo:'c0',botas:'b0',capa:'k0',arma:'a0'};
// [lugar, nome, preço (0 = não se compra), efeitos, frase, onde achar]
const IT={
c0:['corpo','Colete de couro',0,{},'O seu, de sempre.'],
c5:['corpo','Traje do Bosque',320,{def:4,esq:8},'Couro verde e folhas costuradas à mão.'],
c1:['corpo','Cota da Guarda',480,{def:10},'Malha de aço com o sol de Aldoria no peito.'],
c3:['corpo','Manto do Sábio',640,{def:4,en:20},'As runas da barra brilham quando você se concentra.'],
c2:['corpo','Armadura de Aldoria',1400,{def:18},'Placas polidas, feitas para quem defende o reino.'],
c4:['corpo','Couraça de casca',0,{def:14,dano:6},'Casca de Carangax com volutas de ouro.','Às vezes cai de Carangui e de Carangax'],
h1:['cabeca','Capuz do Bosque',180,{esq:6,fu:8},'Quem usa some no meio das folhas.'],
h2:['cabeca','Elmo de ferro',220,{vida:8},'Simples e confiável.'],
h4:['cabeca','Chapéu do Sábio',520,{en:15},'Dizem que as estrelas dele mudam de lugar.'],
h3:['cabeca','Elmo Alado',900,{vida:12,dano:4},'Usado pelos campeões de Aldoria.'],
h5:['cabeca','Elmo de casca',0,{def:8,vida:4},'Espinhoso por fora, macio por dentro.','Às vezes cai de Carangui e de Carangax'],
b0:['botas','Botas de couro',0,{},'Já andaram muito.'],
b3:['botas','Botas do Bosque',140,{vel:4,fu:6},'Não fazem barulho.'],
b1:['botas','Grevas de aço',260,{def:5},'Pesadas, mas seguram o tranco.'],
b2:['botas','Botas do Vento',700,{vel:8,esq:8},'As asinhas do tornozelo são de verdade.'],
k0:['capa','Capa vermelha',0,{},'Bordada com o sol de Aldoria.'],
k2:['capa','Capa do Bosque',200,{fu:12},'Folhas de verdade, que nunca secam.'],
k3:['capa','Capa Real',800,{vida:8,def:3},'Azul do reino, com gola de pele.'],
k4:['capa','Asas de Nebulor',0,{en:10,esq:6},'Leve como névoa.','Às vezes cai de Verdexa e de Nebulor'],
a0:['arma','Ferro comum',0,{},'Vale para qualquer arma que você usar.'],
a1:['arma','Prata de lei',450,{dano:8},'Vale para qualquer arma que você usar.'],
a2:['arma','Aço rúnico',1100,{dano:14,en:5},'As runas acendem na lâmina.'],
a3:['arma','Metal solar',0,{dano:20},'Brilha como o sol do reino.','Às vezes cai das criaturas raras e fortes']};
const TX={vida:['vida','+'],def:['dano sofrido','−'],dano:['dano','+'],esq:['espera da esquiva','−'],en:['energia ganha','+'],vel:['velocidade a pé','+'],fu:['chance de ser visto','−']},efe=e=>Object.entries(e).map(([k,v])=>`${TX[k][1]}${v}% de ${TX[k][0]}`).join(' · ')||'Sem efeito extra';
const st=()=>{let q=S.eq;if(!q||!Array.isArray(q.tem)||!q.usa)q=S.eq={tem:[],usa:{...BASE}};for(const i of['c0','b0','k0','a0'])if(!q.tem.includes(i))q.tem.push(i);for(const l in LUG){const i=q.usa[l];if(i&&(!IT[i]||IT[i][0]!=l||!q.tem.includes(i))||i==null)q.usa[l]=BASE[l]}return q};
let prova=null,som=null,somK='';
const usa=()=>prova?{...st().usa,...prova}:st().usa;
// soma dos efeitos do que está vestido, em fração (0,10 = 10%)
E.v=k=>{const u=st().usa,c=Object.values(u).join();if(c!=somK){somK=c;som={};for(const i of Object.values(u))if(IT[i])for(const e in IT[i][3])som[e]=(som[e]||0)+IT[i][3][e]/100}return som[k]||0};
// malhas do corpo; vazio = o herói de sempre, num modelo só
E.pecas=()=>{const u=usa();if(!u.cabeca&&u.corpo=='c0'&&u.botas=='b0'&&u.capa=='k0')return'';const l=['base'];if(!u.cabeca||u.cabeca=='h4')l.push('cabelo');if(u.cabeca)l.push(u.cabeca);l.push(u.corpo,u.botas);if(u.capa)l.push(u.capa);return l.join()};
// metal das armas: [lâmina, brilho dela, ouro, brilho dele, cristal, escudo]
const MET={a0:null,a1:['#f4f9ff','#5a6c8c','#cfd8e6','#3c4656','#bfe6ff','#8fa4c4'],a2:['#b8c8f0','#2a50c8','#5ad0ff','#0a4a78','#6ff0ff','#2a3a7a'],a3:['#ffe9a8','#b8640a','#ffc23a','#8a4a04','#fff0a0','#b84a1a']};
E.metal=g=>{const k=usa().arma||'a0';if(g.userData.mt==k)return;g.userData.mt=k;const m=MET[k];g.traverse(o=>{if(!o.isMesh)return;const a=o.material,u=a.userData;if(!u.c){u.c=a.color.getHexString();u.e=a.emissive&&a.emissive.getHexString()}a.color.set('#'+u.c);a.emissive&&a.emissive.set('#'+u.e);if(!m)return;const p={dfe6f2:0,c99a3a:2,d8ac4a:2,c2a35c:2,fff2a8:4,'31507e':5}[u.c];if(p==null)return;a.color.set(m[p]);if(a.emissive&&p<4)a.emissive.set(m[p+1]);if(a.emissive&&p==5)a.emissive.set('#101828')})};
E.brilho=()=>({a2:'#5ad8ff',a3:'#ffc040'})[usa().arma];
E.da=i=>{const q=st();if(q.tem.includes(i))return false;q.tem.push(i);return true};E.nome=i=>IT[i][1];
// o que cai das criaturas: devolve o nome da peça ou nada
E.cai=(i,rara)=>{const r=Math.random(),t=st().tem,f=l=>l.filter(x=>!t.includes(x));let l=[];if(i==30||i==31)l=r<(i==31?.16:.07)?f(['c4','h5']):[];else if(i==44||i==45)l=r<(i==45?.18:.08)?f(['k4']):[];if(!l.length&&rara&&Math.random()<.35)l=f(['a3']);if(!l.length)return'';const x=l[Math.random()*l.length|0];E.da(x);return IT[x][1]};
// ---- tela: o herói de verdade, de perto, à esquerda; as peças à direita ----
let W=null,volta=null,loja=0,lug='corpo',sel=null,giro=.35,cx=null;
E.aberto=()=>!!W;E.cena=()=>W?{perto:1,giro}:null;
const ico=i=>i[0]=='a'?`<svg viewBox="0 0 24 24"><path d="M19.500 3.500 9 14M5.500 12.500l6 6M8 15.500 3.800 19.700" stroke="${MET[i]?MET[i][0]:'#c8d0dc'}" stroke-width="3.200" fill="none" stroke-linecap="round"/><path d="M5.500 12.500l6 6" stroke="${MET[i]?MET[i][2]:'#c99a3a'}" stroke-width="2.600" stroke-linecap="round"/></svg>`:`<img alt="" src="icones/eq_${i}.webp">`;
function fecha(){prova=null;W&&W.remove();W=null;document.documentElement.classList.remove('eqab');save();const v=volta;volta=null;v?v():idle('')}
function pinta(){const q=st(),u=q.usa,ids=Object.keys(IT).filter(i=>IT[i][0]==lug);if(lug=='cabeca'||lug=='capa')ids.unshift('');if(!ids.includes(sel))sel=u[lug]||'';prova={[lug]:sel};
const it=IT[sel],tem=!sel||q.tem.includes(sel),em=(u[lug]||'')==sel,pode=it&&it[2]>0;
W.querySelector('.ep').innerHTML=`<div class="et"><b>Equipamento</b><span>${S.ouro} de ouro</span><button class="fx" aria-label="Fechar">✕</button></div>
<div class="el">${Object.entries(LUG).map(([l,n])=>`<button data-l="${l}" class="${l==lug?'a':''}"><i>${u[l]?ico(u[l]):'<em>–</em>'}</i>${n}</button>`).join('')}</div>
<div class="eg">${ids.map(i=>{const t=!i||q.tem.includes(i);return`<button data-i="${i}" class="${i==sel?'a':''}${t?'':' nt'}${(u[lug]||'')==i?' u':''}"><i>${i?ico(i):'<em>–</em>'}</i><span>${i?IT[i][1]:lug=='capa'?'Sem capa':'Nada'}</span></button>`}).join('')}</div>
<div class="ed"><div><b>${it?it[1]:lug=='capa'?'Sem capa':'Cabeça livre'}</b><small>${it?efe(it[3]):'Sem efeito extra'}</small><small class="q">${it?it[4]:''}${!tem?` <u>${pode?loja?'':'À venda no Mercador, na loja.':it[5]+'.'}</u>`:''}</small></div>
${em?'<span class="us">Em uso</span>':tem?'<button class="o" data-u="1">Equipar</button>':pode&&loja?`<button class="o" data-c="1" ${S.ouro<it[2]?'disabled':''}>Comprar por ${it[2]}</button>`:pode?`<span class="us">${it[2]} de ouro</span>`:'<span class="us">Ainda não achou</span>'}</div>`}
E.abre=(v,naLoja)=>{estilo();try{stop()}catch(e){}busy=1;volta=v;loja=naLoja?1:0;sel=null;giro=.35;if(!W){W=document.createElement('div');W.className='equipa';W.innerHTML='<div class="eh"></div><div class="ep"></div>';document.body.append(W);document.documentElement.classList.add('eqab');
const h=W.firstChild;h.onpointerdown=e=>{cx=e.clientX;h.setPointerCapture(e.pointerId)};h.onpointermove=e=>{if(cx!=null){giro+=(e.clientX-cx)*.014;cx=e.clientX}};h.onpointerup=h.onpointercancel=()=>cx=null;
W.querySelector('.ep').onclick=e=>{const q=k=>e.target.closest('['+k+']');let x;if(e.target.closest('.fx'))return fecha();if(x=q('data-l')){lug=x.dataset.l;sel=null;giro=lug=='capa'?Math.PI-.5:.35}else if(x=q('data-i'))sel=x.dataset.i;else if(q('data-u')){st().usa[lug]=sel||(lug=='cabeca'||lug=='capa'?'':BASE[lug]);save();toca([660,880]);SOM.toca('esquiva',.25,0,0,1.4)}else if(q('data-c')){const p=IT[sel][2];if(S.ouro<p)return;S.ouro-=p;E.da(sel);st().usa[lug]=sel;save();toca([784,988,1318])}else return;pinta()}}pinta()};
let est=0;function estilo(){if(est)return;est=1;const s=document.createElement('style');s.textContent=`.equipa{position:fixed;inset:0;z-index:124;display:flex;font-family:Georgia,serif;color:#fff4d8}.equipa .eh{flex:1;touch-action:none;background:linear-gradient(90deg,#0000 70%,#1a102499)}.equipa .ep{box-sizing:border-box;width:min(60vw,560px);height:100%;overflow:auto;background:#1f1730f2;border-left:2px solid #e6c56a;padding:8px calc(env(safe-area-inset-right,0px) + 12px) 8px 12px;display:flex;flex-direction:column;gap:7px}.equipa button{margin:0;font:700 13px Georgia,serif;color:#fff4d8;min-height:0;touch-action:manipulation}.equipa .et{display:flex;align-items:center;gap:12px}.equipa .et b{font-size:19px;color:#ffe08a}.equipa .et span{font-size:14px;margin-right:auto}.equipa .fx{width:40px;height:40px;padding:0;border-radius:50%;border:2px solid #e6c56a;background:#4a1630;font-size:17px}.equipa .el{display:grid;grid-template-columns:repeat(5,1fr);gap:6px}.equipa .el button{display:flex;flex-direction:column;align-items:center;gap:1px;padding:3px 2px;border-radius:10px;background:#2b2140;border:1.5px solid #5a4a78}.equipa .el button.a{border-color:#ffd860;background:#54431f}.equipa i{display:block;width:44px;height:44px;border-radius:8px;background:radial-gradient(circle at 50% 40%,#5a4a88,#1d1636);overflow:hidden;flex:none}.equipa i img,.equipa i svg{width:100%;height:100%;display:block;object-fit:contain}.equipa i svg{padding:7px;box-sizing:border-box}.equipa i em{display:block;text-align:center;line-height:44px;font-style:normal;opacity:.5}.equipa .eg{display:grid;grid-template-columns:repeat(3,1fr);gap:6px;flex:1;align-content:start}.equipa .eg button{display:flex;align-items:center;gap:7px;text-align:left;padding:4px;border-radius:10px;background:#2b2140;border:1.5px solid #4a3f70;line-height:1.1;font-size:12.5px}.equipa .eg button.a{border-color:#fff;box-shadow:0 0 0 1px #fff}.equipa .eg button.u{background:#4a3a1e}.equipa .eg button.nt i{filter:grayscale(.55) brightness(.8)}.equipa .eg button.nt span{opacity:.7}.eqab #p,.eqab #lay{visibility:hidden}.equipa .ed{display:flex;align-items:center;gap:10px;background:#2b2140;border:1.5px solid #e6c56a;border-radius:12px;padding:7px 10px}.equipa .ed div{flex:1}.equipa .ed b{display:block;font-size:16px;color:#ffe08a}.equipa .ed small{display:block;font-size:13px;line-height:1.3}.equipa .ed .q{opacity:.8;font-size:12px}.equipa .ed u{text-decoration:none;color:#ffd08a}.equipa .o{min-height:44px;padding:4px 16px;border-radius:12px;border:2px solid #ffe08a;background:#8a5a1e;font-size:15px}.equipa .o:disabled{opacity:.5}.equipa .us{font-size:13px;opacity:.85;white-space:nowrap}@media(orientation:portrait){.equipa{flex-direction:column}.equipa .ep{width:100%;height:58%;border-left:0;border-top:2px solid #e6c56a}.equipa .eg{grid-template-columns:repeat(2,1fr)}}`;document.head.append(s)}
return E})();
