# Planta de Aldoria: 60 x 48 quadras. Metade cidade, metade arredores. Saída: aldoria.json
import json,numpy as np
W,H=60,48;C=np.full((H,W),'.',dtype='<U1');rg=np.random.default_rng(5)
def r(x0,y0,x1,y1,c,so=None):
    for y in range(max(0,y0),min(H,y1+1)):
        for x in range(max(0,x0),min(W,x1+1)):
            if so is None or C[y,x] in so:C[y,x]=c
def el(cx,cy,rx,ry,c,so=None,b=0.):
    for y in range(H):
        for x in range(W):
            a=np.arctan2(y-cy,x-cx);k=1+b*np.sin(a*3+cx)+b*.6*np.sin(a*5+cy)
            if ((x-cx)/rx)**2+((y-cy)/ry)**2<=k*k and (so is None or C[y,x] in so):C[y,x]=c
# ================= arredores (leste): mata fechada e, dentro dela, os espaços de luta =================
r(34,0,59,47,'T')
CLA=dict(norte=(41.5,8,6.4,4.7),campo=(46.5,21.5,10.8,6.6),sul=(41.5,37,6.4,4.8),caverna=(53,11.6,4.4,3.6),lago=(52.5,30.5,5.2,2.8))
for k,(x,y,a,b) in CLA.items():el(x,y,a,b,'.',None,.05)
def trilha(pts,l=1.5):  # caminho largo: 3 quadras livres, com a trilha de terra no meio
    for (a,b),(c,d) in zip(pts,pts[1:]):
        n=int(max(abs(c-a),abs(d-b))*4)+1
        for t in np.linspace(0,1,n):
            x,y=a+(c-a)*t,b+(d-b)*t
            for v in range(H):
                for u in range(W):
                    if (u-x)**2+(v-y)**2<=l*l and C[v,u]=='T':C[v,u]='.'
TR=[[(35,14.5),(38,14.5),(40,12),(41,9)],[(38,14.5),(42,17),(46,20)],[(35,34.5),(38,35),(41,36)],[(41,33),(43,29),(45,26)],[(48,16),(51,13)],[(47,8),(50,10)],[(50,26),(52,29)],[(47,38),(48,33),(51,31)],[(46,20),(48.4,18.4),(48,16)],[(46,20),(45.8,23),(45,26)],[(45.8,23),(48,25.2),(50,26)],[(41,9),(44,8.2),(47,8)],[(41,33),(41.2,34.6),(41,36)],[(41,36),(44,36),(47,38)],[(51,13),(53,11),(53,9.6)],[(50,10),(51,11.4),(53,11)]]
for t in TR:trilha(t,1.75)
# lago e gruta
el(53.5,38.5,5.0,5.2,'~',None,.06);r(47,41,50,42,'.','T')
# morro com a boca da caverna, no canto nordeste
el(54.5,3.0,6.4,5.2,'M',None,.04);r(48,0,59,1,'M');C[8,53]='O'
el(53,11.4,3.6,2.6,'.','TM')
# mato alto: onde os monstros se escondem, em manchas nas beiradas das clareiras
for x,y,a,b in((38,6,2.4,2.),(45.5,10.5,2.6,1.6),(38.5,24.5,2.6,2.2),(54,18.5,2.6,2.),(48,26.5,3.,1.4),(42,16.2,2.,1.2),(37.5,39.5,2.2,2.),(45.5,34.6,2.4,1.6),(55.6,31.,2.,1.5),(50.2,12.6,1.6,1.4)):el(x,y,a,b,',','.',.12)
# obstáculos que param golpes: pedras e troncos dentro das clareiras, longe das passagens
OBS=[(40,20,'rocha'),(52,24,'rocha'),(47,17,'tronco'),(44,6,'rocha'),(40,40,'tronco'),(44,38,'rocha'),(50,21,'menir'),(43,24,'menir')]
# ================= rio =================
rio=lambda y:31.5+1.1*np.sin(y/6.+.6)
for y in range(H):
    c=rio(y)
    for x in range(W):
        if abs(x-c)<=1.35:C[y,x]='~'
        elif x>c and x<=35 and C[y,x]=='T' and abs(x-c)<2.4:C[y,x]='.'
r(33,43,36,45,'.','T')
# ================= cidade (oeste) =================
r(0,0,28,47,'.');r(0,0,28,1,'T');r(0,0,0,47,'T');r(0,46,28,47,'T')
r(1,2,28,2,'W');r(1,2,1,45,'W');r(28,2,28,45,'W')      # muralha
r(29,0,30,47,'.','T')
# ruas de pedra
def rua(x0,y0,x1,y1):r(x0,y0,x1,y1,'p')
rua(2,8,26,9);rua(2,14,30,15);rua(14,3,15,41);rua(25,8,26,41);rua(2,34,30,35);rua(8,40,26,41);rua(1,24,9,25);rua(20,24,26,25)
rua(9,20,20,28);rua(5,14,6,25)
C[24:26,1]='p'
# pontes
for y in(14,15,34,35):
    for x in range(29,36):
        if C[y,x]=='~':C[y,x]='B'
        elif C[y,x] in '.T':C[y,x]='p' if x<31 else '='
r(33,14,36,15,'=','.T');r(33,34,36,35,'=','.T')
def terra(pts):
    for (a,b),(c,d) in zip(pts,pts[1:]):
        for t in np.linspace(0,1,int(max(abs(c-a),abs(d-b))*4)+1):
            x,y=int(round(a+(c-a)*t)),int(round(b+(d-b)*t))
            for u,v in((x,y),(x,y+1)):
                if C[v,u] in '.,T':C[v,u]='='
for t in TR:terra(t)
# ---- casas: x, linha da porta, largura, telha, parede, empena, janela, porta, lado da chaminé, andares
T1,T2,T3,T4,T5='c8552e','4f74a4','b9622e','a8462c','6f7f8c'
CASAS=[(4,7,2.5,T1),(8,6,2.4,T2),(11,7,2.45,T3),(18,7,2.45,T4),(21,6,2.4,T5),(24,7,0,0),
(3,13,2.4,T3),(9,13,2.45,T4),(12,12,2.4,T1),(18,13,2.45,T2),(21,13,2.4,T3),(24,12,0,0),
(3,20,2.45,T5),(23,20,2.45,T1),(4,30,2.4,T4),
(3,33,2.4,T1),(7,33,2.45,T2),(11,32,2.4,T3),(18,33,2.45,T4),(22,31,0,0),
(10,39,2.45,T1),(12.99,39,0,0),(18,39,2.4,T3),(21,39,2.45,T2),(24,38,0,0),(18,44,2.4,T5),(22,44,2.45,T1)]
CASAS=[c for c in CASAS if c[2]]
LOC=[(8,19,'cura'),(18,19,'loja'),(22,33,'estabulo'),(10,21,'abadessa'),(11,19,'p0'),(13,19,'p1'),(16,19,'p2')]
DEC=[];SOL=set()
def ob(x,y,t):C[y,x]='#';DEC.append([x,y,t])
for x,y,*_ in CASAS:
    assert all(C[y-b,x+a] in '.' for a in(-1,0,1) for b in(0,1)),('casa',x,y,[C[y-b,x+a] for a in(-1,0,1) for b in(0,1)])
    DEC.append([x,y,'casa']);C[y,x]='#';SOL|={(x+a,y-b) for a in(-1,0,1) for b in(0,1)}
for x,y,t in LOC:
    if t in('cura','loja','estabulo'):
        assert all(C[y-b,x+a]=='.' for a in(-1,0,1) for b in(0,1,2)),('loc',x,y,t,[C[y-b,x+a] for b in(0,1,2) for a in(-1,0,1)]);SOL|={(x+a,y-b) for a in(-1,0,1) for b in(0,1,2)}
# caminho da porta até a rua
for x,y,*_ in CASAS+[(l[0],l[1]) for l in LOC[:3]]:
    v=y+1
    while v<H and C[v,x]=='.':C[v,x]='p';v+=1
# praça: chafariz no meio, estátua, bancas
for a in(-1,0,1):
    for b in(-1,0,1):SOL.add((15+a,24+b))
ob(15,24,'chafariz');ob(10,26,'estatua');
for x,y in((18,26),(19,26),(18,23)):ob(x,y,'banca')
ob(12,22,'banco');ob(12,27,'banco');ob(20,28,'poco') if False else None
# jardim com laguinho
el(6.4,28.6,1.6,1.2,'~','.');ob(3,27,'banco');ob(9,30,'canteiro')
# três pedras antigas: Guerra, Mistério e Laço
for x,t in((11,'p0'),(13,'p1'),(16,'p2')):
    assert C[19,x]=='.',(x,C[19,x]);C[19,x]='#';DEC.append([x,19,t])
# lavoura e moinho no sudoeste
ob(4,40,'moinho')
for x in range(2,8):
    for y in(43,44):ob(x,y,'horta')
for x in range(2,8):ob(x,45,'cerca')
# cais
for y in(43,44):
    C[y,28]='.'
ob(26,44,'caixas');
# muro vira objeto; poço do bairro norte
ob(23,16,'poco');ob(6,11,'arvorep');ob(20,10,'arvorep');ob(12,17,'arvorep');ob(23,28,'arvorep');ob(21,29,'arvorep');ob(8,37,'arvorep');ob(23,42,'arvorep');ob(3,17,'arvorep');ob(26,18,'arvorep');ob(26,30,'arvorep')
for x,y,t in OBS:
    assert C[y,x] in '.,',(x,y,t,C[y,x]);ob(x,y,t)
# vida nos quintais: varal, lenha, carroça, pomar, cemitério, canteiros
for x,y,t in((5,37,'varal'),(12,36,'canteiro'),(19,37,'carroca'),(22,42,'canteiro') if 0 else (17,43,'lenha'),(10,43,'pomar'),(12,43,'pomar'),(10,45,'pomar'),(12,45,'pomar'),(25,45,'feno'),(20,45,'canteiro'),(11,17,'tumba'),(11,18,'tumba'),(5,17,'lenha') if 0 else (10,17,'tumba'),(18,11,'varal'),(8,10,'canteiro'),(22,10,'lenha'),(3,10,'pomar'),(4,11,'pomar'),(20,17,'canteiro'),(3,29,'varal') if 0 else (3,26,'canteiro'),(23,30,'feno'),(18,30,'carroca'),(12,30,'canteiro'),(22,26,'canteiro'),(26,21,'lenha'),(7,42,'feno') if 0 else (9,42,'feno'),(21,18,'canteiro'),(24,24,'x')):
    if t!='x' and C[y,x]=='.' and (x,y) not in SOL:ob(x,y,t)
    elif t!='x':print('pulou',x,y,t,C[y,x])
for x,y in((41,22),(49,26),(54,21),(44,18)):
    if C[y,x] in '.,':ob(x,y,'lancas')
    else:print('pulou lanças',x,y,C[y,x])
# margem da cidade com mato e árvores entre a muralha e o rio
for y in range(1,47):
    for x in(29,30):
        if C[y,x]=='.' and (x*7+y*5)%4==0 and not 12<y<17 and not 32<y<37 and not 42<y<45:C[y,x]='T'
BAU=[[2,4],[27,44],[37,4],[56,22],[36,42],[49,34],[57,12],[9,44]]
for x,y in BAU:C[y,x]='#'
NPC=[[12,24,3],[17,24,3],[7,24,3],[15,9,4],[21,15,3],[20,35,4],[14,41,4],[25,22,3],[37,14,2]]
# ---- números do jogo
COD={'.':0,',':1,'T':2,'M':2,'~':3,'=':4,'p':4,'#':5,'W':5,'B':6,'O':5};M=[[COD[c] for c in l] for l in C]
for x,y,_ in LOC:M[y][x]=0
livre=lambda x,y:0<=x<W and 0<=y<H and M[y][x] not in(2,3,5) and (x,y) not in SOL and not any(l[0]==x and l[1]==y for l in LOC)
D={(13,25):0};q=[(13,25)]
for x,y in q:
    for a,b in((1,0),(-1,0),(0,1),(0,-1)):
        k=(x+a,y+b)
        if livre(*k) and k not in D:D[k]=D[(x,y)]+1;q.append(k)
alc=lambda x,y:min((D.get((x+a,y+b),999) for a,b in((0,1),(0,-1),(1,0),(-1,0),(0,0))))
if __name__=='__main__':
    print('\n'.join(''.join(l) for l in C));tot=sum(livre(x,y) for x in range(W) for y in range(H));print('livres',tot,'alcançáveis',len(D),'cidade',sum(k[0]<29 for k in D),'fora',sum(k[0]>32 for k in D))
    for n,l in(('casas',[(c[0],c[1]) for c in CASAS]),('loc',[(l[0],l[1]) for l in LOC]),('baús',BAU),('npc',[n[:2] for n in NPC])):print(n,len(l),[alc(*p) for p in l])
    print('boca',alc(53,9),'mais longe',max(D.values()),max(D,key=D.get))
    for k,(x,y,a,b) in CLA.items():print(k,'livre',sum(livre(u,v) for u in range(W) for v in range(H) if ((u-x)/a)**2+((v-y)/b)**2<=1))
    json.dump(dict(M=M,C=[''.join(l) for l in C],CASAS=CASAS,LOC=LOC,DEC=DEC,BAU=BAU,NPC=NPC,SOL=sorted(map(list,SOL)),TR=TR,CLA=CLA),open('aldoria.json','w'))
