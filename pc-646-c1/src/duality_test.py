"""exact test of S1/S2: planar ratio = dual multi-point function, |F_L|,|F_R| odd"""
import numpy as np, math
rng=np.random.default_rng(5)
def test(cells,u,q):
    S=sorted(cells); ix={p:i for i,p in enumerate(S)}; J={}
    for p in S:
        for d in ((1,0),(-1,0),(0,1),(0,-1)): J.setdefault(frozenset((p,(p[0]+d[0],p[1]+d[1]))),rng.uniform(.2,.9))
    eta=lambda p:-1.0 if u[0]*p[0]+u[1]*p[1]<q else 1.0
    def Z(f):
        n=len(S); s=np.arange(1<<n); e=np.zeros(1<<n); sp=[1.0-2*(s>>i&1) for i in range(n)]
        for b,k in J.items():
            a,c=sorted(b); e+=k*(sp[ix[a]] if a in ix else f(a))*(sp[ix[c]] if c in ix else f(c))
        return np.exp(e).sum()
    R=Z(eta)/Z(lambda p:1.0)
    dual={}; deg={}
    for b,k in J.items():
        (x,y),(x2,y2)=sorted(b)           # dual vertex (i,j) = plaquette with lower left corner (i,j)
        f,g=((x,y),(x,y-1)) if x2>x else ((x,y),(x-1,y))
        dual[f,g]=-.5*math.log(math.tanh(k))
        if eta((x,y))!=eta((x2,y2)): deg[f]=deg.get(f,0)+1; deg[g]=deg.get(g,0)+1
    F=[f for f,d in deg.items() if d%2]; V=sorted({f for e in dual for f in e}); iv={v:i for i,v in enumerate(V)}
    n=len(V); s=np.arange(1<<n); e=np.zeros(1<<n); sp=[1.0-2*(s>>i&1) for i in range(n)]
    for (f,g),k in dual.items(): e+=k*sp[iv[f]]*sp[iv[g]]
    w=np.exp(e); pr=np.ones(1<<n)
    for f in F: pr=pr*sp[iv[f]]
    return R,(w*pr).sum()/w.sum(),F
for cells,u,q in (({(i,j) for i in range(3) for j in range(3)},(0,1),1),({(i,j) for i in range(3) for j in range(3)},(1,2),3.5),({(i,j) for i in range(4) for j in range(2)},(1,3),2.5),({(0,0),(1,0),(1,1),(2,1),(2,2)},(1,1),2)):
    r,d,F=test(cells,u,q); print(round(r,12),round(d,12),abs(r-d)<1e-12,F)
