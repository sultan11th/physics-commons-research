# Floating-point test: does an axially deformed trial function (different A in the z direction) beat the spherical one?
import os; os.environ['OMP_NUM_THREADS']='1'
import numpy as np, sys, time, json
from scipy.optimize import minimize
from scipy.linalg import eigh
nu=2.335; RP=np.sqrt(np.pi); t0=time.time()
def coul(p,z):  # <1/|y|>, variances p,p,z
    d=z-p; r=np.sqrt(np.abs(d)+1e-300); e=np.abs(d)<1e-6*p
    with np.errstate(all='ignore'):
        a=np.arctanh(np.sqrt(np.clip(d/z,0,1-1e-15)))/r; b=np.arctan(np.sqrt(np.clip(-d/z,0,None)))/r
    return np.sqrt(2/np.pi)*np.where(e,(1-(d/p)/6)/np.sqrt(p),np.where(d>0,a,b))
def mk(p):
    l1=np.exp(p[0]);l2=np.exp(p[2]); return l1*l1,l1*p[1],p[1]**2+l2*l2
def parts(par,N):
    q=par.reshape(6,N); A=mk(q[:3]); Z=mk(q[3:]); H=S=0; dens=[]
    for bs in (0,1):
        inv=[];t=0;s=1
        for m,X in ((2,A),(1,Z)):
            Y=X[::-1] if bs else X
            c11=X[0][:,None]+Y[0];c12=X[1][:,None]+Y[1];c22=X[2][:,None]+Y[2];det=c11*c22-c12**2
            i11,i12,i22=c22/det,-c12/det,c11/det
            m11=i11*Y[0]+i12*Y[1];m12=i11*Y[1]+i12*Y[2];m21=i12*Y[0]+i22*Y[1];m22=i12*Y[1]+i22*Y[2]
            t=t+2*m*(X[0][:,None]*m11+X[1][:,None]*(m21+m12)+X[2][:,None]*m22); s=s*det**(-m/2)
            inv.append((i11,i12,i22))
        w=[(i[0]+i[2]-2*i[1])/2 for i in inv]
        H=H+s*(t+nu*coul(w[0],w[1])); S=S+s
        dens.append((s,inv[0][0]/2,inv[1][0]/2)); dens.append((s,inv[0][2]/2,inv[1][2]/2))
    return H,S,dens
def P(par,cf,N):
    H,S,dens=parts(par,N); W=np.outer(cf,cf); n=(W*S).sum()
    w=np.concatenate([(W*s).ravel() for s,_,_ in dens])/n; p=np.concatenate([a.ravel() for _,a,_ in dens]); z=np.concatenate([b.ravel() for *_,b in dens])
    return (W*H).sum()/n-w@(coul(p[:,None]+p,z[:,None]+z)@w)
def run(N,x3,cf,dz,iso):
    if iso: f=lambda y:P(np.concatenate([y[:3*N],y[:3*N]]),y[3*N:],N); y=np.concatenate([x3,cf])
    else:
        z=x3.copy(); z[:N]+=dz; z[N:2*N]*=np.exp(dz); z[2*N:]+=dz
        f=lambda y:P(y[:6*N],y[6*N:],N); y=np.concatenate([x3,z,cf])
    def g(y):
        h=1e-5; G=np.empty_like(y)
        for i in range(len(y)):
            a=y.copy();a[i]+=h;b=y.copy();b[i]-=h;G[i]=(f(a)-f(b))/2/h
        return G
    class Stop(Exception): pass
    best=[y]
    def cb(v):
        best[0]=v.copy()
        if time.time()-t0>T: raise Stop
    try: minimize(f,y,jac=g,method='BFGS',callback=cb,options=dict(maxiter=400,gtol=1e-7))
    except Stop: pass
    return best[0],f(best[0])
sys.path.insert(0,sys.argv[1]); import opt
seed=int(sys.argv[2]); dz=float(sys.argv[3]); N=8; T=20
rng=np.random.default_rng(seed); w=opt.neww(np.array([4/RP*(1/.12+ib)**-.5 for ib in opt.IB])); x=opt.rnd(rng,N)
E,w=opt.scf(x,w,nu)
for _ in range(8):
    x=opt.minimize(opt.fg,x,args=(w,nu),jac=True,method='L-BFGS-B',options=dict(maxiter=80)).x; E,w=opt.scf(x,w,nu)
_,cf=opt.eig(x,w,nu); cf=cf/abs(cf).max()
print('sph',E,'direct',P(np.concatenate([x,x]),cf,N),flush=True)
yi,ei=run(N,x,cf,0,True); print('iso relaxed',ei,flush=True)
t0=time.time(); T=60
y,e=run(N,yi[:3*N],yi[3*N:],dz,False); q=y[:6*N].reshape(6,N); print('aniso dz',dz,'E',e,'gain',ei-e,'max |ln ratio|',np.abs(q[3]-q[0]).max(),round(time.time()-t0,1))
