"""Random search for good design constants of device.py. Args: path of src, seed. Not used by the proof."""
import sys;sys.path.insert(0,sys.argv[1]);import numpy as np
from device import *
from multiprocessing import Pool
def ev(a):
    N,kw=a
    S=Dev(N,**kw);r=S.rng;good=r[0][0]>S.b1+.02 and r[0][1]<r[1][0]-.01 and r[1][1]<r[2][0]-.01 and r[2][1]<S.b2 and S.ok1 and S.ok2
    if not good: return 1e9,None
    b=S.bounds();f=S.V/4/S.s
    return b*S.n**(4/3),(S.n,S.nc,S.maxshare,b,[float('%.1e'%(f*v)) for v in S.lb+S.la],np.round(r,2).tolist())
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[2]));N=300
    def mk(): 
        a=-2.1+rng.uniform(.1,1.2);l=rng.uniform(.1,1);g=rng.uniform(1,5)
        return dict(c1=(rng.uniform(.1,1.5),.05),c2=(rng.uniform(.5,5),.02),Gam=10**rng.uniform(1.2,2.7),cd=10**rng.uniform(-1.7,.3),zones=((a,a+l),(a+l+g,a+l+g+rng.uniform(.1,1))),c3=rng.uniform(.3,1.5))
    def pert(k):
        q=lambda v:v*np.exp(.12*rng.normal());(a,b),(c,d)=k['zones'];t=lambda:.08*rng.normal()
        a+=t();b+=t();c+=2*t();d+=2*t();b=max(b,a+.05);d=max(d,c+.05)
        return dict(c1=(q(k['c1'][0]),.05),c2=(q(k['c2'][0]),.02),Gam=q(k['Gam']),cd=q(k['cd']),zones=((a,b),(c,d)),c3=q(k['c3']))
    with Pool(16) as p:
        pop=[mk() for _ in range(320)]
        res=sorted(zip(p.map(ev,[(N,k) for k in pop]),pop),key=lambda t:t[0][0])[:12]
        for it in range(28):
            new=[pert(res[rng.integers(len(res))][1]) for _ in range(128)]
            res=sorted(res+list(zip(p.map(ev,[(N,k) for k in new]),new)),key=lambda t:t[0][0])[:12]
        for r in res[:1]: print(r[0][0],r[1],r[0][1])
