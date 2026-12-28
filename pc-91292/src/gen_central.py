# Fit the Gaussian mixtures for the central range by weighted least squares (floating point search, not part of the proof).
# usage: gen_central.py OUT.json lo hi ncell spacing jlo jhi D
import numpy as np, sys, json
from math import comb
out,lo,hi,nc,d,jl,jh,D=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),int(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]),float(sys.argv[7]),int(sys.argv[8])
J=np.arange(int(round(jl/d)),int(round(jh/d))+1); b=np.exp(2*d*J)
x=np.linspace(-28,28,2241); v=np.exp(2*x); W=2*np.cosh(x)
def lag(n,y):
    a=np.ones_like(y); bb=1-y
    if n==0: return a
    for k in range(1,n): a,bb=bb,((2*k+1-y)*bb-k*a)/(k+1)
    return bb
cells=[]
for i in range(nc):
    w=(hi-lo)/nc/2; tc=lo+(2*i+1)*w
    B=b+4*tc; y=np.outer(v,1/B); e=np.exp(-np.minimum(y,700))*(y<700)
    y=np.minimum(y,700)
    H=[b/B*e*(-1)**n*lag(n,y)*(4*w/B)**n for n in range(D+1)]
    inv=np.exp(-np.outer(1/v,1/b))
    M=np.c_[H[0]-inv,np.ones(len(x))]/W[:,None]
    U,S,Vt=np.linalg.svd(M,full_matrices=False); k=S>1e-11*S[0]
    c=[];vv=[]
    for n in range(D+1):
        rhs=(x**2 if n==0 else 0*x)-sum((H[n-p]@c[p] for p in range(n)),0*x)
        s=Vt[k].T@((U[:,k].T@(rhs/W))/S[k]); c.append(s[:-1]); vv.append(s[-1])
    c=np.array(c)
    cells.append(dict(tc=tc,w=w,v=[float(q) for q in vv],c=[[float('%.17g'%q) for q in r] for r in c]))
    print(i,tc,'v',vv[0],'v2/w2*2',2*vv[2]/w**2,'sum|c|',[float('%.3g'%abs(r).sum()) for r in c],flush=True)
json.dump(dict(b=[float(q) for q in b],cells=cells),open(out,'w'))
