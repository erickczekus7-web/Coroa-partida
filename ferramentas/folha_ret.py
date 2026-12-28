# ret/NNN.png -> folha 7x7 de 256 (base alinhada embaixo) dentro do index.html
import base64,re,io
from PIL import Image,ImageFilter
W=Image.new('RGBA',(1792,1792))
for i in range(49):
    m=Image.open(f'/home/claude/ret/{i:03d}.png').convert('RGBA');m=m.crop(m.getchannel('A').point(lambda v:255*(v>12)).getbbox());k=244/max(m.size);m=m.convert('RGBa').resize((round(m.width*k),round(m.height*k)),Image.LANCZOS).convert('RGBA')
    a=m.getchannel('A');m=m.convert('RGB').filter(ImageFilter.UnsharpMask(.8,50,0));m.putalpha(a)
    W.paste(m,(i%7*256+(256-m.width)//2,i//7*256+250-m.height))
b=io.BytesIO();W.save(b,'WEBP',quality=80,method=6,alpha_quality=90);print(len(b.getvalue()));W.save('/tmp/folha.png')
f='/home/claude/coroa-partida/index.html';s=open(f).read();s,n=re.subn(r"(ATLAS\.src='data:image/webp;base64,)[A-Za-z0-9+/=]+",lambda m:m[1]+base64.b64encode(b.getvalue()).decode(),s);assert n==1;open(f,'w').write(s)
B=Image.new('RGBA',W.size,(74,62,112,255));B.alpha_composite(W);B.convert('RGB').resize((1400,1400),1).save('/tmp/atv.png')
