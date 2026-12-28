# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
import sys,time,pickle,json
from gmpy2 import mpq as Q
from fractions import Fraction
exec(open('work/mac.py').read().split("piv={}")[0].split("VAR,P=")[0].replace('try: from gmpy2 import mpq as Q','').replace('except ImportError: from fractions import Fraction as Q',''))
src=open('work/mac.py').read(); body="VAR,P="+src.split("VAR,P=")[1].split("piv={}")[0]; exec(body)
piv={}; info={}; order=[]
def red(d):
    d=dict(d); used=[]
    while d:
        m=min(d,key=key); q=piv.get(m)
        if q is None: return m,d,used
        f=d[m]; used.append(m)
        for k,c in q.items():
            x=d.get(k,0)-f*c
            if x: d[k]=x
            else: d.pop(k,None)
    return None,None,used
def add(rows):
    for sr,d in sorted(rows,key=lambda t:len(t[1])):
        m,d,us=red(d)
        if d: f=d[m]; piv[m]={k:c/f for k,c in d.items()}; info[m]=(sr,us); order.append(m)
        if () in piv: return
add([(('in',i),r) for i,r in enumerate(rows)]); done=set()
for rd in range(3):
    new=[]
    for m,p in list(piv.items()):
        w=max(wt(k) for k in p)
        if w<4 and (m,'h') not in done: done.add((m,'h')); new+=[((m,i),mulv(p,i)) for i in hv]
        if w<=2 and (m,'c') not in done: done.add((m,'c')); new+=[((m,i),mulv(p,i)) for i in COR]
    add(new)
    if () in piv: break
need=set(); st=[()]
while st:
    m=st.pop()
    if m in need: continue
    need.add(m); sr,us=info[m]; st+=us
    if sr[0]!='in': st.append(sr[0])
idx={m:i for i,m in enumerate([m for m in order if m in need])}
steps=[[info[m][0][1] if info[m][0][0]=='in' else [idx[info[m][0][0]],info[m][0][1]]] for m in idx]
print(mode,'rank at stop',len(piv),'needed',len(need),'terms',sum(len(piv[m]) for m in need),'inputs',sum(1 for m in need if info[m][0][0]=='in'),'%.0fs'%(time.time()-T0))
json.dump([[s[0] for s in steps],[list(m) for m in idx]],open('runs/zcert_%s.json'%mode,'w'))
# replay with Fractions
t=time.time(); pv={}; lst=[]
Pin=[{k:Fraction(int(c.numerator),int(c.denominator)) for k,c in r.items()} for r in rows]
for s,m in zip(steps,idx):
    s=s[0]; d=dict(Pin[s]) if isinstance(s,int) else mulv(lst[s[0]],s[1])
    while True:
        l=min(d,key=key)
        if l not in pv: break
        f=d[l]
        for k,c in pv[l].items():
            x=d.get(k,0)-f*c
            if x: d[k]=x
            else: d.pop(k,None)
    assert l==m; f=d[l]; d={k:c/f for k,c in d.items()}; pv[l]=d; lst.append(d)
print('replay',lst[-1],'%.0fs'%(time.time()-t))
