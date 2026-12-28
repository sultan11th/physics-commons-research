"""Local search over shape, cut and radius from random starts (evidence only, not used in the proof). Arguments: seed, seconds, output file."""
import sys,time,numpy as np
from scipy.optimize import minimize
R=1000.
ARR=[(0,1),(1,2),(3,2)]
PAIRS=[(i,j) for i in range(4) for j in range(i+1,4)]
def moments(q):            # q (...,4) complex ok
    d=q[...,:,None]-q[...,None,:]
    I=np.arange(4); d[...,I,I]=1
    pos=(q.real>0)
    T=np.where(pos,q**4/np.prod(d,-1),0)
    inv=1/d; inv[...,I,I]=0
    g=T*(4/q-inv.sum(-1))
    g=g+(T[...,:,None]*inv).sum(-2)   # i!=k term: T_i/(q_i-q_k)
    return 1+(R-1)*g
def cons(z):               # z (...,10): q4, bx,by, cx,cy,cz, r
    q=z[...,:4]; m=moments(q); p=m/m.sum(-1,keepdims=True)
    bx,by,cx,cy,cz,r=[z[...,k] for k in range(4,10)]
    o=np.zeros_like(bx)
    B=np.stack([bx,by,o],-1);U=np.stack([1-bx,-by,o],-1);C=np.stack([cx,cy,cz],-1);W=np.stack([-1-cx,-cy,-cz],-1)
    G=np.stack([U,B,C],-2); det=(U*np.cross(B,C)).sum(-1)[...,None]
    v=[np.cross(B,C)/det,np.cross(C,U)/det,np.cross(U,B)/det,np.zeros_like(B)]
    g=[U,B,C,W]; dot=lambda a,b:(a*b).sum(-1)
    L=[np.sqrt(dot(v[i]-v[j],v[i]-v[j])) for i,j in PAIRS]
    out=[]
    for i,j in ARR:
        k=dot(g[i],g[j])/dot(g[i],g[i]); w=k[...,None]*g[i]-g[j]; n=np.sqrt(dot(w,w))
        s=(k*p[...,i]-p[...,j])/n
        out+= [ (s/l-r)*1e3 for l in L]
    for i in range(4):
        s=p[...,i]/np.sqrt(dot(g[i],g[i]))
        out+=[(s/l-r)*1e3 for l in L]
    return np.stack(out,-1)
def jac(z):
    n=len(z); Z=np.tile(z.astype(complex),(n,1))+1e-30j*np.eye(n)
    return (cons(Z).imag/1e-30).T
def solve(z0,it=400):
    e=np.zeros(10); e[9]=-1e3
    c=[{'type':'ineq','fun':lambda z:np.nan_to_num(cons(z),nan=-1e6,posinf=1e6,neginf=-1e6),'jac':lambda z:np.nan_to_num(jac(z))},
       {'type':'eq','fun':lambda z:np.array([z[:4]@z[:4]-1]),'jac':lambda z:np.r_[2*z[:4],np.zeros(6)][None]}]
    return minimize(lambda z:-1e3*z[9],z0,jac=lambda z:e,constraints=c,method='SLSQP',options=dict(maxiter=it,ftol=1e-13))
def start(rng):
    while 1:
        q=np.exp(rng.uniform(-4,1,4))*np.array([1,rng.choice([-1,-1,1]),-1,rng.choice([1,1,1,-1])]); q/=np.linalg.norm(q)
        bx=rng.uniform(0,1);by=rng.uniform(0.02,.6);C=np.array([rng.uniform(-1,0.1),rng.uniform(-.2,.7),np.exp(rng.uniform(-5,0))])
        z=np.r_[q,bx,by,C,0]
        c=cons(z)
        if np.isfinite(c).all():
            z[9]=min(0,c.min()/1e3)-1e-6; return z
if __name__=='__main__':
    seed=int(sys.argv[1]);T=float(sys.argv[2]);rng=np.random.default_rng(seed);t=time.time();res=[];n=0
    np.seterr(all='ignore')
    while time.time()-t<T:
        n+=1
        try:s=solve(start(rng))
        except Exception as ex: continue
        z=s.x; z=z/1; 
        try:c=cons(z).min()/1e3
        except Exception: continue
        if np.isfinite(c): res.append((z[9]+min(c,0),*z))
    res=np.array(res);res=res[np.argsort(-res[:,0])];np.save(sys.argv[3],res)
    print(seed,n,len(res),'pos',(res[:,0]>1e-7).sum(),'top',res[:6,0],flush=True)
