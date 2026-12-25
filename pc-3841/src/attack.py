"""Adversarial search against the lower bound without M: free A, B, phase, constant drive, C_q, C', H_C, one Lindblad operator.
Prints the scaled gain (p-4p eps-P)/(8 p eps^1.5). The theorem allows at most sqrt(2/pi)=0.798 as eps -> 0."""
import sys,time,importlib.util
import numpy as np
from multiprocessing import Pool
from scipy.optimize import minimize
s=importlib.util.spec_from_file_location('v',sys.argv[1]);v=importlib.util.module_from_spec(s);s.loader.exec_module(v)
def unp(x,n):
    M=np.zeros((n,n),complex);iu=np.triu_indices(n,1);k=len(iu[0]);M[iu]=x[:k]+1j*x[k:2*k];M=M+M.conj().T;M[np.diag_indices(n)]=x[2*k:];return M
def f(x,n,e,z):
    d=n*n;w,U=np.linalg.eigh(unp(x[:d],n));Cq=(U*np.tanh(w))@U.conj().T;y=x[5*d:]
    u=lambda a:a/np.sqrt(1+a@a)*1.0 if a@a<1e8 else a/np.linalg.norm(a)
    N=unp(x[3*d:4*d],n)+1j*unp(x[4*d:5*d],n)
    return -v.gain(v.steady(e,z,Cq,unp(x[d:2*d],n),unp(x[2*d:3*d],n),[N],a=u(y[:3]*5),b=u(y[3:6]*5),T=y[6],h=y[7:10]),e,z)
def job(a):
    n,e,z,seed,near=a;r=np.random.default_rng(seed);t=time.time();x=r.normal(size=5*n*n+10)*.6
    if near:x[-10:]=np.r_[3,0,0,0,3,0,np.pi/2,0,0,0]+r.normal(size=10)*.05
    best=[9]
    def g(x):
        q=f(x,n,e,z);best[0]=min(best[0],q)
        if time.time()-t>70:raise StopIteration
        return q
    try:
        for _ in range(4):x=minimize(g,x,method='L-BFGS-B',options=dict(maxiter=500)).x
    except StopIteration:pass
    return a,-best[0]
if __name__=="__main__":
    J=[(n,e,z,s,s%2) for n in (2,3,4) for e in (1e-4,1e-3) for z in (1/3,) for s in range(5)]
    with Pool(30) as p:R=p.map(job,J,chunksize=1)
    for n in (2,3,4):
        for e in (1e-4,1e-3):print(n,e,*("%.4f"%q for a,q in R if a[0]==n and a[1]==e))
