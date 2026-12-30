# inclusion test of stage 2: random points in random boxes, value and gradient at the point must lie in the enclosure over the box
import os,sys,numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[os.path.join(here,'..')]
import verify as V
rng=np.random.default_rng(int(sys.argv[1])); N=20000; tot=bad=0
for w in (1e-6,1e-3,1e-2,.05):
    lo=np.array([rng.uniform(.03,.95,N),rng.uniform(0,.9,N),rng.uniform(0,.9,N),rng.uniform(.01,.9,N),rng.uniform(2,20.7,N)]); hi=lo+w*rng.random((5,N)); hi[:4]=np.minimum(hi[:4],1)
    I=np.zeros((5,5,N)); 
    for i in range(5): I[i,i]=1
    ok,F,P,zc=V.model([V.J(lo[i],hi[i],I[i],I[i]) for i in range(5)]); D,T=V.finish(P,zc)
    for _ in range(4):
        p=np.clip(lo+(hi-lo)*np.where(rng.random((5,N))<.3,rng.integers(0,2,(5,N)),rng.random((5,N))),lo,hi)
        o,f,q,_=V.model([V.J(p[i],p[i],I[i],I[i]) for i in range(5)]); d,t=V.finish(q,zc); k=ok&o
        for g,h in((F,f),(D,d),(T,t)):
            # the point enclosure must meet the box enclosure up to its own width
            e=((h.h<g.l)|(h.l>g.h))[k].sum()+((h.b<g.a)|(h.a>g.b))[:,k].sum(); bad+=int(e); tot+=6*int(k.sum())
    print("w",w,"usable %.3f"%ok.mean())
print("inclusions",tot,"violations",bad)
