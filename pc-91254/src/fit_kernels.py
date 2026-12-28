"""Search for the exponential fits (weighted least squares). Usage: fit_kernels.py OUT.json"""
import json
import numpy as np, sys
from scipy.special import ellipe, ellipk
def p(s):
    t=np.sqrt(s*s+4); return 4/(s+t)**2*(2+s/t)/t**2
xg,wg=np.polynomial.legendre.leggauss(80)
def ang(s,j):
    # int_0^{2pi} d^j w dphi, graded in phi
    s=np.asarray(s,float); out=np.zeros_like(s)
    X=(xg+1)/2; m=4
    ph=np.pi*X**m; pw=2*np.pi*m*X**(m-1)*wg/2
    b=2*np.sin(ph/2)
    for i in range(0,len(s),5000):
        d2=s[i:i+5000,None]**2+b*b
        out[i:i+5000]=(pw*b**4/(4*np.pi)*d2**(j/2-2)).sum(1)
    return out
def fit(f,kap,s,iters=30):
    A=np.exp(-np.outer(s,kap))/f[:,None]; sc=np.abs(A).max(0); A=A/sc
    w=np.ones(len(s))
    best=None
    for it in range(iters):
        c,*_=np.linalg.lstsq(A*w[:,None],w,rcond=1e-15)
        r=np.abs(A@c-1); e=r.max()
        if best is None or e<best[0]: best=(e,c/sc)
        w=w*(r/r.mean()+.05)**.3; w/=w.mean()
    return best
import time
def mk(htail,hmid,lo,top,S=1e5,S1=1.2e4,save=None):
    s=np.concatenate([[0],np.geomspace(1e-3,1e-1,80),np.geomspace(.1,100,1000),np.geomspace(100,S,500)])
    a=np.exp(np.arange(np.log(top),np.log(lo),-hmid)); b=np.exp(np.arange(np.log(a[-1])-htail,np.log(1.5/S),-htail)); kap=np.r_[a,b]
    P=p(s); e,c=fit(P,kap,s,60); A=np.exp(-np.outer(s,kap)); res=[c]; info=["%.1e"%e]
    si=s[s<=S1]; Ai=A[s<=S1]
    for j,al in ((1,1.),(2,1.),(3,.5)):
        f=ang(si,j); W=1/(si+.01)/(1+si)**al
        B=Ai/W[:,None]; sc=np.abs(B).max(0); w=np.ones(len(si));best=None
        for it in range(40):
            cc,*_=np.linalg.lstsq(B/sc*w[:,None],f/W*w,rcond=1e-14); cc=cc/sc; d=np.abs(Ai@cc-f); r=d/W
            l1=np.trapezoid(d,si); rel=(d/f).max()
            if rel<.5 and (best is None or l1<best[0]): best=(l1,rel,cc)
            w=w*(r/r.mean()+.05)**.3; w/=w.mean()
        if best is None: best=(9,9,cc)
        res.append(best[2]); info.append("%.1e/%.0e/%.0e"%(best[0],best[1],np.abs(best[2]).max()))
    C=c; m=2*(C/kap).sum(); z2=np.linalg.eigvals(np.diag(kap**2)-np.outer(2*C*kap,np.ones(len(kap)))/m)
    print((htail,hmid,lo,top),len(kap),info,"cplx",(abs(z2.imag)>1e-9*abs(z2)).sum(),"maxc %.0e"%abs(c).max(),"sum|c|kap^2 %.0e"%(abs(c)*kap**2).sum(),flush=True)
    if save: np.savez(save,kap=kap,c=np.array(res))
if __name__=="__main__":
    f=sys.argv[1]+".npz"; mk(.27,.17,.25,80,S=4e5,S1=3.3e4,save=f)
    d=np.load(f); o=np.argsort(-d["kap"])
    json.dump({"about":"p,J1,J2,J3 ~ sum_j c[i][j] exp(-kappa[j] s). Doubles, read exactly.","kappa":[float(x) for x in d["kap"][o]],"c":[[float(x) for x in r[o]] for r in d["c"]]},open(sys.argv[1],"w"),indent=0)
