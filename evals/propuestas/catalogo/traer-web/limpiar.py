import os,sys,re,glob,shutil
from PIL import Image
O=sys.argv[1];F=sys.argv[2];os.makedirs(O+'/img',exist_ok=True)
ren={}
for f in sorted(os.listdir(O+'/orig')):
    p=O+'/orig/'+f
    if f.endswith('.svg'): shutil.copy(p,O+'/img/'+f);continue
    m=Image.open(p);alfa=m.mode in('RGBA','LA','P') and 'transparency' in m.info or m.mode=='RGBA' and m.getextrema()[3][0]<255
    m.thumbnail((1000,1000));n=os.path.splitext(f)[0]+'.webp';m.convert('RGBA' if alfa else 'RGB').save(O+'/img/'+n,quality=72,method=6);ren[f]=n
for h in glob.glob(O+'/*.html')+glob.glob(O+'/*.css'):
    s=open(h).read()
    for a,b in ren.items(): s=s.replace('img/'+a,'img/'+b)
    open(h,'w').write(s)
os.makedirs(O+'/fuentes',exist_ok=True)
c=''
for w in(400,500,600,700,900): shutil.copy(f'{F}/dm-sans-{w}.woff2',O+'/fuentes/');c+=f'@font-face {{ font-family: "DM Sans"; src: url("fuentes/dm-sans-{w}.woff2") format("woff2"); font-weight: {w}; font-display: swap }}\n'
shutil.copy(f'{F}/permanent-marker-400.woff2',O+'/fuentes/');c+='@font-face { font-family: "Permanent Marker"; src: url("fuentes/permanent-marker-400.woff2") format("woff2"); font-weight: 400; font-display: swap }\n'
open(O+'/fuentes.css','w').write(c);shutil.rmtree(O+'/orig')

# La marca manda sobre la web: colores a los tokens y ningún texto girado.
TK=open(F+'/../../tokens/tokens.css').read()
PAL={n:tuple(int(h[i:i+2],16) for i in(0,2,4)) for n,h in re.findall(r'--thc-([a-z-]+): *#([0-9A-Fa-f]{6})',TK)}
def token(c):
    n=min(PAL,key=lambda k:sum((a-b)**2 for a,b in zip(PAL[k],c)));return f'var(--thc-{n})'
def hexa(m):
    h=m[1]
    if len(h)==3: h=''.join(x*2 for x in h)
    return token(tuple(int(h[i:i+2],16) for i in(0,2,4))) if len(h)==6 else m[0]
def gira(m): return m[0] if abs(float(m[1])) in(30,45,90,135,180,270,360) else 'rotate(0deg)'
for h in glob.glob(O+'/*.css'):
    if h.endswith('fuentes.css'): continue
    s=open(h).read();s='\n'.join(l if 'data:image' in l else re.sub(r'#([0-9a-fA-F]{6}|[0-9a-fA-F]{3})(?![0-9a-zA-Z])',hexa,re.sub(r'rgb\((\d+), (\d+), (\d+)\)',lambda m:token(tuple(map(int,m.groups()))),l)) for l in s.split('\n'))
    s=re.sub(r'(?<![\w-])rotate\((-?[\d.]+)deg\)',gira,s);open(h,'w').write(s)
open(O+'/fuentes.css','a').write('\n:root {\n'+''.join(f'  --thc-{n}: #{"%02X%02X%02X"%c};\n' for n,c in PAL.items())+'}\n')

# Imágenes que no se copian (cartel con nombres e ilustraciones de terceros): foto del banco en su lugar.
BANCO=sys.argv[3]
for viejo,foto in {'DdBqshssY3vSc4eadR6vplIeN0':'siluetas-ante-pizarra','PTqYrAGV1InsUHf1AL5pDLLdkQ4':'taller-en-una-sala-con-pizarra','UpmBfFSpL7ZMXQ5AGvpGH4Evg':'publico-de-espaldas-en-sala','que-es-un-product-manager-portada':'equipo-revisando-notas-en-estudio','que-es-un-product-manager-post-the-hero-camp-product-manager':'taller-en-una-sala-con-pizarra','que-es-un-product-manager-equipos-de-producto-vs-funcionalidades':'equipo-en-mesa-de-trabajo'}.items():
    m=Image.open(f'{BANCO}/{foto}.jpg').convert('RGB');m.thumbnail((1000,1000));m.save(f'{O}/img/{viejo}.webp',quality=72)
open(O+'/fuentes.css','a').write('html, body { overflow-x: clip }\n')
# Si queda algo sensible, no se entrega.
LOCAL=os.path.join(os.path.dirname(os.path.abspath(__file__)),'limpieza.local.json')
import json
NOMBRES=[re.compile(a) for a,b in json.load(open(LOCAL)) if b in('Nombre Apellido','Cliente')]
MAL=re.compile(r'<script|<!--|https?://(?!www\.w3\.org)|mailto:|tel:|action=|PENDIENTE|(?<!hola)@(?!ejemplo|media|supports|keyframes|font-face)[\w-]+\.|\b[679]\d{2} ?\d{3} ?\d{3}\b|theherocamp\.com|key|token|calendly|gtm-|gtag',re.I)
fallos=[(h,m[0]) for h in glob.glob(O+'/*.html')+glob.glob(O+'/*.css') for m in MAL.finditer(open(h).read()) if m[0] not in('600 000 000',) and not m[0].startswith('@') and not (h.endswith('.css') and m[0]=='key')]
fallos+=[(h,m[0]) for h in glob.glob(O+'/*.html') for r in NOMBRES for m in r.finditer(open(h).read())]
print('LIMPIO' if not fallos else fallos);sys.exit(bool(fallos))
