# retratos dos modelos 3D: python3 retratos.py [ids] -> ret/NNN.png (1024, fundo transparente)
import sys,base64,json
from playwright.sync_api import sync_playwright
ids=[int(x) for x in sys.argv[1].split(',')] if len(sys.argv)>1 and sys.argv[1] else range(49);G=json.load(open('ret/giro.json')) if __import__('os').path.exists('ret/giro.json') else {}
JS="""async([id,giro])=>{const T=THREE;if(!window.RETR){const R=new T.WebGLRenderer({antialias:true,alpha:true,preserveDrawingBuffer:true});R.outputEncoding=T.sRGBEncoding;R.setSize(1024,1024);const S=new T.Scene(),C=new T.PerspectiveCamera(30,1,.05,30),sol=new T.DirectionalLight('#fff2dc',.95),bo=new T.DirectionalLight('#9ab8ff',.6),B=new T.Group();sol.position.set(-1.5,3,2.5);bo.position.set(2,1.5,-3);S.add(sol,bo,new T.HemisphereLight('#fff4e0','#4a3050',.95),B);window.RETR={R,S,C,B}}
const{R,S,C,B}=RETR;while(B.children.length)B.remove(B.children[0]);const d=await SITE.pega(`modelos/criaturas/${String(id).padStart(3,'0')}.glb`);const cib=window.createImageBitmap;window.createImageBitmap=undefined;const lt=new T.GLTFLoader();lt.setMeshoptDecoder(MeshoptDecoder);
const g=await new Promise((ok,no)=>lt.parse(d,'',ok,no));window.createImageBitmap=cib;GOLPEIA3(g,id);FOGO(g.scene);LUZ(g.scene);B.add(g.scene);g.scene.scale.setScalar(M3D.escr[id]);g.scene.traverse(n=>{n.frustumCulled=false;if(n.isMesh)for(const k of['map','normalMap'])if(n.material[k])n.material[k].anisotropy=8});
const m=new T.AnimationMixer(g.scene),a=g.animations.find(x=>x.name=='idle');if(a)m.clipAction(a).play();m.update(.4);B.rotation.y=giro;C.position.set(0,1.15,6);C.lookAt(0,.62,0);C.updateMatrixWorld();R.render(S,C);
// enquadra pelo que foi pintado: zoom da câmera
const c=document.createElement('canvas');c.width=c.height=256;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(R.domElement,0,0,256,256);const p=x.getImageData(0,0,256,256).data;let q=[256,256,0,0];for(let j=0;j<256;j++)for(let i=0;i<256;i++)if(p[(j*256+i)*4+3]>24){q[0]=Math.min(q[0],i);q[1]=Math.min(q[1],j);q[2]=Math.max(q[2],i+1);q[3]=Math.max(q[3],j+1)}
const l=Math.max(q[2]-q[0],q[3]-q[1])*1.07,cx=(q[0]+q[2])/2,cy=(q[1]+q[3])/2;C.setViewOffset(256,256,cx-l/2,cy-l/2,l,l);C.updateProjectionMatrix();R.render(S,C);const u=R.domElement.toDataURL();C.clearViewOffset();return u}"""
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--no-proxy-server']);g=b.new_context(viewport=dict(width=400,height=300),service_workers='block').new_page();g.on('pageerror',lambda e:print('ERRO',e))
    g.add_init_script("localStorage.setItem('coroa_q3d','0');localStorage.setItem('coroa_ab','1')");g.goto('http://127.0.0.1:8301/');g.wait_for_timeout(3000)
    for i in ids:
        u=g.evaluate(JS,[i,G.get(str(i),-.85)]);open(f'ret/{i:03d}.png','wb').write(base64.b64decode(u.split(',')[1]));print(i,flush=True)
print('FIM')
