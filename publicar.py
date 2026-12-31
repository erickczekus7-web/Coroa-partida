# Rode antes de cada envio: python3 publicar.py 2026.12.26-1
# armazem.json (opcional): {"url":"https://.../","pasta":"../coroa-modelos"} = os modelos moram em outra hospedagem e a pasta local deles é essa
import sys,json,hashlib,pathlib
r=pathlib.Path(__file__).parent;a=json.loads((r/'armazem.json').read_text()) if (r/'armazem.json').exists() else {}
m=(r/a['pasta']) if a.get('pasta') else r
L=[(q,f) for q,d in((m,'modelos'),(r,'lib'),(r,'icones')) for f in sorted((q/d).rglob('*')) if f.is_file() and f.suffix!='.txt']+[(r,r/'manifest.webmanifest')]
if a.get('url') and not a['url'].endswith('/'):sys.exit('a url do armazém precisa terminar com /')
j=dict(versao=sys.argv[1],armazem=a.get('url',''),arquivos={f.relative_to(q).as_posix():hashlib.sha256(f.read_bytes()).hexdigest()[:12] for q,f in L},kb={f.relative_to(q).as_posix():max(1,round(f.stat().st_size/1024)) for q,f in L})
(r/'arquivos.json').write_text(json.dumps(j,indent=1)+'\n');print(j['versao'],len(L),'arquivos',round(sum(f.stat().st_size for _,f in L)/1e6),'MB',j['armazem'])
