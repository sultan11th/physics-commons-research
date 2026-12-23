# builds cert_instability.json from a grid eigenvector. usage: python3 -I src/make_trial.py src cert_instability.json
import sys,json,numpy as np; sys.path.insert(0,sys.argv[1]); from explore import *
m,ms,W,nh=.0744,'93/1250',12,24; v,x,u,H,_=oneplus(m,W,.125,20,1500); print("grid ratio",v)
H=H/H.max()/np.sqrt(1-u*u); th=np.arccos(u); na,nb=6,9; out=[]
B=np.cos(np.arange(nb)[:,None]*th[None])
for i in range(nh):
    a,b=i*W/nh,(i+1)*W/nh; j=(x>=a-.13)&(x<=b+.13); X=np.polynomial.chebyshev.chebvander((x[j]-(a+b)/2)/((b-a)/2),na-1); M=np.einsum('pa,bq->pqab',X,B).reshape(-1,na*nb); w=np.sqrt(np.repeat(1.,j.sum()*20))
    c=np.linalg.lstsq(M,H[j].ravel(),rcond=1e-9)[0]; out.append([[float('%.6g'%y) for y in r] for r in c.reshape(na,nb)])
json.dump(dict(m=ms,W=W,nh=nh,ng=6,kappa=.25,mt=8,mx=2,h=out),open(sys.argv[2],'w'))
