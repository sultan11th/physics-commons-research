# numerical enumeration of the fan K1+P4 in the hub gauge (random starts). Usage: python3 enumerate_fan_numerical.py OUT.pkl
import sys,os,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import numpy as np, itertools, lm, multiprocessing as mp
from collections import Counter
n=5; E=[(1,2),(2,3),(3,4)]+[(0,j) for j in range(1,5)]; subs,var=lm.setup(n,E); Ji=np.linalg.inv(np.array([[0,1],[-1,0.]]))
s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]; P=list(itertools.combinations(range(4),2))
def run(seed):
    rng=np.random.default_rng(seed); out=[]; t0=time.time()
    while time.time()-t0<25:
        x=(rng.normal(size=len(var))+1j*rng.normal(size=len(var)))*rng.choice([.4,.7,1.2]); mu=1.; F,Jm=lm.fj(x,n,subs,var); c=np.vdot(F,F).real
        for i in range(300):
            H=Jm.conj().T@Jm; y=x-np.linalg.solve(H+mu*np.eye(len(x)),Jm.conj().T@F); F2,J2=lm.fj(y,n,subs,var); c2=np.vdot(F2,F2).real
            if c2<c: x,F,Jm,c=y,F2,J2,c2; mu=max(mu/3,1e-13)
            else: mu*=4
            if c<1e-25 or mu>1e12: break
        if c>1e-20: out.append(None); continue
        sv=np.linalg.svd(Jm,compute_uv=0); dim=len(var)-(sv>1e-6*sv[0]).sum()-3*n
        A=np.zeros((10,10),complex)
        for (a,b),v in zip(var,x): A[a,b]=v;A[b,a]=-v
        q=lambda i,j:A[2*i:2*i+2,2*j:2*j+2]@Ji
        g=[q(0,j)/2**.5 for j in range(1,n)]
        V=np.array([[np.trace(g[j]@q(j+1,k+1)@np.linalg.inv(g[k])@t)/2 for t in s] for j,k in P]); G=V@V.T
        R=np.round(G); out.append((dim,abs(G-R).max()<1e-5,tuple((int(z.real),int(z.imag)) for z in R.ravel())))
    return out
if __name__=='__main__':
    with mp.Pool(14) as p: r=sum(p.map(run,range(14)),[])
    ok=[t for t in r if t]; print('runs',len(r),'converged',len(ok),'dims',Counter(t[0] for t in ok),'Gaussian-integer',Counter(t[1] for t in ok))
    C=Counter(t[2] for t in ok if t[1] and t[0]==0); print('distinct Gram',len(C),'multiplicities min/max',min(C.values()),max(C.values()),'seen once',sum(v==1 for v in C.values()))
    print('entry values',sorted({z for g in C for z in g}))
    import pickle; pickle.dump(list(C),open(sys.argv[1],'wb'))
