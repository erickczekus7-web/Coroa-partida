// Controle na tela, no desenho dos RPGs de console: alavanca à esquerda, quatro botões em losango à direita, L e R em cima, pausa no canto.
// No campo de luta, ✕ ○ □ △ e R1 são os botões do próprio campo (mirar arrastando continua igual); aqui ficam os outros e a navegação dos menus.
window.CONTROLE=(()=>{
const C={on:true},Q=s=>document.querySelector(s),deitado=matchMedia('(orientation:landscape)');
const FI='%23eceaf2',DES=d=>`url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 24 24' fill='none' stroke='${FI}' stroke-width='1.7' stroke-linejoin='round' stroke-linecap='round'%3E${d}%3C/svg%3E")`;
const F={x:DES("%3Cpath d='M4.500 4.500 19.500 19.500M19.500 4.500 4.500 19.500'/%3E"),o:DES("%3Ccircle cx='12' cy='12' r='8.300'/%3E"),q:DES("%3Cpath d='M4.800 4.800h14.400v14.400H4.800z'/%3E"),t:DES("%3Cpath d='M12 3.600 21 19H3z'/%3E")};
const V='calc(var(--u)*',SD='env(safe-area-inset-right,0px)',SE='env(safe-area-inset-left,0px)';
const cara='border:1.6px solid #d9d6e2d0!important;background:#0b0914a8!important;box-shadow:0 1px 6px #0007!important;opacity:1;color:#eceaf2;min-height:0;padding:0;margin:0;touch-action:none;user-select:none;-webkit-user-select:none;box-sizing:border-box';
const rot='position:absolute;left:50%;transform:translateX(-50%);font:700 11px/13px Georgia,serif;color:#fff4d8;white-space:nowrap;text-shadow:0 0 3px #000,0 1px 2px #000,0 0 5px #000;pointer-events:none';
// x e y: centro do botão, contados da direita e de baixo (ou da esquerda e de cima)
const CSS=`@media(orientation:landscape){html.ctl{--u:calc(min(100vh,440px)/384);--bord:${V}200)}
#ct{position:fixed;inset:0;z-index:20;pointer-events:none}#ct button{position:absolute;pointer-events:auto;${cara};transition:transform .07s,opacity .2s}#ct button:active,#ct button.ap{transform:scale(.92);background:#eceaf255!important;box-shadow:none!important}
#ct .r{width:${V}54);height:${V}54);border-radius:50%;background-size:56%!important;background-repeat:no-repeat!important;background-position:center!important}
#ct .l{width:${V}70);height:${V}36);border-radius:${V}9);font:400 ${V}19)/1 sans-serif;letter-spacing:.5px}#ct .l.dois{border-radius:${V}28) ${V}28) ${V}9) ${V}9)/${V}12) ${V}12) ${V}9) ${V}9)}
#ct .p{width:${V}40);height:${V}25);border-radius:${V}6)}#ct .p svg{display:block;margin:auto;width:${V}15);height:${V}15);fill:none;stroke:#eceaf2;stroke-width:2;stroke-linejoin:round}
#ct b{${rot};top:calc(100% + 1px)}#ct .tri b{top:auto;bottom:calc(100% + 1px)}#ct .p b{font-size:9.500px;line-height:10px}#ct .vaz{opacity:.34}#ct .vaz b{display:none}
html.ctl #ct .xis,html.ctl #ar .atk{right:calc(${SD} + ${V}95) - ${V}27));bottom:${V}25)}html.ctl #ct .bol,html.ctl #ar .esq{right:calc(${SD} + ${V}42) - ${V}27));bottom:${V}78)}html.ctl #ct .qua,html.ctl #ar .h1{right:calc(${SD} + ${V}148) - ${V}27));bottom:${V}78)}html.ctl #ct .tri,html.ctl #ar .h2{right:calc(${SD} + ${V}95) - ${V}27));bottom:${V}131)}
#ct .xis{background-image:${F.x}!important}#ct .bol{background-image:${F.o}!important}#ct .qua{background-image:${F.q}!important}#ct .tri{background-image:${F.t}!important}
#ct .L1,#ct .L2{left:calc(${SE} + ${V}105))}#ct .R2,#ct .R1,html.ctl #ar .slo{right:calc(${SD} + ${V}60))}#ct .L2,#ct .R2{top:${V}64)}#ct .L1,#ct .R1,html.ctl #ar .slo{top:${V}120)}
#ct .sel,#ct .meio,#ct .sta9{bottom:${V}17);left:50%}#ct .sel{margin-left:${V}-76)}#ct .meio{margin-left:${V}-20)}#ct .sta9{margin-left:${V}36)}
html.ctl :is(.menu,.luta) #ct .p,html.ctl .arena #ct,html.ctl .titulo #ct,html.ctl .narra #ct .l{display:none}
html.ctl .campo #ct .r,html.ctl .campo #ct .R1{display:none}
/* os mesmos lugares para os botões do campo e da arena */
html.ctl #ar{position:fixed;inset:0;width:auto!important;height:auto;right:0;bottom:0}html.ctl #ar .hb{--d:${V}54)!important;${cara};width:${V}54);height:${V}54);border-radius:50%}
html.ctl #ar .hb:active{transform:scale(.92);filter:none;background:#eceaf255!important}html.ctl #ar .hb.olha{outline:0;border-color:#ffd860!important}
html.ctl .campo #ar .hb>svg:not(.bra){display:none}html.ctl .campo #ar .hb::after{content:'';position:absolute;inset:22%;background:center/contain no-repeat;pointer-events:none}html.ctl .campo #ar .hb.cd::after{opacity:.4}
html.ctl .campo #ar .atk::after{background-image:${F.x}}html.ctl .campo #ar .esq::after{background-image:${F.o}}html.ctl .campo #ar .h1::after{background-image:${F.q}}html.ctl .campo #ar .h2::after{background-image:${F.t}}
html.ctl .campo #ar .hb b{${rot};top:calc(100% + 1px)}html.ctl .campo #ar .h2 b{top:auto;bottom:calc(100% + 1px)}html.ctl .campo #ar .atk b{top:calc(100% + ${V}8))}html.ctl #ar .hb .bra{inset:${V}-8)}html.ctl .campo #ar .h1 small,html.ctl .campo #ar .h2 small{top:auto;bottom:${V}3);font-size:9px;letter-spacing:0}html.ctl .campo #ar .atk small{bottom:auto;top:-4px;font-size:11px;z-index:3}
html.ctl .campo #ar .slo,html.ctl #ar .slo{width:${V}70);height:${V}36);border-radius:${V}9);bottom:auto;transform:none}html.ctl .campo #ar .slo::after{content:'R1';inset:0;display:grid;place-items:center;font:400 ${V}19)/1 sans-serif;letter-spacing:.5px}html.ctl #ar .slo::before{border-radius:inherit}html.ctl .campo #ar .slo.fora{opacity:.34;transform:none}html.ctl .campo #ar .slo.fora b,html.ctl .campo #ar .slo.fora small{display:none}html.ctl .campo #ar .slo small{top:-9px;bottom:auto;left:auto;right:-12px;transform:none}html.ctl .campo #ar .slo:not(.fora){border-color:#ffd860!important}
html.ctl .arena:not(.campo) #ar .h3{right:calc(${SD} + ${V}60));top:${V}64);bottom:auto}html.ctl .arena:not(.campo) #ar .trc{right:auto;left:calc(${SE} + ${V}113));top:${V}110);bottom:auto}html.ctl .arena:not(.campo) #ar .mnu{--d:${V}40)!important;width:${V}40);height:${V}40);right:calc(${SD} + ${V}17));top:${V}17);bottom:auto}
html.ctl #ar .hb.h3,html.ctl #ar .hb.trc{width:${V}50);height:${V}50)}
html.ctl .vivo.mon #ar .esq{display:block;opacity:.34;pointer-events:none}html.ctl .vivo.mon #ar .esq b{display:none}html.ctl .vivo.mon #ar .atk small{top:-4px;font-size:11px;padding:0 5px}
/* recados curtos sobem para não ficar atrás dos botões de baixo */
html.ctl body:not(.menu):not(.luta):not(.titulo):not(.arena) #p{bottom:${V}58);left:var(--bord);right:var(--bord)}
/* alavanca */
html.ctl #d,html.ctl .campo #d{display:block;left:calc(${SE} + ${V}86));bottom:${V}51);width:${V}108);height:${V}108);margin:0;opacity:1;background:#0b091470;border:${V}2.500) solid #a9a6b4d0;box-shadow:none;box-sizing:border-box}html.ctl #n,html.ctl .campo #n{left:50%;top:50%;width:${V}64);height:${V}64);margin:${V}-32) 0 0 ${V}-32);background:#34323ce0;border:${V}2) solid #c9c6d4;box-sizing:border-box;box-shadow:none}html.ctl .titulo #d,html.ctl .narra #d{display:none}
/* pausa */
html.ctl #m{right:calc(${SD} + ${V}17));top:${V}16)}html.ctl #m button{width:${V}42);height:${V}42);margin:0;font-size:0;border:0!important;box-shadow:none;opacity:1;background:linear-gradient(#e2e0ea,#e2e0ea) 30% 50%/${V}6) ${V}21) no-repeat,linear-gradient(#e2e0ea,#e2e0ea) 70% 50%/${V}6) ${V}21) no-repeat,#0b091470;border-radius:${V}10)}
html.ctl .bi,html.ctl #mont,html.ctl #tc,html.ctl .vivo:not(.peleja) .bi:not(:disabled){display:none!important}html.ctl .titulo~#tc,html.ctl .titulo #tc{display:block!important}
/* informações para o meio, entre os botões */
html.ctl #cl .hd{left:calc(${SE} + var(--bord));width:200px}html.ctl #mini{right:calc(${SD} + ${V}146))}html.ctl #cl .vu,html.ctl .vivo #cl .vu{left:var(--bord);right:var(--bord);top:auto;bottom:${V}56);font-size:15px}
html.ctl .menu:not(.titulo):not(.narra):not(.placar) #p:not(.dlg),html.ctl .luta:not(.arena) #p:not(.dlg){left:calc(${SE} + var(--bord));right:calc(${SD} + var(--bord));width:auto;top:8px;bottom:auto;max-height:calc(100vh - 16px);box-sizing:border-box}
html.ctl .menu #p.dlg{width:auto;left:calc(${SE} + var(--bord) - 4px);right:calc(${SD} + var(--bord) - 4px);transform:none;--re:calc(var(--al)*.90)}html.ctl #p.dlg .rt{margin-left:8px}html.ctl #p.dlg .lado{padding:15px 18px 13px 8px}html.ctl #p.dlg .fala{font-size:clamp(15px,4.600vh,19px)}html.ctl #p.dlg .bts button{font-size:13px;padding:7px 10px}html.ctl #p.dlg.muitos .bts{grid-template-columns:1fr 1fr}html.ctl #p.dlg.muitos .bts button{font-size:11.500px}html.ctl #p.dlg .bts.cartas{flex-wrap:wrap}
html.ctl #guia{left:50%!important;right:auto!important;transform:translateX(-50%);top:8px!important;max-width:30vw}html.ctl .vivo #guia:not([hidden]){top:${V}114)!important}
}
#p .sel9{outline:3px solid #ffb52e;outline-offset:2px;box-shadow:0 0 14px 3px #ffb52e99!important;z-index:2;position:relative}`;
let ct,B={};
const bt=(k,cls,nome,html,desce,sobe)=>{const e=document.createElement('button');e.className=cls+' '+k;e.innerHTML=(html||'')+`<b>${nome}</b>`;e.onpointerdown=v=>{v.preventDefault();try{e.setPointerCapture(v.pointerId)}catch(x){}e.classList.add('ap');desce()};e.onpointerup=e.onpointercancel=()=>{e.classList.remove('ap');sobe&&sobe()};e.oncontextmenu=v=>v.preventDefault();ct.append(e);B[k]={e,b:e.querySelector('b'),n:nome,v:false};return e};
const diz=(k,n,on)=>{const o=B[k];if(o.n!=n){o.n=n;o.b.textContent=n;o.e.setAttribute('aria-label',n)}if(o.v!=!!on){o.v=!!on;o.e.classList.toggle('vaz',!on)}};
// ---- menus e conversas ----
let foco=null,rep=0,rumo='';const menuOn=()=>busy&&!BAU9&&!document.body.classList.contains('titulo')&&!P.classList.contains('some')&&!acima();
const acima=()=>{const c=Q('#cp');return!!(c&&!c.hidden||Q('.mgr')||Q('.eqx'))};
const lista=()=>[...P.querySelectorAll('button,select,input,[tabindex]')].filter(e=>!e.disabled&&e.offsetParent&&e.getBoundingClientRect().width>4);
const marca=e=>{if(foco==e)return;foco&&foco.classList.remove('sel9');foco=e;if(e){e.classList.add('sel9');e.scrollIntoView({block:'nearest'})}};
function anda9(dx,dy){const L=lista();if(!L.length)return;if(!L.includes(foco))return marca(L[0]);const a=foco.getBoundingClientRect(),ax=a.x+a.width/2,ay=a.y+a.height/2;let m=null,mv=1e9;for(const e of L){if(e==foco)continue;const r=e.getBoundingClientRect(),x=r.x+r.width/2-ax,y=r.y+r.height/2-ay,f=x*dx+y*dy,l=Math.abs(x*dy)+Math.abs(y*dx);if(dy?f<Math.min(a.height,r.height)*.5:f<8||Math.abs(y)>Math.max(a.height,r.height)*.5)continue;const v=f+l*(dy?.45:2);if(v<mv){mv=v;m=e}}
// no fim da linha, segue para o próximo da lista
if(!m&&dx)m=L[L.indexOf(foco)+dx];if(m){marca(m);tom(620,.03,'sine',.035)}else if(dy)P.scrollTop+=dy*60}
const SAIDAS=[/fechar$/i,/^voltar$/i,/^(até logo|agora não|cancelar|não)/i,/^(pular|continuar)/i];
function confirma(){if(P.classList.contains('digita'))return P.click();const L=lista();if(!L.includes(foco))marca(L[0]);if(foco){tom(880,.04,'sine',.045);const f=foco;f.click()}}
function volta(){if(P.classList.contains('digita'))return P.click();const L=lista();for(const r of SAIDAS){const e=L.filter(e=>r.test(e.textContent.trim())).pop();if(e){tom(440,.05,'sine',.045);return e.click()}}if(L.length==1)L[0].click()}
// ---- ações da cidade ----
C.corre=0;const livre=()=>!busy&&!fight&&!esp3&&!CENA3;
const cura=()=>.4*(1+HEROI.b('poc'));
// quem mais precisa: o herói, se estiver ferido; senão o monstro em campo ou o mais ferido da equipe
function doente(){const[h,m]=CAMPO.vidaH();if(h<m*.97)return'h';const L=S.team.filter(o=>o.hp>0&&o.hp<max(o)*.97).sort((a,b)=>a.hp/max(a)-b.hp/max(b));return L[0]||null}
function pocao(){if(!livre()||!S.team.length)return;const av=t=>CAMPO.vivo?CAMPO.diz(t):idle(t);if(!(S.bag.pocao>0))return av('Você não tem mais poções. O Mercador vende.');if(CAMPO.luta&&CAMPO.pot>0)return av('Espere '+Math.ceil(CAMPO.pot)+' s para usar outra poção.');const d=doente();if(!d)return av('Ninguém está ferido.');const f=cura();if(d=='h')CAMPO.curaH(f);else d.hp=Math.min(max(d),Math.round(d.hp+max(d)*f));S.bag.pocao--;if(CAMPO.luta)CAMPO.pot=18-HEROI.b('pocT');toca([660,880]);save();av(d=='h'?'Você bebeu uma poção.':NOMES[d.i]+' tomou uma poção.')}
C.age=()=>{if(alvo&&livre()){const f=alvo[1];stop9();f()}};const stop9=()=>{C.corre=0};
function aperta(k){if(menuOn())return k=='xis'?confirma():k=='bol'?volta():k=='tri'||k=='qua'?0:0;if(busy||fight)return;if(k=='xis')return C.age();if(!livre())return;if(k=='bol'){C.corre=1;if(jx||jy)correr=1}else if(k=='tri'){principal()}else if(k=='qua'&&S.team.length)menu('equipe')}
function monta(){const st=document.createElement('style');st.textContent=CSS;document.head.append(st);ct=document.createElement('div');ct.id='ct';document.body.append(ct);
bt('xis','r vaz','','',()=>aperta('xis'));bt('bol','r vaz','','',()=>aperta('bol'),()=>{if(C.corre){C.corre=0;correr=0}});bt('qua','r vaz','','',()=>aperta('qua'));bt('tri','r vaz','','',()=>aperta('tri'));
bt('L2','l dois vaz','','L2',pocao);bt('L1','l vaz','','L1',()=>{if(CAMPO.vivo&&livre())CAMPO.usa.troca()});
bt('R2','l dois vaz','','R2',()=>{if(livre()&&!dentro&&S.cav.length)MINI.toca()});bt('R1','l vaz','','R1',()=>{});
bt('sel','p vaz','Mapa','<svg viewBox="0 0 24 24"><path d="M3 6h18v12H3z"/></svg>',()=>{if(livre()&&!dentro)MINI.abre()});
bt('meio','p vaz','Tela','<svg viewBox="0 0 24 24"><circle cx="12" cy="12" r="9"/><circle cx="12" cy="12" r="2.500" fill="#eceaf2"/></svg>',()=>{},()=>{document.fullscreenElement?document.exitFullscreen().catch(()=>{}):Q('#tc')&&Q('#tc').onclick()});
bt('sta9','p vaz','Estrelas','<svg viewBox="0 0 24 24"><path d="M5 4l15 8-15 8z"/></svg>',()=>{if(livre()&&S.team.length&&CAMPO.pode())CAMPO.talentos(()=>idle(''))});
setTimeout(passo,400)}
let ant=0;function passo(t){requestAnimationFrame(passo);t=t||performance.now();const pe=document.hidden;if(pe)return;
const m=menuOn();if(m){const L=Math.hypot(jx,jy),r=L<.45?'':Math.abs(jx)>Math.abs(jy)?jx>0?'d':'e':jy>0?'b':'c';if(r!=rumo){rumo=r;rep=t+380;r&&vai(r)}else if(r&&t>rep){rep=t+130;vai(r)}}else if(foco)marca(null),rumo='';
if(t-ant<110)return;ant=t;const on=C.on&&deitado.matches;document.documentElement.classList.toggle('ctl',on);if(!on)return;
ct.hidden=acima();if(m){if(foco&&!foco.isConnected)foco=null;if(!foco&&!P.classList.contains('digita')){const L=lista();L.length&&marca(L[0])}diz('xis','Escolher',1);diz('bol','Voltar',1);diz('qua','',0);diz('tri','',0);for(const k of['L1','L2','R1','R2'])diz(k,'',0);return}
const l=livre(),eq=S.team.length>0;diz('xis',alvo&&l?alvo[0]:'',alvo&&l);diz('bol','Correr',l);diz('qua','Monstros',l&&eq);diz('tri','Menu',l);
diz('L2','Poção '+(S.bag.pocao||0),l&&eq&&S.bag.pocao>0&&!(CAMPO.luta&&CAMPO.pot>0));diz('L1','Trocar',l&&CAMPO.vivo&&S.team.filter(o=>o.hp>0).length>1);diz('R1','',0);
const mo=Q('#mont'),c=l&&!dentro&&mo&&!mo.hidden;diz('R2',c?mo.querySelector('b').textContent:'',c);diz('sel','Mapa',l&&!dentro);diz('meio',document.fullscreenElement?'Janela':'Tela',1);diz('sta9','Estrelas',l&&eq&&CAMPO.pode());
const a=Q('.campo #ar .atk b');if(a){const n=C.fala9()?alvo[0]:S.mont>=0&&!HEROI.t('c3')?'Descer':'Atacar';if(a.textContent!=n)a.textContent=n}}
// perto de alguém, fora de luta, o ✕ do campo conversa em vez de golpear
C.fala9=()=>CAMPO.vivo&&!CAMPO.luta&&alvo&&livre()&&document.documentElement.classList.contains('ctl');
const vai=r=>anda9(r=='d'?1:r=='e'?-1:0,r=='b'?1:r=='c'?-1:0);
addEventListener('keydown',e=>{if(!menuOn()||/INPUT|SELECT/.test(e.target.tagName))return;const r={ArrowRight:'d',ArrowLeft:'e',ArrowDown:'b',ArrowUp:'c'}[e.key];if(r)vai(r);else if(e.key=='Enter'){e.preventDefault();confirma()}});
document.readyState=='loading'?addEventListener('DOMContentLoaded',monta):monta();
return C})();
