# Rode antes de cada envio: python3 publicar.py 2026.12.26-1
import sys,json,hashlib,pathlib
r=pathlib.Path(__file__).parent
fs=sorted(f for d in('modelos','lib','icones') for f in(r/d).rglob('*') if f.is_file() and f.suffix!='.txt')+[r/'manifest.webmanifest']
j=dict(versao=sys.argv[1],arquivos={f.relative_to(r).as_posix():hashlib.sha256(f.read_bytes()).hexdigest()[:12] for f in fs})
(r/'arquivos.json').write_text(json.dumps(j,indent=1)+'\n');print(j['versao'],len(fs),'arquivos')
