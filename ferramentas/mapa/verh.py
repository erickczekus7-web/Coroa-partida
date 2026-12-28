# vistas de uma montaria: python3 verh.py x.glb nome saida.png [cabeca]
import sys,shutil
from playwright.sync_api import sync_playwright
shutil.copy(sys.argv[1],'/home/claude/gera/mapa/_v.glb');n=sys.argv[2]
V=[[0,450,800,450,n,75,12,5.0,.62],[800,450,800,450,n,150,28,5.4,.45],[0,0,800,450,n,30,16,4.6,.62],[800,0,800,450,n,20,52,5.2,.45]] if len(sys.argv)<5 else [[0,0,800,900,n,35,8,2.4,1.05],[800,0,800,900,n,85,6,2.4,1.05]]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);g=b.new_page(viewport=dict(width=1600,height=900));g.on('pageerror',lambda e:print('ERRO',e));g.goto('http://127.0.0.1:8400/gera/mapa/ver.html');g.evaluate("carrega('/gera/mapa/_v.glb?'+Date.now())");g.evaluate("l=>foto(1600,900,l)",V);g.screenshot(path=sys.argv[3])
