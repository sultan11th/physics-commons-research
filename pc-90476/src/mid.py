# is E(midpoint schedule) <= E(X)?  random X, full energy and fixed lambda
import sys;sys.path.insert(0,sys.argv[1])
import numpy as np
from scan import weights
from multiprocessing import Pool
def job(a):
    n,k,d=a;M=int(80*n);m,c0=weights(n,k,d,M);rng=np.random.default_rng(n*100+k)
    X=np.exp;res=[]
    XS=[]
    for t in range(1500):
        ty=t%4
        if ty==0: x=rng.random(n)*n
        elif ty==1: x=np.arange(n)+rng.normal(size=n)*rng.choice([.1,.3,.6])
        elif ty==2: x=rng.integers(0,n,n)+rng.normal(size=n)*rng.choice([0,.02,.2])
        else: x=rng.choice(rng.random(max(1,n//2))*n,n)+rng.normal(size=n)*.01
        XS.append(np.sort(x%n))
    XS=np.array(XS); Y=(XS+np.concatenate([XS[:,1:],XS[:,:1]+n],1))/2
    def P(Z): return abs(np.exp(-2j*np.pi*m[None,:,None]*Z[:,None,:]/n).sum(2))**2
    PX=np.concatenate([P(XS[i:i+100]) for i in range(0,1500,100)]);PY=np.concatenate([P(Y[i:i+100]) for i in range(0,1500,100)])
    g0=P(np.arange(n)[None].astype(float))[0]
    w=2*np.pi*m/n
    for lam in (None,.3,1,3,10):
        c=c0 if lam is None else c0*m/(w*w+lam**2)
        e0=(c*g0).sum(); r=((PX-PY)@c)/e0; ry=(PX@c)/e0
        i=r.argmin(); res.append((lam,round(r[i],5),round(ry.min(),5),i%4,np.round(XS[i],2)))
    return a,res
if __name__=='__main__':
    J=[(n,k,d) for n in (2,3,4,6) for k in range(1,n) for d in (1.,.4)]
    with Pool(4) as p:
        for a,r in p.imap(job,J):
            print(a,*[(q[0],q[1],q[2]) for q in r]); 
            b=min(r,key=lambda q:q[1]); print("     worst",b[0],b[1],b[4])
