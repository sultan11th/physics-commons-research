"""exact sparse elimination (Markowitz style): Lambda coordinates on free monomials"""
import sys;sys.path.insert(0,sys.argv[1]);from ex1 import *
import collections
for lo in (1,0):
    t=time.time();q=pickle.load(open('q%d.pkl'%lo,'rb'));cm=q['cm'];n=len(cm)
    cx=[(sum(deg(k)),sum(1 for e in k[2] if e)) for k in cm]
    act=[{j:Fr(c) for j,c in rw} for rw in q['rows']];col=collections.defaultdict(set)
    for i,r in enumerate(act):
        for j in r: col[j].add(i)
    alive=set(range(len(act)));pivrow={}
    while alive:
        i=min(alive,key=lambda i:(len(act[i]) if act[i] else 0,i));r=act[i];alive.discard(i)
        if not r: continue
        # pivot: few occurrences, large complexity
        j=min(r,key=lambda j:(sum(1 for k in col[j] if k in alive),(-cx[j][0],-cx[j][1]),j));pv=r[j];r={k:c/pv for k,c in r.items()};pivrow[j]=r
        for k in r: col[k].discard(i)
        for k in list(col[j]):
            if k in alive:
                a=act[k];f=a[j]
                for m,c in r.items():
                    x=a.get(m,0)-f*c
                    if x: a[m]=x;col[m].add(k)
                    else: a.pop(m,None);col[m].discard(k)
    # back substitution
    L=[None]*n;sys.setrecursionlimit(10000)
    def get(j):
        if L[j] is None:
            if j not in pivrow: L[j]={j:Fr(1)}
            else:
                v={}
                for k,c in pivrow[j].items():
                    if k!=j:
                        for f,x in get(k).items(): v[f]=v.get(f,0)-c*x
                L[j]={f:x for f,x in v.items() if x}
        return L[j]
    for j in range(n): get(j)
    vals=[x for l in L for x in l.values()];bad=0
    for rw in q['rows']:
        v={}
        for j,c in rw:
            for f,x in L[j].items(): v[f]=v.get(f,0)+c*x
        bad+=any(v.values())
    print('lo',lo,'rank',len(pivrow),'free',n-len(pivrow),'nnz',len(vals),'max num',max(abs(x.numerator) for x in vals),'max den',max(x.denominator for x in vals),'lcm',math.lcm(*[x.denominator for x in vals]),'violations',bad,'%.0fs'%(time.time()-t),flush=True)
    pickle.dump(dict(cm=cm,L=L,free=[j for j in range(n) if j not in pivrow],rank=len(pivrow)),open('L%d.pkl'%lo,'wb'))
