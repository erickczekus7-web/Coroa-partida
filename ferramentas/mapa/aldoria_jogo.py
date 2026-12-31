# escreve lib/cidade.js a partir da planta
import json
D=json.load(open('/home/claude/gera/mapa/aldoria.json'))
fogo=[[29.2,1.10,13.35,1],[29.2,1.10,16.15,1],[29.2,1.10,33.35,1],[29.2,1.10,36.15,1],[37.2,1.10,13.4,1],[37.2,1.10,33.4,1],[51.5,1.10,9.9,1],[54.6,1.10,9.9,1]]
ic={'cura':'⛪','loja':'🏪','estabulo':'🐴','abadessa':'👵','p0':'🗿','p1':'🗿','p2':'🗿'}
d=dict(M=[''.join(map(str,l)) for l in D['M']],LOC=[[x,y,ic[t],t] for x,y,t in D['LOC']],DEC=[q if q[2][0]!='p' or len(q[2])>2 else [q[0],q[1],'menir'] for q in D['DEC']],BAU=D['BAU'],NPC=D['NPC'],SOL=D['SOL'],fogo=fogo)
# quem anda pela cidade: [x, y, raio do passeio, fala]; as falas ficam em index.html (FALAM)
d['NPC']=[[12,24,3,0],[17,24,3,1],[7,24,3,2],[15,9,4,9],[21,15,3,3],[20,35,4,4],[14,41,4,10],[25,22,3,11],[27,16,1,12]]
# casas com morador; nas outras ninguém atende
d['MORA']={'11,7':'3,43','8,6':'7,43','18,13':'12,43','18,33':'16,43','9,13':'33,29'}
casas={f'{x},{y}' for x,y,t in D['DEC'] if t=='casa'};assert set(d['MORA'])<=casas,(set(d['MORA'])-casas,casas)
open('/home/claude/coroa-partida/lib/cidade.js','w').write('''// Cidades: cada parte do mundo é uma cidade com os arredores dela. Planta gerada por ferramentas/mapa/aldoria_planta.py.
// S.area diz onde o jogador está: 'ald' (Aldoria) ou 'velho' (Serra, Pântano e Ermos, até ganharem as próprias cidades).
window.CIDADE=(()=>{const C={on:false,inicio:[13,25],estab:[20,35]};
const ALDORIA='''+json.dumps(d,ensure_ascii=False,separators=(',',':'))+r''';
const troca=(l,n)=>l.splice(0,l.length,...n),gente=l=>l.map(([x,y,r,i])=>({x,y,vx:x,vy:y,i,cx:x,cy:y,r}));let VELHO=null;
C.nome=()=>S.x<29?'Aldoria':S.x<36?'Rio de Aldoria':S.y<13&&S.x>47?'Morro da Caverna':S.y<14?'Clareira do Norte':S.y<29?'Campo das Lanças':S.x>46&&S.y>32?'Lago de Aldoria':S.y<33?'Trilha da Mata':'Clareira do Sul';
// baús de cada área têm lista própria
C.bau=()=>C.on?S.bauA=S.bauA||[]:S.bau=S.bau||[];
C.fechada=c=>C.on&&!ALDORIA.MORA[c[0]+','+c[1]];
// põe a planta no lugar da outra; o resto do jogo continua lendo as mesmas listas
C.poe=area=>{const m=M3D.mapa;if(!VELHO){VELHO={M:M.map(l=>l.slice()),LOC:[...LOC],DEC:[...DEC],BAU:[...BAU],NPC:NPC.map(n=>[n.cx,n.cy,n.r,n.i]).filter(n=>n[3]>3),SOL:[...B3].map(k=>k.split(',')),REG:{...REG3}};
if(m){const base=m.regs.vale;C.REG={};[[0,30,0,24],[30,60,0,24],[0,30,24,48],[30,60,24,48]].forEach((q,i)=>{C.REG['ald'+i]=q;m.regs['ald'+i]={...base,glb:'ald'+i,gente:'chefes',fogo:ALDORIA.fogo.filter(f=>f[0]>q[0]-10&&f[0]<q[1]+10&&f[2]>q[2]-10&&f[2]<q[3]+10)}})}}
const D=area=='ald'?ALDORIA:VELHO;C.on=area=='ald';D.M.forEach((l,y)=>{for(let x=0;x<W;x++)M[y][x]=+l[x]});troca(LOC,D.LOC);troca(DEC,D.DEC);troca(BAU,D.BAU);troca(NPC,gente(D.NPC));B3.clear();for(const[x,y]of D.SOL)B3.add(x+','+y);
const R=C.on?C.REG:VELHO.REG;if(R){for(const k in REG3)delete REG3[k];Object.assign(REG3,R)}};
// moradores que têm casa em Aldoria
C.falas=()=>{const mo=ALDORIA.MORA;for(const k in mo){CASAS[k]=CASAS[mo[k]];FALAM[k]=FALAM[mo[k]]}};
// ao abrir o jogo
C.liga=()=>C.poe(S.area=S.area=='velho'?'velho':'ald');
// muda de lugar; a montaria vai junto
C.vai=(area,x,y,t)=>{const muda=S.area!=area;stop();dentro=null;if(muda){S.area=area;C.poe(area)}px=S.x=x;py=S.y=y;ligado=null;trilha=[];pet=null;sai3();cobre3();soltar();S.x=Math.round(px);S.y=Math.round(py);if(S.hpos)S.hpos=area=='ald'?[...C.estab,S.hpos[2]]:muda?[px+1,py,S.hpos[2]]:S.hpos;save();idle(t)};
// portão do oeste: a estrada para as terras que ainda não têm cidade
C.portao=()=>C.on&&Math.hypot(px-1.5,py-24.5)<1.7;
C.viaja=()=>fala('Guarda: “Daqui a estrada segue para as outras terras. Para onde você vai?”',[['Serra de Ferro (nível 10)',()=>C.vai('velho',8,21,'Serra de Ferro. A estrada do sul volta para Aldoria.')],['Pântano do Bispo (nível 7)',()=>C.vai('velho',33,39,'Pântano do Bispo. A estrada do oeste volta para Aldoria.')],['Ermos (nível 16)',()=>C.vai('velho',44,22,'Ermos Amaldiçoados. Pelo sul você chega ao pântano.')],['Ficar em Aldoria',()=>idle('')]]);
// quem anda até o antigo vale chega ao portão de Aldoria
C.passa=()=>{if(C.on||!VELHO||busy||dentro||window.MEDINDO||window.TESTE&&!window.COMECO||!(px<29.4&&py>23.6))return false;C.vai('ald',3,24,'Você voltou para Aldoria.');return true};
// painel de teste
C.abre=()=>{S.area='ald';C.poe('ald');S.mont=-1;S.hpos=[...C.estab,0];S.bauA=[];S.guia=9;if(!S.team.length)S.team=[mon(0,10)];[px,py]=[S.x,S.y]=C.inicio;ligado=null;trilha=[];pet=null;sai3();idle('Aldoria. Os portões do leste levam para fora da cidade.')};
return C})();
''')
