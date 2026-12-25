# Floating-point search for explicit cells (Nelder-Mead over source positions and strengths). usage: python3 -I search_cells.py THIS_FOLDER
import sys,time;sys.path.insert(0,sys.argv[1])
from explore_cells import *
import warnings;warnings.filterwarnings('ignore')
from multiprocessing import Pool
T0=time.time()
def job(a):
    n,k,seed=a; rng=np.random.default_rng(seed+100*n+7*k)
    best=(1,None); 
    while time.time()-T0<45:
        r=np.sort(rng.uniform(.01,.3,k)) if k>2 else np.array([rng.uniform(.01,.03),rng.uniform(.1,.25)])
        al=rng.uniform(-1,1,k); al[0]=np.exp(rng.uniform(0,3)); al[-1]-=al.sum()-.15
        x=np.r_[np.log(np.diff(np.r_[0,r])),al,rng.uniform(-4,-1)]
        if obj(x,n)>=1: continue
        class Stop(Exception): pass
        def o(x):
            nonlocal best
            y=obj(x,n) if x[0]>np.log(.01) else 1
            if y<best[0]: best=(y,x.copy())
            if time.time()-T0>50: raise Stop
            return y
        try: minimize(o,x,method='Nelder-Mead',options=dict(maxfev=600,adaptive=True))
        except Stop: pass
    return n,k,best
if __name__=='__main__':
    J=[(n,k,s) for n in (4,5,6,8,12) for k in (2,3) for s in range(3)]
    with Pool(30) as p: R=p.map(job,J,chunksize=1)
    R.sort(key=lambda t:(t[0],t[1],t[2][0]))
    for n,k,b in R:
        if b[1] is None: print(n,k,None);continue
        P,a,c=params(n,b[1]); print(n,k,round(b[0],6),'r',np.round(P**(1/n),4),'na',np.round(a*n,4),'c',round(c,4))
