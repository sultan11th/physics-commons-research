# out/verify.py stage 1 and stage 2 on boxes around true shapes: never excluded, y kept, bound >= true trace, never proved when lambda>=1
import os, sys
import numpy as np
here=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[here, os.path.join(here,'..')]
seed=int(sys.argv[1]); sys.argv=[sys.argv[0],'1']
from chk1 import shape, tr_G
import verify as V
rng=np.random.default_rng(seed); rows=[]; tries=0
while len(rows)<6000 and tries<60000:
    tries+=1
    e,x,z=rng.random(3); s=rng.choice([2.,4.,rng.uniform(2,21),rng.uniform(20.5,22)])
    if rng.random()<.25: e*=10**rng.uniform(-6,0)
    if rng.random()<.2: z*=10**rng.uniform(-4,0)
    if e<1e-5: continue
    h=shape(e,x,z,s)
    if h:
        ev,_=tr_G(e,s,*h[1:]); rows.append((e,x,h[0],z,s,ev.sum(),ev[1]))
R=np.array(rows).T; n=R.shape[1]; print("shapes",n,"lambda>=1:",int((R[6]>=1).sum()))
for w in (1e-9,1e-5,1e-3,1e-2,.05,.2):
    b=[]
    for k,cap in ((0,1),(1,1),(3,1),(2,1),(4,99)):
        lo=np.maximum(2 if k==4 else 0,R[k]-w*rng.random(n)*(1 if rng.random()<.5 else 0+(rng.random(n)<.7))); b+=[lo,np.minimum(cap,np.maximum(lo+w,R[k]))]
    b=np.array(b); b[6]=0; b[7]=1
    dead,good,c,rough=V.stage1(b)
    tol=1e-7
    lost=((c[6]>R[2]+tol)|(c[7]<R[2]-tol)).sum()
    print("w",w,"S1 excluded",int(dead.sum()),"y lost",int(lost),"proved %.3f"%good.mean(),"wrong",int((good&(R[5]>=1)).sum()),"min(rough-true) %.1e"%np.nanmin((rough-R[5])))
    c[6]=np.minimum(c[6],R[2]-1e-7);c[7]=np.maximum(c[7],R[2]+1e-7)
    k=(c[0]>.02)&(c[4]>0)
    d,g,y1,y2,pen,ok=V.stage2(c[:,k]); r=R[:,k]
    print("      S2 usable %.3f"%ok.mean(),"excluded",int(d.sum()),"y lost",int(((y1>r[2]+tol)|(y2<r[2]-tol)).sum()),"proved %.3f"%g.mean(),"wrong",int((g&(r[6]>=1)).sum()))
