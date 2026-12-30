# escreve lib/cidade.js a partir da planta
import json
D=json.load(open('/home/claude/gera/mapa/aldoria.json'))
fogo=[[29.2,1.10,13.35,1],[29.2,1.10,16.15,1],[29.2,1.10,33.35,1],[29.2,1.10,36.15,1],[37.2,1.10,13.4,1],[37.2,1.10,33.4,1],[51.5,1.10,9.9,1],[54.6,1.10,9.9,1]]
ic={'cura':'⛪','loja':'🏪','estabulo':'🐴','abadessa':'👵'}
d=dict(M=[''.join(map(str,l)) for l in D['M']],LOC=[[x,y,ic[t],t] for x,y,t in D['LOC']],DEC=D['DEC'],BAU=D['BAU'],NPC=D['NPC'],SOL=D['SOL'],fogo=fogo)
open('/home/claude/coroa-partida/lib/cidade.js','w').write('''// Cidades: cada parte do mundo é uma cidade com os arredores dela. Planta gerada por ferramentas/mapa/aldoria_planta.py.
// Por enquanto Aldoria só abre pelo painel de teste e não grava nada.
window.CIDADE=(()=>{const C={on:false,inicio:[13,25]};
const ALDORIA='''+json.dumps(d,ensure_ascii=False,separators=(',',':'))+''';
const troca=(l,n)=>l.splice(0,l.length,...n);
C.nome=()=>S.x<29?'Aldoria':S.x<36?'Rio de Aldoria':S.y<13&&S.x>47?'Morro da Caverna':S.y<14?'Clareira do Norte':S.y<29?'Campo das Lanças':S.x>46&&S.y>32?'Lago de Aldoria':S.y<33?'Trilha da Mata':'Clareira do Sul';
// põe a planta da cidade no lugar do mapa antigo; o resto do jogo continua lendo as mesmas listas
C.abre=()=>{const D=ALDORIA;C.on=true;D.M.forEach((l,y)=>{for(let x=0;x<W;x++)M[y][x]=+l[x]});troca(LOC,D.LOC);troca(DEC,D.DEC);troca(BAU,D.BAU);troca(NPC,D.NPC.map(([x,y,r],i)=>({x,y,vx:x,vy:y,i,cx:x,cy:y,r})));B3.clear();for(const[x,y]of D.SOL)B3.add(x+','+y);
const base=M3D.mapa.regs.vale;for(const k in REG3)delete REG3[k];[[0,30,0,24],[30,60,0,24],[0,30,24,48],[30,60,24,48]].forEach((q,i)=>{REG3['ald'+i]=q;M3D.mapa.regs['ald'+i]={...base,glb:'ald'+i,fogo:D.fogo.filter(f=>f[0]>q[0]-10&&f[0]<q[1]+10&&f[2]>q[2]-10&&f[2]<q[3]+10)}});
const casas=Object.values(CASAS);D.DEC.filter(d=>d[2]=='casa').forEach((d,i)=>{CASAS[d[0]+','+d[1]]=casas[i%casas.length]});
S.mont=-1;S.hpos=[20,35,0];S.bau=[];S.guia=9;if(!S.team.length)S.team=[mon(0,10)];[px,py]=[S.x,S.y]=C.inicio;trilha=[];pet=null;sai3();idle('Aldoria. Os portões do leste levam para fora da cidade.')};
return C})();
''')
