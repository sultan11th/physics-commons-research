# usage: phase_test.py n Omega matrices seed. Jmax=1. Tests whether the phase is independent of the second factor,
# with kappa as given and with kappa -> f kappa (f = local density factor). One energy and one channel vector per matrix block,
# errors from 20 independent batches.
import os,sys
for k in("OMP_NUM_THREADS","OPENBLAS_NUM_THREADS","MKL_NUM_THREADS"):os.environ[k]="1"
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from scipy.stats import rankdata
from sim import sample,law
n,Om,R,seed=int(sys.argv[1]),float(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);rng=np.random.default_rng([seed,n]);k0=law.KAP
K=[];T=[];B=[];w=0
for r in range(R):
    e,v=np.linalg.eigh(sample(rng,1,n,Om));w+=(v[:n,np.abs(e)<3]**2).sum()
    s2=(rng.standard_normal((8,n))*np.sqrt(2*k0/np.pi)@v[:n])**2
    for E in(-1.5,0,1.5):
        k=.5*(s2/(e-E)).sum(1);K.append(k);T.append(.5*(s2/(e-E)**2).sum(1)/(1+k*k)/np.pi);B.append(np.full(8,r*20//R))
K,T,B=map(np.concatenate,(K,T,B));f=w/R/6
def test(kap):
    th=np.arctan(K/kap);y=T*(np.cos(th)**2+kap**2*np.sin(th)**2)
    c=[np.corrcoef(rankdata(np.abs(th[B==b])),rankdata(y[B==b]))[0,1] for b in range(20)]
    u=np.sort(th)/np.pi+.5;return np.mean(c),np.std(c,ddof=1)/20**.5,np.abs(u-(np.arange(len(u))+.5)/len(u)).max()
a,b=test(k0),test(f*k0)
print(f"n={n} Omega={Om} f={f:.4f} raw corr={a[0]:+.4f} se={a[1]:.4f} KS={a[2]:.4f} | f-corrected corr={b[0]:+.4f} se={b[1]:.4f} KS={b[2]:.4f}")
