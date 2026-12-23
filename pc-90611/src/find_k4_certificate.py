import sys,itertools,json,time
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import coo_matrix
n=7;half=.5
P={e:half for e in itertools.combinations(range(4),2)};P.update({(1,4):half,(2,5):half,(3,6):half})
B=(4,5,6);nv=[0];E=[];U=[];nodes=[]
def new():nv[0]+=1;return nv[0]-1
pr=lambda i,j:P.get((min(i,j),max(i,j)),0)
def node(S,T,R,m,g,par):
    me_id=len(nodes);rec={'S':sorted(S),'m':m,'g':dict(g),'opts':[]};nodes.append(rec)
    reach=set(S);ch=True
    while ch:
        ch=False
        for v in range(n):
            if v not in reach and any(pr(u,v)>0 and not(u in S and u in T.get(v,())) for u in reach): reach.add(v);ch=True
    for b in g:
        if b not in reach:E.append(([(g[b],1)],0))
    live=[b for b in g if b in reach]
    if not live:return me_id
    ms=[];pa={b:[] for b in live}
    for v in range(n):
        if v in S:continue
        q=1
        for u in S:
            if u not in T.get(v,()):q*=1-pr(u,v)
        q=1-q
        if q<=0:continue
        m2=new();ms.append((m2,1));g1={b:new() for b in live};g0={b:new() for b in live}
        for b in live:
            pa[b]+=[(g1[b],q),(g0[b],1-q)];U.append(([(g0[b],1),(g1[b],-1)],0))
        T0=dict(T);T0[v]=frozenset(S);T1={w:c for w,c in T.items() if w!=v}
        c0=node(S,T0,R,m2,g0,me_id)
        if v in B:
            t=[(g1[b],1) for b in live]+[(m2,-1)];(U if R else E).append((t,0))
            c1=node(S|{v},T1,True,m2,{b:g1[b] for b in live if b!=v},me_id)
        else:c1=node(S|{v},T1,R,m2,g1,me_id)
        rec['opts'].append((v,m2,g1,g0,c1,c0))
    E.append((ms+[(m,-1)],0))
    for b in live:E.append((pa[b]+[(g[b],-1)],0))
    return me_id
m=new();g={b:new() for b in B};E.append(([(m,1)],1));node(frozenset([0]),{},False,m,g,None)
def mat(rows):
    r=[];c=[];d=[]
    for i,(l,_) in enumerate(rows):
        for a,x in l:r.append(i);c.append(a);d.append(x)
    return coo_matrix((d,(r,c)),shape=(len(rows),nv[0])).tocsr(),[h for _,h in rows]
A,b=mat(E);V,u=mat(U);print(nv[0],len(E),len(U),flush=True)
for seed in range(4):
    rng=np.random.default_rng(seed);c=np.zeros(nv[0])
    for k in range(4):c[k]=rng.integers(-3,4)
    t=time.time();r=linprog(c,A_ub=V,b_ub=u,A_eq=A,b_eq=b,method='highs-ds')
    x=r.x;ok=None
    for D in (64,1024,10**4,10**6):
        y=[F(float(z)).limit_denominator(D) for z in x]
        bad=sum(1 for l,h in E if sum(F(w)*y[a] for a,w in l)!=h)+sum(1 for l,h in U if sum(F(w)*y[a] for a,w in l)>h)+sum(z<0 for z in y)
        if bad==0:ok=D;break
    used=sum(1 for z in nodes if x[z['m']]>1e-12)
    print(seed,r.status,round(time.time()-t,1),'exact denominators',ok,'bad',bad,'nodes used',used,'root',[str(y[k]) for k in range(1,4)],flush=True)
    if ok:
        def dump(i):
            z=nodes[i];o=[]
            for v,m2,g1,g0,c1,c0 in z['opts']:
                if y[m2]>0:o.append([v,str(y[m2]),{str(k):str(y[a]) for k,a in g1.items()},{str(k):str(y[a]) for k,a in g0.items()},dump(c1),dump(c0)])
            return o
        json.dump({'root':{str(k):str(y[a]) for k,a in g.items()},'tree':dump(0)},open(sys.argv[1],'w'),separators=(',',':'));break
