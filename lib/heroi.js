// Constelações do herói: doze, em três céus, sem classe. Cada nível dá uma estrela, que o jogador põe onde quiser.
// Fica dentro do progresso, em S.heroi: {l, xp, no:{estrela:pontos}, eq:[habilidades na luta], at:{v,e,f}, arma, pedra}
window.HEROI=(()=>{
const VAZIO=()=>({l:1,xp:0,no:{},eq:[],at:{v:0,e:0,f:0},arma:'escudo'}),TETO=60;let P=VAZIO();const grava=()=>save();
const CEU={guerra:['Guerra','#c4553a'],misterio:['Mistério','#4f7fd0'],laco:['Laço','#3fa06a']};
const LG=[[0,1],[0,2],[1,3],[2,4],[3,4]];
// estrela: [nome, pontos que aceita, x, y, texto, ícone, custo em brasas]; com ícone é habilidade de botão, sem ícone fica sempre ativa
const CON={
g:{nome:'Guardião',ceu:'guerra',txt:'Segura os inimigos para o monstro bater livre.',ic:'M12 3l8 3v6c0 5-4 8-8 9-4-1-8-4-8-9V6z',fig:'M180 16 L268 44 V112 C268 166 226 198 180 218 C134 198 92 166 92 112 V44Z M180 50 V180 M126 100 H234',li:LG,est:[
['Provocar',1,180,196,'Todos atacam você e o escudo sobe. Bloquear na hora certa atordoa.','M4 9v6l5 1 5 4V4L9 8zM17 8c2 2 2 6 0 8M19.500 5c4 4 4 10 0 14',1],
['Couro duro',3,100,118,'+10% de vida.'],
['Investida',1,260,118,'Avança com o escudo, empurra e deixa quase tonto.','M4 5l7 2.500v5c0 4-3.500 6.500-7 7.500zM14 8h7M14 12h5M14 16h7',2],
['Contragolpe',2,122,42,'O bloqueio perfeito fica mais fácil e o seu próximo golpe sai 25% mais forte.'],
['Bastião',1,238,42,'Por 8 segundos você não cai, chama todos e devolve parte do dano.','M12 2l9 3v6c0 6-4 9-9 11-5-2-9-5-9-11V5zM12 7l1.500 3.500 3.500.3-2.700 2.300.9 3.600-3.200-2-3.200 2 .9-3.600L7 10.800l3.500-.3z',4]]},
e:{nome:'Espadachim',ceu:'guerra',txt:'Muito dano de perto.',ic:'M4 20 18 6M15 3l6 6M20 20 6 6M9 3 3 9',fig:'M84 206 L272 18 M276 206 L88 18 M96 162 l42 42 M264 162 l-42 42',li:[[0,1],[0,2],[0,3],[0,4]],est:[
['Giro',1,180,112,'Corta todos em volta de você.','M20 12a8 8 0 1 1-3-6.200M20 3v5h-5M12 9v6M9 12h6',1],
['Fio da lâmina',3,112,180,'+8% de dano de perto.'],
['Salto',1,248,180,'Golpe forte de longe. Dói quase o dobro em inimigo tonto.','M13 2 5 13h6l-1 9 9-12h-6z',2],
['Duas lâminas',1,106,38,'Libera a arma Duas lâminas: golpes mais rápidos e mais fortes, sem escudo.'],
['Tempestade',1,254,38,'Vira um redemoinho de lâminas. Você anda enquanto corta.','M4 6h13a3 3 0 1 0-3-3M3 11h17M5 16h10a3 3 0 1 1-3 3',4]]},
a:{nome:'Arqueiro',ceu:'guerra',txt:'Fere e captura de bem longe.',ic:'M5 3c11 3 11 15 0 18M5 3v18M3 12h18M18 9l3 3-3 3',fig:'M124 18 C252 48 252 176 124 206 M124 18 L84 112 L124 206 M84 112 H284 M270 100 l16 12 -16 12',li:[[0,1],[0,2],[1,3],[2,3],[3,4]],est:[
['Tiro firme',1,88,112,'Flecha pesada que atravessa todos. Libera a arma Arco.','M3 12h16M15 8l4 4-4 4M6 9l-3 3 3 3',1],
['Olho de falcão',3,134,34,'+10% de alcance e +6% de dano de longe.'],
['Flecha-corrente',1,134,190,'Prende o inimigo no chão por 3 segundos.','M7 12c0-3 4-3 5 0s5 3 5 0-4-3-5 0-5 3-5 0zM2 12h3M19 12h3',2],
['Flecha-selo',1,210,112,'Selos vão muito mais longe e pegam um pouco melhor.',,,1],
['Chuva de flechas',1,286,112,'Cobre uma área inteira por 3 segundos.','M6 3v9M12 2v12M18 3v9M4 10l2 3 2-3M10 12l2 3 2-3M16 10l2 3 2-3M4 20h16',3]]},
c:{nome:'Cavaleiro',ceu:'guerra',txt:'Luta em cima da montaria.',ic:'M6 21c0-6 1-9 4-12 0-3 2-5 4-6l1 2c3 1 5 4 6 7 0 2-2 2-4 2-1 0-2 0-3 .5 0 3 2 4 3 6.500',fig:'M112 212 C108 150 126 116 146 92 C148 62 166 36 194 22 L202 42 C236 54 256 90 274 120 C276 136 258 144 244 138 C226 130 214 128 204 132 C208 164 232 184 240 212 M206 74 l8 6',li:[[0,1],[0,2],[1,3],[2,4],[3,4]],est:[
['Firme na sela',1,118,190,'Um golpe não derruba mais você da montaria.'],
['Carga',1,136,104,'Atropela em linha reta. A pé, chama a montaria e já sai correndo.','M3 7h9M2 12h12M3 17h9M13 5l8 7-8 7',2],
['Lança',1,234,190,'Ataca sem descer da montaria. Libera a arma Lança.'],
['Raça e coragem',1,196,40,'Montado, cada raça ajuda: Pangaré dá energia, serpente envenena, ave bate mais rápido, urso protege.'],
['Estouro',1,262,122,'Sua montaria corre sozinha entre os inimigos, atropelando.','M4 14c2-5 6-6 10-5l4-4 2 5c-1 5-5 6-9 6M6 20l2-4M13 20l1-4M2 9h4',4]]},
l:{nome:'Curandeiro',ceu:'misterio',txt:'Mantém você e o monstro de pé.',ic:'M12 21C5 16 3 12 3 8.500 3 5 8 3 12 8c4-5 9-3 9 .5 0 3.500-2 7.500-9 12.500z',fig:'M180 208 C104 154 78 116 82 78 C88 34 148 24 180 74 C212 24 272 34 278 78 C282 116 256 154 180 208Z',li:LG,est:[
['Raio de luz',1,180,190,'Atravessa os inimigos e cura vocês dois. Libera a arma Cajado.','M3 21 14 10M14 10l1-5 1.500 3.500L20 10l-3.500 1.500L15 15zM5 13l2 .5M10 18l.5 2',1],
['Mão leve',3,100,122,'+12% em toda cura.'],
['Bênção',1,260,122,'Círculo no chão que cura quem estiver dentro.','M12 21C5 16 3 12 3 8.500 3 5 8 3 12 8c4-5 9-3 9 .5 0 3.500-2 7.500-9 12.500zM12 10v6M9 13h6',2],
['Laço de vida',1,126,46,'Por 12 segundos, seu dano cura o monstro e um pouco você.','M7 12c0-3 4-3 5 0s5 3 5 0-4-3-5 0-5 3-5 0zM3 12h2M19 12h2',2],
['Renascer',1,234,46,'Levanta os monstros caídos e cura todo mundo.','M12 21v-9M12 12c-5 0-8-3-8-8 5 0 8 3 8 8zM12 12c5 0 8-3 8-8-5 0-8 3-8 8M7 21h10',4]]},
u:{nome:'Runista',ceu:'misterio',txt:'Desenha armadilhas no chão.',ic:'M12 2v20M12 5l7 4-7 5M12 14l-7 4M5 6l7 4',fig:'M180 12 V216 M180 34 L256 74 L180 118 M180 118 L104 162 M104 56 L180 98',li:[[0,1],[0,2],[2,3],[2,4],[1,2]],est:[
['Runa de fogo',1,180,196,'Desenha uma runa que explode quando um inimigo pisa. Libera a arma Cajado.','M12 3c1 4 5 5 5 10a5 5 0 0 1-10 0c0-2 1-3 2-4 0 2 1 3 2 3 1-3-1-5 1-9zM4 21h16',1],
['Tinta forte',3,106,160,'Runas duram 30% mais e ferem 10% mais.'],
['Runa de raiz',1,186,116,'Prende por 3,5 segundos quem pisar.','M12 3v9M12 12l-6 8M12 12l6 8M12 12v9M8 8l4 4 4-4',1],
['Corrente',1,106,52,'Uma runa acende as vizinhas.'],
['Círculo antigo',1,256,72,'Prende o alvo e cerca ele com quatro runas de fogo.','M12 3a9 9 0 1 0 0 18 9 9 0 0 0 0-18M12 7l5 8H7zM12 3v4M20 16l-3-1M4 16l3-1',4]]},
n:{nome:'Andarilho da Névoa',ceu:'misterio',txt:'Chega sem ser visto e some quando quer.',ic:'M3 8c3-2 7-1 9 1 2-2 6-3 9-1 0 5-3 8-6 7l-3-2-3 2c-3 1-6-2-6-7z',fig:'M82 66 C116 42 158 52 180 68 C202 52 244 42 278 66 C288 124 246 176 206 156 C196 146 190 138 180 138 C170 138 164 146 154 156 C114 176 72 124 82 66Z M112 94 C126 80 150 84 158 102 C142 108 122 106 112 94Z M202 102 C210 84 234 80 248 94 C238 106 218 108 202 102Z',li:[[0,1],[0,2],[1,3],[2,4]],est:[
['Passo mudo',3,180,140,'As criaturas percebem você 15% mais tarde.'],
['Emboscada',3,98,58,'+25% de dano em quem não viu você.'],
['Névoa',1,262,58,'Por 5 segundos os inimigos perdem você de vista. O primeiro golpe conta como emboscada.','M4 8h11a3 3 0 1 0-3-3M3 12h17M5 16h12M8 20h8',2],
['Mão rápida',2,130,176,'+12% de chance no selo em quem não viu você.'],
['Sombra dupla',1,230,176,'Deixa no lugar uma cópia sua que atrai os inimigos.','M9 4a3 3 0 1 0 0 6 3 3 0 0 0 0-6M3 20c0-5 3-8 6-8s6 3 6 8M16 5a3 3 0 0 1 0 5M18 13c2 1 3 4 3 7',3]]},
q:{nome:'Alquimista',ceu:'misterio',txt:'Joga frascos e melhora poções.',ic:'M9 3h6M10 3v6L4 19c-1 2 0 3 2 3h12c2 0 3-1 2-3L14 9V3M7 15h10',fig:'M152 18 H208 M162 18 V80 L98 180 C88 200 100 212 118 212 H242 C260 212 272 200 262 180 L198 80 V18 M126 138 H234',li:[[0,1],[0,2],[1,3],[2,3],[3,4]],est:[
['Frasco ácido',1,180,192,'Quem pisa na poça sofre 30% a mais de todo mundo.','M9 3h6M10 3v6L4 19c-1 2 0 3 2 3h12c2 0 3-1 2-3L14 9V3M9 17h.1M13 15h.1M15 18h.1',1],
['Boa mistura',3,104,186,'Suas poções curam 30% a mais.'],
['Isca',1,256,186,'Atrai as criaturas para onde você jogar. Distraídas, elas são mais fáceis de capturar.','M8 13c-3 0-5-2-5-4s2-3 4-2c0-3 4-4 6-2 3-2 7 0 6 4 2 1 1 4-1 4M8 13l2 8h4l2-8z',1],
['Reação',1,180,104,'Dois frascos no mesmo lugar explodem.'],
['Elixir da fera',1,180,34,'Por 10 segundos seu monstro cresce e bate 50% mais forte.','M12 22c5 0 8-3 8-7 0-5-5-7-8-13-3 6-8 8-8 13 0 4 3 7 8 7zM9 15l3-3 3 3M12 12v6',3]]},
i:{nome:'Irmão de Alma',ceu:'laco',txt:'Você e o monstro viram um só.',ic:'M12 12C9 5 3 6 3 12s6 7 9 0c3-7 9-6 9 0s-6 7-9 0z',fig:'M180 112 C148 44 80 48 80 112 C80 176 148 180 180 112 C212 44 280 48 280 112 C280 176 212 180 180 112',li:[[0,1],[0,2],[1,3],[2,4],[0,3]],est:[
['Um pelo outro',2,180,112,'Seu monstro toma para ele 15% do dano que você sofre.'],
['Dupla mortal',3,112,62,'+12% no golpe em dupla.'],
['Troca de lugar',1,248,62,'Você e o monstro trocam de posição e atordoam quem estiver perto.','M4 8h13M13 4l4 4-4 4M20 16H7M11 12l-4 4 4 4',1],
['Mesmo coração',1,112,164,'Quem está bem cura o outro aos poucos.'],
['Dupla lendária',1,248,164,'Golpe em dupla na hora, mesmo com o inimigo firme.','M4 20 14 6l2 2L6 21zM20 20 10 6M12 2v3M3 9l3 1M21 9l-3 1',3]]},
m:{nome:'Maestro',ceu:'laco',txt:'Canções que movem a equipe.',ic:'M9 18V5l11-2v13M9 18a3 3 0 1 1-6 0 3 3 0 0 1 6 0M20 16a3 3 0 1 1-6 0 3 3 0 0 1 6 0',fig:'M126 16 C84 86 104 172 180 210 C256 172 276 86 234 16 M136 54 H224 M158 54 V194 M180 54 V204 M202 54 V194',li:LG,est:[
['Marcha',1,180,194,'Por 10 segundos seus monstros atacam bem mais vezes.','M5 9h14v8c0 2-14 2-14 0zM5 9c0-2 14-2 14 0s-14 2-14 0M8 4l3 4M17 3l-4 5',2],
['Fôlego',3,104,118,'Canções duram 20% mais.'],
['Acalanto',1,256,118,'As criaturas em volta caem no sono por 4 segundos. Um golpe acorda.','M4 5h7l-7 8h7M14 12h6l-6 7h6',2],
['Dueto',1,130,40,'Chama um segundo monstro da equipe por 14 segundos.','M7 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6M17 5a3 3 0 1 0 0 6 3 3 0 0 0 0-6M2 20c0-4 2-7 5-7s5 3 5 7M12 20c0-4 2-7 5-7s5 3 5 7',3],
['Grande sinfonia',1,230,40,'Três monstros lutam juntos por 12 segundos, em ritmo de marcha.','M4 18V8l4-1v9M10 16V5l4-1v10M16 14V3l4-1v10M4 18a2 2 0 1 1-2-2M10 16a2 2 0 1 1-2-2M16 14a2 2 0 1 1-2-2',4]]},
t:{nome:'Metamorfo',ceu:'laco',txt:'Usa a força do monstro que anda com você.',ic:'M12 21c-4 0-6-2-6-4 0-3 3-5 6-5s6 2 6 5c0 2-2 4-6 4zM5 11a2 2.500 0 1 0 0-.1M10 6a2 2.500 0 1 0 0-.1M16 6a2 2.500 0 1 0 0-.1M20 11a2 2.500 0 1 0 0-.1',fig:'M180 208 C124 208 114 166 146 140 C162 122 198 122 214 140 C246 166 236 208 180 208Z M104 92 C86 92 84 134 104 136 C122 134 122 92 104 92Z M148 30 C128 32 128 82 148 84 C168 82 168 32 148 30Z M212 30 C192 32 192 82 212 84 C232 82 232 32 212 30Z M256 92 C238 92 238 134 256 136 C276 134 274 92 256 92Z',li:[[0,1],[0,2],[2,3],[3,4]],est:[
['Eco da fera',1,180,170,'Você usa um golpe do monstro que anda com você.','M5 5c2 5 2 9 0 14M10 4c3 6 3 10 0 16M15 5c3 5 3 9 0 14M20 7c1 4 1 6 0 10',1],
['Sangue afim',1,104,112,'Você sofre menos dos golpes a que o seu monstro resiste.'],
['Garras',2,148,54,'Seu ataque ganha o tipo do monstro: dói 20% mais em quem for fraco a ele.'],
['Duas feras',1,212,54,'O eco também chama o segundo monstro da equipe.'],
['Forma viva',1,256,112,'Você vira a fera por 10 segundos: mais dano e menos dor.','M4 4l4 5h8l4-5v9c0 5-4 8-8 8s-8-3-8-8zM9 13h.1M15 13h.1M10 17h4',4]]},
s:{nome:'Mestre dos Selos',ceu:'laco',txt:'Captura como ninguém.',ic:'M12 2a10 10 0 1 0 0 20 10 10 0 0 0 0-20M12 6l1.800 4 4.200.4-3.200 2.900 1 4.200L12 15.300l-3.800 2.200 1-4.200L6 10.400l4.200-.4z',fig:'M180 18 A94 94 0 1 1 179.900 18 M180 54 L198 96 L242 100 L208 130 L218 174 L180 150 L142 174 L152 130 L118 100 L162 96Z',li:[[0,1],[0,2],[1,3],[2,4]],est:[
['Pulso firme',3,180,112,'+6% de chance em todo selo.'],
['Voz calma',1,100,80,'As criaturas em volta param de lutar e chegam perto, curiosas.','M4 12c0-5 4-8 8-8s8 3 8 8-4 7-8 7l-5 2 1-3c-2-1-4-3-4-6zM9 12h6',2],
['Selo duplo',1,260,80,'Lança selos em duas criaturas de uma vez. Gasta dois.','M8 4a5 5 0 1 0 0 10A5 5 0 0 0 8 4M16 10a5 5 0 1 0 0 10 5 5 0 0 0 0-10',1],
['Laço raro',2,118,174,'Criaturas raras aparecem mais.'],
['Selo vivo',1,242,174,'Uma criatura cansada luta por você durante 20 segundos.','M12 2a7 7 0 0 0-7 7c0 6 7 13 7 13s7-7 7-13a7 7 0 0 0-7-7M9 9l2 2 4-4',3]]}};
const IDS=Object.keys(CON),HAB={},E=id=>CON[id[0]].est[id[1]-1];for(const c of IDS)CON[c].est.forEach((e,i)=>{if(e[5])HAB[c+(i+1)]={id:c+(i+1),nome:e[0],usa:e[4],ic:e[5],c:e[6],cor:CEU[CON[c].ceu][1]}});
const ARMA={escudo:['Espada e escudo','Aguenta mais e deixa os inimigos tontos.',()=>1],dupla:['Duas lâminas','Rápida e forte, sem defesa.',()=>t('e4')],arco:['Arco','Ataca de longe. Um pouco mais lento.',()=>t('a1')],cajado:['Cajado','Ataca de longe e cura o monstro um pouco.',()=>t('l1')||t('u1')],lanca:['Lança','Alcance maior, e serve montado.',()=>t('c3')]};
// título: nasce das duas constelações mais fortes
const TIT={ge:'Mestre de Armas',ga:'Sentinela da Torre',gc:'Cavaleiro de Ferro',gl:'Paladino',gu:'Muralha Rúnica',gn:'Guarda das Sombras',gq:'Guardião do Caldeirão',gi:'Escudo Irmão',gm:'Muralha que Canta',gt:'Casca de Fera',gs:'Carcereiro das Feras',
ea:'Caçador de Guerra',ec:'Lâmina a Galope',el:'Espada da Aurora',eu:'Lâmina Rúnica',en:'Fio da Névoa',eq:'Lâmina Envenenada',ei:'Duas Almas, Uma Lâmina',em:'Dançarino de Espadas',et:'Garra de Aço',es:'Duelista das Feras',
ac:'Arqueiro das Planícies',al:'Flecha de Luz',au:'Arqueiro Rúnico',an:'Olho na Névoa',aq:'Flecha Venenosa',ai:'Par de Caça',am:'Corda que Canta',at:'Olho de Rapina',as:'Caçador de Selos',
cl:'Cavaleiro da Aurora',cu:'Cavaleiro das Runas',cn:'Cavaleiro Fantasma',cq:'Mascate de Batalha',ci:'Irmão dos Ventos',cm:'Galope Cantado',ct:'Centauro',cs:'Senhor das Montarias',
lu:'Escriba da Luz',ln:'Vela na Névoa',lq:'Médico da Peste',li:'Coração Dividido',lm:'Voz que Cura',lt:'Espírito da Mata',ls:'Pastor de Feras',
un:'Escriba das Sombras',uq:'Arcanista',ui:'Pacto Escrito',um:'Partitura Viva',ut:'Totem',us:'Escrivão dos Selos',nq:'Veneno Silencioso',ni:'Dupla Sombra',nm:'Canção da Meia-noite',nt:'Lobo na Névoa',ns:'Ladrão de Feras',
qi:'Elixir a Dois',qm:'Festa de Taverna',qt:'Criador de Quimeras',qs:'Perfumista de Feras',im:'Dueto Eterno',it:'Um Só Corpo',is:'Amigo das Feras',mt:'Uivo da Lua',ms:'Flautista das Feras',ts:'Rei das Feras'};
const t=id=>P.no[id]||0,em=c=>CON[c].est.reduce((s,_,i)=>s+t(c+(i+1)),0),gastos=()=>Object.values(P.no).reduce((a,b)=>a+b,0),pontos=()=>P.l-gastos(),atr=()=>P.l-1-P.at.v-P.at.e-P.at.f,falta=()=>Math.round((8+12*P.l)*(3+1.05*P.l)); // lutas por nível sobem de 4 no nível 1 para 13 no 10 e 24 no 20 (antes eram sempre 2,7)

const titulo=()=>{const o=IDS.map((c,i)=>[c,em(c),i]).filter(x=>x[1]>0).sort((a,b)=>b[1]-a[1]||a[2]-b[2]);if(!o.length)return'Viajante';if(o.length<2||o[1][1]<2)return CON[o[0][0]].nome;const[a,b]=[o[0],o[1]].sort((x,y)=>x[2]-y[2]);return TIT[a[0]+b[0]]};
const NG=4; // a última estrela pede esta quantidade de pontos na mesma constelação
const trava=id=>{const c=id[0],n=+id[1]-1;if(t(id)>=E(id)[1])return'Completa';if(n==4&&em(c)<NG)return`Pede ${NG} pontos nesta constelação`;if(n&&!CON[c].li.some(([a,b])=>a==n&&t(c+(b+1))||b==n&&t(c+(a+1))))return'Acenda uma estrela vizinha';return pontos()<1?'Sem estrelas para pôr':''};
const eq=()=>P.eq=(P.eq||[]).filter(id=>HAB[id]&&t(id)).slice(0,2);
const arma=()=>ARMA[P.arma]&&ARMA[P.arma][2]()?P.arma:'escudo';
const liga=()=>{if(!S.heroi)S.heroi={...VAZIO(),l:S.guia>8&&S.team.length?Math.max(1,Math.min(TETO,Math.max(...S.team.map(m=>m.l)))):1};P=S.heroi};
// progresso guardado; quem vem dos caminhos antigos recebe todos os pontos de volta
const limpo=q=>{if(!q||!(q.l>0))return undefined;const l=Math.min(TETO,Math.floor(q.l)),o={...VAZIO(),l,xp:Math.max(0,+q.xp||0)};if(q.at){let g=0;for(const k in q.no||{})if(CON[k[0]]&&k.length==2&&E(k)){const n=Math.max(0,Math.min(E(k)[1],q.no[k]|0));if(n&&g+n<=l){g+=n;o.no[k]=n}}let r=l-1;for(const k of'vef'){const n=Math.max(0,Math.min(r,q.at[k]|0));o.at[k]=n;r-=n}if(Array.isArray(q.eq))o.eq=q.eq.filter(id=>HAB[id]&&o.no[id]).slice(0,2);if(ARMA[q.arma])o.arma=q.arma}if(CEU[q.pedra])o.pedra=q.pedra;if(q.pv>=0&&q.pv<1)o.pv=q.pv;return o};
function ganha(xp){const r=[];if(P.l>=TETO)return r;P.xp+=Math.round(xp);while(P.xp>=falta()&&P.l<TETO){P.xp-=falta();P.l++;r.push(P.l)}if(P.l>=TETO)P.xp=0;grava();return r}
const poe=l=>{P=S.heroi={...VAZIO(),l};grava()};
const soma=id=>{if(trava(id))return false;P.no[id]=t(id)+1;if(HAB[id]&&eq().length<2&&!P.eq.includes(id))P.eq.push(id);grava();return true},zera=()=>{P.no={};P.eq=[];P.at={v:0,e:0,f:0};P.arma='escudo';grava()};
const troca=id=>{const e=eq();if(!HAB[id]||!t(id))return false;P.eq=e.includes(id)?e.filter(x=>x!=id):e.length<2?[...e,id]:[e[1],id];grava();return true};
const muda=k=>{if(!ARMA[k]||!ARMA[k][2]())return false;P.arma=k;grava();return true},cresce=k=>{if(atr()<1)return false;P.at[k]++;grava();return true};
// ---- tela: o céu no meio, constelações de um lado, a estrela escolhida do outro ----
const FUNDO=[...Array(70)].map((_,i)=>[(i*83.7+17)%356+2,(i*47.3+31)%234+2,.45+(i*7%5)*.2]);
let ab='g',st='g1',pag='guerra';
function tela(pain,fim){const sv=(d,c)=>`<svg viewBox="0 0 24 24"${c?` style="--c:${c}"`:''}><path d="${d}"/></svg>`;
const pinta=()=>{const pt=pontos(),na=atr(),C=CON[ab],cor=CEU[C.ceu][1],tab=(k,n,x)=>`<button data-p="${k}" class="${pag==k?'a':''}">${n}${x||''}</button>`;
const cab=`<div class="cab"><b>${titulo()}</b><span>Nível ${P.l}</span><i class="vx"><s style="transform:scaleX(${P.l>=TETO?1:P.xp/falta()})"></s></i><em class="${pt>0?'on':''}">${pt==1?'1 estrela':pt+' estrelas'}</em>${Object.entries(CEU).map(([k,v])=>tab(k,v[0])).join('')}${tab('eu','Herói',na>0?`<u>${na}</u>`:'')}</div>`;
let meio;if(pag=='eu'){const lin=(k,n,x)=>`<div class="at"><span><b>${n}</b> ${P.at[k]}<br><small>${x}</small></span><button data-a="${k}" ${na>0?'':'disabled'} aria-label="Aumentar ${n}">+</button></div>`;
meio=`<div class="eu"><div><h3>Atributos <small>${na>0?`${na} para distribuir`:'mais um a cada nível'}</small></h3>${lin('v','Vida','+8 de vida por ponto')}${lin('e','Energia','as brasas enchem 4% mais rápido')}${lin('f','Fôlego','a esquiva volta 3% antes')}<p class="pd">${P.pedra?`Bênção da <b>Pedra d${P.pedra=='guerra'?'a Guerra':P.pedra=='laco'?'o Laço':'o Mistério'}</b>`:'Há três pedras antigas em Aldoria, ao lado da igreja. Cada uma dá uma bênção.'}</p></div>
<div><h3>Arma</h3>${Object.entries(ARMA).map(([k,a])=>{const tem=a[2]();return`<button data-w="${k}" class="ar${arma()==k?' a':''}${tem?'':' f'}"><b>${a[0]}</b><span>${tem?a[1]:({dupla:'Estrela Duas lâminas, em Espadachim',arco:'Estrela Tiro firme, em Arqueiro',cajado:'Estrela Raio de luz ou Runa de fogo',lanca:'Estrela Lança, em Cavaleiro'})[k]}</span></button>`}).join('')}</div></div>`}
else{const lis=IDS.filter(c=>CON[c].ceu==pag),e=E(st),r=t(st),tr=trava(st),h=HAB[st];
const lin=C.li.map(([a,b])=>{const A=C.est[a],B=C.est[b],u=t(ab+(a+1)),v=t(ab+(b+1));return`<line x1="${A[2]}" y1="${A[3]}" x2="${B[2]}" y2="${B[3]}" class="${u&&v?'v':u||v?'q':''}"/>`}).join('');
const est=C.est.map((x,i)=>{const id=ab+(i+1),n=t(id),X=x[2],Y=x[3],up=Y>196;return`<g data-n="${id}" class="${n?'v':!trava(id)?'q':''}${st==id?' s':''}${x[5]?' h':''}" role="button" aria-label="${x[0]}, ${n} de ${x[1]}"><circle cx="${X}" cy="${Y}" r="25" class="t"/><circle cx="${X}" cy="${Y}" r="14" class="a"/><path d="M${X} ${Y-10}l2.500 7.500 7.500 2.500-7.500 2.500L${X} ${Y+10}l-2.500-7.500-7.500-2.500 7.500-2.500z"/>${x[1]>1?[...Array(x[1])].map((_,j)=>`<circle cx="${X-(x[1]-1)*4+j*8}" cy="${Y+20}" r="2.600" class="p${j<n?' c':''}"/>`).join(''):''}<text x="${Math.max(48,Math.min(312,X))}" y="${x[7]?Y-20:Y+(x[1]>1?35:29)}">${x[0]}</text></g>`}).join('');
meio=`<div class="ce" style="--c:${cor}"><div class="li">${lis.map(c=>`<button data-c="${c}" class="${c==ab?'a':''}">${sv(CON[c].ic,cor)}<span>${CON[c].nome}${em(c)?`<br><small>${em(c)} ${em(c)>1?'pontos':'ponto'}</small>`:''}</span></button>`).join('')}</div>
<svg class="ct" viewBox="0 0 360 240">${FUNDO.map(([x,y,r])=>`<circle cx="${x}" cy="${y}" r="${r}" class="f"/>`).join('')}<path class="fig" d="${C.fig}"/>${lin}${est}</svg>
<div class="ex"><p class="c">${C.nome}: ${C.txt}</p><p><b>${e[0]}</b> ${e[1]>1?`<small>${r} de ${e[1]}</small>`:r?'<small>acesa</small>':''}<br>${e[4]}${e[1]>1?' Por ponto.':''}</p><p class="tp">${h?`Habilidade de botão · <em>${'●'.repeat(h.c)}</em>`:'Sempre ativa'}</p>
${r>=e[1]&&h?'':`<button class="mais" ${tr?'disabled':''}>${tr||(r?'Pôr mais um':'Acender')}</button>`}${h&&r?`<button class="usa${eq().includes(st)?' a':''}">${eq().includes(st)?'Em uso na luta':'Usar na luta'}</button>`:''}</div></div>`}
const sl=[0,1].map(i=>{const h=HAB[eq()[i]];return h?`<button class="sl" data-s="${h.id}" style="--c:${h.cor}">${sv(h.ic,h.cor)}<span>${h.nome}</span></button>`:`<span class="sl vz">vazio</span>`}).join('');
pain.innerHTML=`<div class="cx he">${cab}${meio}<div class="pe"><span class="nl">Na luta:</span>${sl}<span class="nl am">${ARMA[arma()][0]}</span><button data-z="1" ${gastos()||P.l-1-atr()?'':'disabled'}>Refazer tudo</button><button class="a" data-f="1">Voltar</button></div></div>`};
pinta();const bom=()=>[659,880,1175].forEach((f,i)=>tom(f,.22,'sine',.05,i*.06));
pain.onclick=v=>{const q=k=>v.target.closest('['+k+']');let x;if(x=q('data-n'))st=x.dataset.n;else if(x=q('data-c')){ab=x.dataset.c;st=ab+'1'}else if(x=q('data-p')){pag=x.dataset.p;if(pag!='eu'&&CON[ab].ceu!=pag){ab=IDS.find(c=>CON[c].ceu==pag);st=ab+'1'}}else if(x=q('data-s')){st=x.dataset.s;ab=st[0];pag=CON[ab].ceu}else if(x=q('data-a')){if(cresce(x.dataset.a))tom(660,.16,'sine',.05)}else if(x=q('data-w')){if(muda(x.dataset.w))SOM.toca('esquiva',.2,0,0,1.5)}
else if(v.target.closest('.mais')){if(soma(st))bom()}else if(v.target.closest('.usa'))troca(st)&&SOM.toca('esquiva',.2,0,0,1.5);else if(q('data-z')){if(!pain.dataset.z){pain.dataset.z=1;q('data-z').textContent='Tem certeza?';return}zera()}else if(q('data-f')){pain.onclick=null;delete pain.dataset.z;return fim()}else return;delete pain.dataset.z;pinta()}}
const CSS=`#cp .he{width:min(940px,98vw);max-width:none;max-height:98vh;padding:6px 10px;display:flex;flex-direction:column;gap:5px}#cp .he button{font:700 14px Georgia,serif;min-height:38px;padding:3px 11px}#cp .he small{font-size:12px;opacity:.8;font-weight:400}#cp .cab{display:flex;align-items:center;gap:7px;flex-wrap:wrap}#cp .cab>b{color:#ffe08a;font-size:18px}#cp .cab .vx{width:56px;height:7px;background:#0b0814;border:1px solid #7a6aa0;border-radius:5px;overflow:hidden}#cp .cab .vx s{display:block;height:100%;background:#7fd0ff;transform-origin:0 0}#cp .cab>span{font-size:13px;opacity:.8}#cp .cab em{margin-right:auto;font-style:normal;opacity:.75;font-size:14px}#cp .cab em.on{opacity:1;color:#2a1400;background:#ffd860;border-radius:9px;padding:1px 9px;font-weight:700}#cp .cab button{opacity:.72;position:relative}#cp .cab button.a{opacity:1;box-shadow:0 0 0 2px #ffd860}#cp .cab u{position:absolute;right:-4px;top:-5px;min-width:17px;border-radius:9px;background:#ffd860;color:#2a1400;font:700 11px/17px Georgia,serif;text-decoration:none}
#cp .ce{display:grid;grid-template-columns:148px minmax(0,1fr) minmax(150px,226px);gap:8px;text-align:left;min-height:0}#cp .li{display:flex;flex-direction:column;gap:5px}#cp .li button{flex:1;min-height:46px;display:flex;align-items:center;gap:7px;text-align:left;line-height:1.05;font-size:13px;color:#fff4d8;background:linear-gradient(#352c54,#1d1636);border:1.5px solid #4a3f70;padding:3px 7px}#cp .li button.a{border-color:#ffd860;background:linear-gradient(#54431f,#2c2140)}#cp .he .li svg,#cp .he .sl svg{flex:none;width:32px;height:32px;padding:6px;box-sizing:border-box;border-radius:50%;background:radial-gradient(circle at 50% 55%,var(--c),#120c1e 128%);border:2px solid #e6c56a;fill:none;stroke:#fffaf0;stroke-width:1.9;stroke-linecap:round;stroke-linejoin:round}
#cp .ct{width:100%;height:100%;max-height:62vh;display:block;background:radial-gradient(ellipse at 50% 55%,color-mix(in srgb,var(--c) 32%,#0c0a1c),#080616 80%);border-radius:10px;border:1px solid #4a3f70;touch-action:manipulation}.ct .f{fill:#cfd8ff;opacity:.45}.ct .fig{fill:color-mix(in srgb,var(--c) 14%,transparent);stroke:color-mix(in srgb,var(--c) 55%,#fff);stroke-width:1.6;opacity:.42;stroke-linejoin:round;stroke-linecap:round}.ct line{stroke:#6a64a0;stroke-width:1.5;stroke-dasharray:3 4}.ct line.q{stroke:#b9aae8}.ct line.v{stroke:#ffe9a0;stroke-width:2.4;stroke-dasharray:none}.ct .t{fill:#0000}.ct .a{fill:#1a1533;stroke:#5a5480;stroke-width:1.5}.ct g.h .a{stroke-width:2.6}.ct g path{fill:#6a6390}.ct .q .a{stroke:#ffe08a}.ct .q path{fill:#cdbff5}.ct .v .a{fill:var(--c);stroke:#ffe9a0}.ct .v path{fill:#fff8d8}.ct .s .a{stroke:#fff;stroke-width:3.4}.ct g{cursor:pointer}.ct .p{fill:#3a3360}.ct .p.c{fill:#ffe08a}.ct text{fill:#f2eaff;font:700 12.500px Georgia,serif;text-anchor:middle;paint-order:stroke;stroke:#0a0818;stroke-width:3px}
#cp .ex{display:flex;flex-direction:column;gap:5px;overflow:auto}#cp .ex p{margin:0;font-size:14px;line-height:1.28}#cp .ex p b{color:#ffe08a;font-size:16px}#cp .ex .c{font-size:12px;opacity:.75}#cp .ex .tp{font-size:12.500px;opacity:.85}#cp .ex em{font-style:normal;color:#7fd8ff;letter-spacing:1px}#cp .ex button.mais{background:#ffd860;color:#2a1400}#cp .ex button.mais:disabled{background:#3a3158;color:#cbbfe6;opacity:1}#cp .ex button.usa.a{box-shadow:0 0 0 2px #7fd8ff}
#cp .pe{display:flex;align-items:center;gap:7px}#cp .pe .nl{font-size:13px;opacity:.8}#cp .pe .am{margin:0 auto 0 8px}#cp .he .sl{display:flex;align-items:center;gap:6px;font-size:13px;color:#fff4d8;background:#1d1636;border:1.5px solid #4a3f70;padding:2px 9px 2px 3px;border-radius:12px;min-height:38px;box-sizing:border-box}#cp .he .sl.vz{padding:2px 14px;opacity:.55;border-style:dashed}
#cp .eu{display:grid;grid-template-columns:1fr 1fr;gap:14px;text-align:left;overflow:auto}#cp .eu h3{margin:0 0 5px;color:#ffe08a;font-size:16px}#cp .at{display:flex;align-items:center;gap:8px;margin-bottom:5px;background:#1d163699;border-radius:10px;padding:3px 4px 3px 10px;line-height:1.15;font-size:15px}#cp .at span{flex:1}#cp .he .at button{width:44px;font-size:20px;padding:0}#cp .pd{margin:6px 0 0;font-size:13px;opacity:.9}#cp .he .ar{display:flex;flex-direction:column;width:100%;text-align:left;line-height:1.15;margin:0 0 4px;padding:1px 10px;color:#fff4d8;background:linear-gradient(#352c54,#1d1636);border:1.5px solid #4a3f70;min-height:35px;justify-content:center}#cp .he .ar.a{border-color:#ffd860;background:linear-gradient(#54431f,#2c2140)}#cp .he .ar.f{opacity:.55}#cp .ar b{color:#ffe08a;font-size:14px}#cp .ar span{font-weight:400;font-size:12px}
@media(orientation:portrait){#cp .ce,#cp .eu{grid-template-columns:1fr}#cp .li{flex-direction:row;flex-wrap:wrap}#cp .li button{flex:1 1 44%}#cp .pe{flex-wrap:wrap}}`;
return{liga,limpo,get l(){return P.l},get xp(){return P.xp},get at(){return P.at},get pedra(){return P.pedra},CEU,CON,HAB,ARMA,TIT,TETO,t,em,falta,pontos,atr,titulo,trava,eq,arma,muda,cresce,ganha,poe,soma,zera,troca,tela,CSS}})();
