import sys; sys.path.insert(0,sys.argv[1])
import numpy as np; from core import *
from scipy.optimize import minimize
n=int(sys.argv[2]); kap=[float(v) for v in sys.argv[3].split(',')]; delta=float(sys.argv[4])
L=Loop(1/32,.25,.25,delta,su=.012,st=.08,NU=64,NT=256)
G=profile(L,np.zeros((64,3)),128); print('res',L.res.max(),'mean',np.abs(G.mean(1)).max(),'curv',L.curv,'serr',L.smooth_err)
Bf=primitive(fser(L.bt)); 
S=1.0
print('cont',np.abs(np.diff(G,axis=1)).max())
for i in [int(v) for v in sys.argv[5].split(',')]:
  Af=primitive(fser(G[i])); d=L.d[i]
  al=lambda p:feval(Af,np.atleast_1d(p)); bh=lambda q:feval(Bf,n*np.atleast_1d(q))/n
  p=np.arange(64)/64; q=np.arange(32)/32/n; NX=16*n; xs=(np.arange(NX)-NX//2)/NX; ys=np.arange(16)/16/n
  aP=al(p); PA=np.stack([al(p+x)-aP for x in xs]); bQ=bh(q); QB=np.stack([bh(q+y)-bQ for y in ys])
  res={}
  for K in kap:
    best=[]
    for a,x in enumerate(xs):
      for b,y in enumerate(ys):
        sg=x-y+np.arange(-n,2*n+1)/n; sg=sg[(sg>-1e-12)&(sg<=S)]
        for s in sg:
          r=abs(x)+s
          if r<1e-9: continue
          V=PA[a]+K*s*d
          # quick reject
          D=((V[:,None]-QB[b][None])**2).sum(-1); j=D.argmin(); best.append((np.sqrt(D.flat[j])/r,x,s,p[j//32],q[j%32]))
    best.sort(); cand=best[:12]+[best[t] for t in range(12,200,16)]
    def f(v):
      x,s,pp,qq=v; s=abs(s); r=abs(x-np.round(x))+s+1e-300
      return np.linalg.norm(al(pp+x)-al(pp)-bh(qq+x-s)+bh(qq)+K*s*d)/r
    m=min((minimize(f,c[1:],method='Nelder-Mead',options=dict(xatol=1e-7,fatol=1e-9,maxiter=400)) for c in cand),key=lambda r:r.fun)
    res[K]=(round(best[0][0],4),round(float(m.fun),5),np.round(m.x,3).tolist())
  print(i,' '.join('%.2f:%.4f/%.5f x=%.2f s=%.2f'%(k,v[0],v[1],v[2][0],v[2][1]) for k,v in res.items()),flush=True)
