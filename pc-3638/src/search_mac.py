# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
import sys,time,pickle
try: from gmpy2 import mpq as Q
except ImportError: from fractions import Fraction as Q
VAR,P=pickle.load(open('runs/resh.pkl','rb')); mode=sys.argv[1]; T0=time.time()
ix={v:i for i,v in enumerate(VAR)}; COR=set(range(14,19))
# normalise z=1; mode 'rs': s=r ; mode 'br': bracket adjoined
def norm(p,sub):
    r={}
    for m,c in p.items():
        m=tuple(sorted(sub.get(i,i) for i in m if i!=ix['z'])); r[m]=r.get(m,0)+Q(c)
        if not r[m]: del r[m]
    return r
sub={ix['s']:ix['r']} if mode=='rs' else {}
rows=[norm(p,sub) for p in P]
hv=[i for i in range(14) if i!=ix['z'] and i not in sub]
wt=lambda m:sum(2 if i in COR else 1 for i in m)
key=lambda m:(-wt(m),m)
def mulv(p,i): return {tuple(sorted(m+(i,))):c for m,c in p.items()}
if mode=='br':
    r,s,t,u,v=[ix[c] for c in 'rstuv']; S=lambda *a:tuple(sorted(a))
    b={S(r,t):Q(2),S(s,t):Q(-2),S(s,u):Q(-1),S(v,v):Q(-1),():Q(1)}; rows+=[b]+[mulv(b,i) for i in hv]
piv={}
def red(d):
    d=dict(d)
    while d:
        m=min(d,key=key)
        q=piv.get(m)
        if q is None: return m,d
        f=d[m]
        for k,c in q.items():
            x=d.get(k,0)-f*c
            if x: d[k]=x
            else: d.pop(k,None)
    return None,None
def add(rows):
    n=0
    for d in sorted(rows,key=len):
        m,d=red(d)
        if d: f=d[m]; piv[m]={k:c/f for k,c in d.items()}; n+=1
    return n
print(mode,'start',add(rows),flush=True); done=set()
for rd in range(3):
    # reduce fully rows of small weight to get low degree leading ones
    new=[]
    for m,p in list(piv.items()):
        w=max(wt(k) for k in p)
        if w<4 and (m,'h') not in done: done.add((m,'h')); new+=[mulv(p,i) for i in hv]
        if w<=2 and (m,'c') not in done: done.add((m,'c')); new+=[mulv(p,i) for i in COR]
    n=add(new); print('round',rd,'new',len(new),'rank',len(piv),'one' if () in piv and len(piv[()])==1 else '','%.1fs'%(time.time()-T0),'h',max(len(str(c)) for p in list(piv.values())[-50:] for c in p.values()),flush=True)
    if () in piv: break
