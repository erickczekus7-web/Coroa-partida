# Planta de Aldoria: 120 x 72 quadras. A cidade fica no canto noroeste; o resto são os arredores. Saída: aldoria.json
import json,numpy as np
W,H=120,72;C=np.full((H,W),'.',dtype='<U1');rg=np.random.default_rng(5)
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
# ---- terras novas: colinas, bosque fundo, estrada do leste, lagoa, desfiladeiro, fazenda, mata do sul e ruínas ----
r(60,0,119,71,'T');r(34,48,59,71,'T');r(0,48,30,71,'T')
NOVO=dict(colinas1=(70,10,8.6,7.),colinas2=(82.5,12.5,7.6,7.4),bosque1=(97,9,5.6,5.),bosque2=(109.5,8.5,6.6,5.8),bosque3=(104,18,6.2,4.),acampamento=(77,29,5.4,3.6),lagoa=(76,42,13.6,8.2),mata1=(40,54,5.4,4.2),mata2=(52.5,57,6.4,4.8),mata3=(43,65.3,6.8,4.0),mata4=(55.5,66.8,4.4,3.4),ruinas1=(75,61,10.4,6.6),ruinas2=(92,60,8.4,6.8),ruinas3=(108.5,61.5,7.8,7.2))
for k,(x,y,a,b) in NOVO.items():el(x,y,a,b,'.',None,.06)
r(3,51,27,69,'.');el(3,51,3,3,'T');el(27.5,69.5,3,2.4,'T');el(3,69.5,3.4,2.4,'T')
# desfiladeiro: maciço de pedra cortado por uma passagem em curva
el(105,41,14.5,10.4,'M',None,.03);r(92,34,118,49,'M','T')
DESF=[[(97.5,27),(96,32),(96.5,36.5),(101,39),(106,37.5),(111,40),(113,43.5)],[(113,43.5),(108,47),(102,46.5)],[(104,47),(105.5,51),(106.5,56)]]
def corta(pts,l):
    for (a,b),(c,d) in zip(pts,pts[1:]):
        for t in np.linspace(0,1,int(max(abs(c-a),abs(d-b))*4)+1):
            x,y=a+(c-a)*t,b+(d-b)*t
            for v in range(H):
                for u in range(W):
                    if (u-x)**2+(v-y)**2<=l*l and C[v,u] in 'TM':C[v,u]='.'
for t in DESF:corta(t,2.05)
el(113,43.3,3.9,2.9,'.','TM');el(101.5,46.4,3.,1.9,'.','TM')
TRN=[[(50,26),(55,24),(62,24.5),(70,26),(77,27),(88,26),(97.5,27),(104,28),(110,28.5)],[(62,24.5),(65,18),(70,11)],[(70,11),(76,11.5),(82.5,12.5)],[(82.5,12.5),(85,20),(86,26)],[(82.5,12.5),(90,10),(97,9)],[(97,9),(103,8),(109.5,8.5)],[(109.5,8.5),(107,14),(104,18)],[(104,18),(103,23),(104,28)],
[(77,29),(77,33.5)],[(52,29),(58,32),(64,38.5)],[(64,38.5),(65,44),(70,49)],[(70,49),(76,50.3),(84,48.5)],[(76,50.3),(75.5,55),(75,60)],
[(41,36),(40.5,42),(39.6,47),(40,53)],[(40,53),(46,56.5),(52.5,57)],[(52.5,57),(55.5,62),(55.5,66.5)],[(40,53),(41,60),(43,65)],[(33,60.6),(37,60.4),(41,60)],[(28.5,60.6),(20,61),(14,60.6),(8,61)],[(14,60.6),(14,55),(14,52.5)],[(20,61),(21,66)],
[(52.5,57),(60,59.5),(68,61)],[(68,61),(75,61),(84,60),(92,60)],[(92,60),(100,61.2),(108.5,61.5)],*DESF]
for t in TRN[:-3]:trilha(t,2.0)
TR=TR+TRN
for x,y,a,b in((62.6,13.,2.6,2.6),(76.4,4.6,2.6,1.9),(91,5.4,2.4,2.2),(76.5,18.6,4.2,2.6),(59.8,19.4,2.2,2.0),(94,14.6,2.2,1.6)):el(x,y,a,b,'M','T',.05)
# água nova: lagoa com ilha, e a ponte de tábuas que passa por ela
el(76,42,9.4,5.3,'~',None,.05);el(76,42.4,2.9,1.9,'.');
MADEIRA=[]
def ponte_m(x0,x1,y):  # passadiço de duas quadras de largura
    for x in range(x0,x1+1):
        for v in(y,y+1):
            if C[v,x]=='~':C[v,x]='B'
    xs=[x for x in range(x0,x1+1) if C[y,x]=='B' or C[y+1,x]=='B'];MADEIRA.append([min(xs)-.7,max(xs)+.7,y+.88])
ponte_m(64,74,42);ponte_m(78,88,42)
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
r(28,59,35,62,'.','T');ponte_m(28,35,60)   # ponte de tábuas da fazenda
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
# bichos, mato alto e obstáculos das terras novas
for x,y,a,b in((65.5,7,2.4,2.2),(75,15,2.6,1.6),(79,7.5,2.2,1.8),(87,15,2.2,2.6),(94,11.5,2.,1.8),(101,17,2.,1.8),(112.5,11.5,2.2,1.8),(107,20.3,2.2,1.4),(66,26.5,2.2,1.2),(91,27,2.4,1.2),(66,36,2.2,2.),(85.5,36.6,2.4,1.6),(87,46.5,2.4,1.8),(68,48.2,2.,1.4),(37.4,54,1.8,2.2),(50,59.5,2.6,1.6),(56.5,54.6,1.8,1.6),(40,66.4,2.2,1.6),(47,64,1.6,1.8),(70,57.5,2.6,1.8),(80,64,2.4,1.8),(88,56.6,2.4,1.6),(95.5,63.6,2.2,1.8),(104.5,65.5,2.4,1.8),(112.5,58,2.2,2.),(25,53.5,1.8,1.6),(5.5,62.5,1.6,2.)):el(x,y,a,b,',','.',.12)
for x,y,t in((68,6,'menir'),(71.5,5.6,'menir'),(73.6,8.4,'menir'),(72.4,12.4,'menir'),(66.8,12.8,'menir'),(65.6,9.2,'menir'),(79,14.5,'rocha'),(86,9,'rocha'),(83,17,'tronco'),(95,6,'tronco'),(99.6,10.6,'rocha'),(106,5.6,'coluna'),(112.6,5.6,'coluna'),(107.6,11.6,'coluna'),(113.4,9.4,'muroq'),(105.2,9.2,'muroq'),(101.6,19.8,'tronco'),(106.6,16.8,'rocha'),
(54,22,'tenda2'),(73.4,29.6,'tenda'),(80.6,30.2,'tenda2'),(79.4,27.6,'caixas'),(74.6,31.4,'lenha'),(64.6,28,'rocha'),(94.4,25,'rocha'),(108,30.4,'carroca'),(76.6,41.6,'arvorep'),(63.6,41,'rocha'),(90,40,'rocha'),(81,50.6,'tronco'),
(98.4,34,'cristal'),(103.4,40.6,'cristal'),(110.6,37.8,'cristal'),(115.4,44.4,'cristal'),(110.4,45.4,'rocha'),(99.4,47.6,'cristal'),
(37.6,51.4,'rocha'),(42.6,56.6,'tronco'),(49,55,'rocha'),(55,59.4,'tronco'),(46.4,67,'rocha'),(41,63.6,'tronco'),(57.6,68,'rocha'),
(70,64.6,'coluna'),(73,57.4,'coluna'),(78.6,58.2,'coluna'),(80.6,61.6,'muroq'),(72.4,64.4,'muroq'),(68.4,59,'lancas'),(90,63.6,'coluna'),(94.4,57,'coluna'),(88.6,59.6,'lancas'),(95.4,60.4,'muroq'),(91.6,55.6,'muroq'),(105.4,59,'coluna'),(111.6,63.4,'coluna'),(108.6,56.8,'arcoq'),(103.6,62.6,'lancas'),(113,60.6,'muroq'),(107,66,'coluna'),
(24.4,64.6,'moinho'),(5,56,'feno'),(6.4,55.2,'feno'),(18,65.4,'carroca'),(11.4,52,'espantalho'),(21.4,57,'espantalho'),(23,68,'lenha')):
    x,y=int(round(x)),int(round(y))
    if C[y,x] in '.,':ob(x,y,t)
    else:print('pulou novo',x,y,t,C[y,x])
for x in(*range(6,12),*range(17,23)):
    for y in(53,54,57,58):
        if x<13 and y>56:continue
        if C[y,x]=='.':ob(x,y,'horta')
for x,y in((7,64),(9,64),(11,64),(7,66),(9,66),(11,66)):
    if C[y,x]=='.':ob(x,y,'pomar')
if all(C[59-b,11+a] in '.,=' for a in(-1,0,1) for b in(0,1)):
    CASAS.append((11,59,2.45,T1));DEC.append([11,59,'casa']);C[59,11]='#';SOL|={(11+a,59-b) for a in(-1,0,1) for b in(0,1)}
else:print('casa da fazenda não coube')
LOC.append((77,29,'f0'));FOGO=[[77,.30,29.1,1.5]]
BAU=[[2,4],[27,44],[37,4],[56,22],[36,42],[49,34],[57,12],[9,44],[66,5],[113,6],[115,44],[75,43],[5,66],[57,68],[82,65],[113,64]]
for x,y in BAU:C[y,x]='#'
NPCN=[[17,62,3],[79,29,1]];NPC=[[12,24,3],[17,24,3],[7,24,3],[15,9,4],[21,15,3],[20,35,4],[14,41,4],[25,22,3],[37,14,2]]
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
    json.dump(dict(FOGO=FOGO,MADEIRA=MADEIRA,NOVO=NOVO,NPCN=NPCN,M=M,C=[''.join(l) for l in C],CASAS=CASAS,LOC=LOC,DEC=DEC,BAU=BAU,NPC=NPC,SOL=sorted(map(list,SOL)),TR=TR,CLA=CLA),open('aldoria.json','w'))
