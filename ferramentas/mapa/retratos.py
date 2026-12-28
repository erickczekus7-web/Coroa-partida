# retratos das conversas, tirados dos modelos 3D
import base64,io
from PIL import Image
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']);g=b.new_page(viewport=dict(width=700,height=800));g.goto('http://127.0.0.1:8400/gera/mapa/ver.html');g.evaluate("carrega('/gera/mapa/%s?'+Date.now())"%(__import__('sys').argv[1:] or ['gente.glb'])[0])
    import sys
    for q in(sys.argv[2:] or None) or ('abadessa','aldeao','alde_','mercador','campones'):
        g.evaluate("""q=>{const c=document.createElement('canvas');c.width=64;c.height=76;const x=c.getContext('2d'),r=x.createRadialGradient(32,26,4,32,40,52);r.addColorStop(0,'#7d6aa8');r.addColorStop(.6,'#3c2f62');r.addColorStop(1,'#1a1230');x.fillStyle=r;x.fillRect(0,0,64,76);const t=new THREE.CanvasTexture(c);t.encoding=THREE.sRGBEncoding;cena.background=t;foto(640,760,[[0,0,640,760,q,(q=='alde_'||q=='iolanda')?-16:16,4,(q=='jurandir'||q=='marta')?1.16:1.02,(q=='aldeao'||q=='nair')?.875:(q=='jurandir'||q=='marta')?.90:.872]])}""",q)
        im=Image.open(io.BytesIO(base64.b64decode(g.evaluate("c.toDataURL('image/png')").split(',')[1]))).convert('RGB').resize((320,380),1);im.save(f"/home/claude/coroa-partida/icones/retrato_{q.strip('_')}.webp",quality=86)
