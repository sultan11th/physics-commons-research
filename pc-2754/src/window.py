# window dependence of T at Jmax=1, Omega=0.3: levels with |E|<2 against |E|<4
import sys;sys.path.insert(0,__import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import sim,numpy as np
from multiprocessing import Pool
def go(a):
    n,seed,R=a;rng=np.random.default_rng([9,n,seed]);o=[[],[]]
    for _ in range(R):
        e,v=np.linalg.eigh(sim.sample(rng,1,n,.3));p=(v[:n]**2).sum(0)
        for k,w in enumerate((2,4)):o[k].append(p[np.abs(e)<w])
    o=[np.concatenate(x) for x in o];return [4*(x**-.5).mean()*(4*x.mean())**.5 for x in o]
if __name__=="__main__":
    with Pool(30) as P:
        for n,R in((20,3000),(40,1500),(80,500)):
            z=np.array(P.map(go,[(n,s,R) for s in range(30)]));d=z[:,1]/z[:,0]-1
            print(n,"T |e|<2, |e|<4:",z.mean(0).round(3),"rel diff",round(d.mean(),5),"+-",round(d.std(ddof=1)/30**.5,5))
