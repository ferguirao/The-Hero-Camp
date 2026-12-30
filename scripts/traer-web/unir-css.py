# Une los CSS de las páginas en uno solo, sin reglas repetidas y respetando el orden en que la web las aplica.
import re,sys,glob,os
O=sys.argv[1];ORD=sys.argv[2].split(',')
def bloques(s):
    r=[];i=0
    while i<len(s):
        while i<len(s) and s[i].isspace(): i+=1
        if i>=len(s): break
        j=s.index('{',i);n=1;k=j+1;q=None
        while n:
            c=s[k]
            if q: q=None if c==q else q
            elif c in '"\'': q=c
            elif c=='{': n+=1
            elif c=='}': n-=1
            k+=1
        r.append((s[i:j].strip(),s[j+1:k-1].strip()));i=k
    return r
def planas(s):
    for a,b in bloques(s):
        if a.startswith(('@media','@supports')):
            for x,y in bloques(b): yield (a,x,y)
        else: yield ('',a,b)
listas=[list(planas(open(f'{O}/{n}.css').read())) for n in ORD]
# Fusión estable: cada hoja aporta las reglas que faltan justo detrás de la última que ya estaba.
from collections import defaultdict
res=list(listas[0])
for L in listas[1:]:
    pos=0;idx=defaultdict(list)
    for i,r in enumerate(res): idx[r].append(i)
    ins=defaultdict(list)
    for r in L:
        c=[i for i in idx[r] if i>=pos]
        if c: pos=c[0]+1
        else: ins[pos].append(r)
    nuevo=[]
    for i in range(len(res)+1):
        nuevo+=ins[i]
        if i<len(res): nuevo.append(res[i])
    res=nuevo
out=[];abre=''
for m,a,b in res:
    if m!=abre:
        if abre: out.append('}')
        if m: out.append(m+' {')
        abre=m
    out.append(f'{a} {{ {b} }}')
if abre: out.append('}')
open(f'{O}/web.css','w').write('\n'.join(out)+'\n');print(len(res),'reglas',os.path.getsize(f'{O}/web.css'),'bytes')
