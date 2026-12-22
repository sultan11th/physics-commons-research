# Floating-point search: symmetrized correlated Gaussians exp(-x^T A x), field sigma = sum w_k N(b_k). Not part of the proof.
import os; os.environ.setdefault('OMP_NUM_THREADS','1')
import numpy as np, sys, time, json
from scipy.linalg import eigh
from scipy.optimize import minimize
EP=-0.10851280522809730; RP=np.sqrt(np.pi)
Bk=np.geomspace(0.006,1.5,16); IB=1/Bk
G=2/RP/np.sqrt(IB[:,None]+IB[None,:])
def unpack(x):
    p,q,s=x.reshape(3,-1); l1=np.exp(p); l2=np.exp(s); return l1*l1, l1*q, q*q+l2*l2, l1, q, l2
def pairs(a,b,c,bs):   # a=A11,b=A12,c=A22, for (i, j) and (i, swapped j)
    a2,b2,c2=(c,b,a) if bs else (a,b,c)
    A=(a[:,None],b[:,None],c[:,None]); B=(a2[None,:],b2[None,:],c2[None,:])
    C11,C12,C22=A[0]+B[0],A[1]+B[1],A[2]+B[2]; det=C11*C22-C12**2
    i11,i12,i22=C22/det,-C12/det,C11/det
    return A,B,i11,i12,i22,det**-1.5
def mats(x,w,nu,want=True):
    a,b,c,*_=unpack(x); H=S=0; U=[]
    dss=w@G@w
    for bs in (0,1):
        A,B,i11,i12,i22,s=pairs(a,b,c,bs)
        # tr(A Ci B)
        m11=i11*B[0]+i12*B[1]; m12=i11*B[1]+i12*B[2]; m21=i12*B[0]+i22*B[1]; m22=i12*B[1]+i22*B[2]
        t=6*(A[0]*m11+A[1]*m21+A[1]*m12+A[2]*m22)
        qw=i11+i22-2*i12
        h=t+nu*2/RP/np.sqrt(qw)
        for k in range(len(w)): h=h-2*w[k]*2/RP*((i11+IB[k])**-.5+(i22+IB[k])**-.5)
        H=H+s*(h+dss); S=S+s
    return H,S
def eig(x,w,nu):
    H,S=mats(x,w,nu); d=np.diag(S)**-.5; H=H*d*d[:,None]; S=S*d*d[:,None]
    S=S+1e-13*np.eye(len(d))
    e,v=eigh(H,S,subset_by_index=[0,0]); return e[0],v[:,0]*d
def dens(x,cf):   # d_k = D(rho,N(b_k)) / norm
    a,b,c,*_=unpack(x); W=np.outer(cf,cf); n=0; d=np.zeros(len(IB))
    for bs in (0,1):
        A,B,i11,i12,i22,s=pairs(a,b,c,bs); Ws=W*s; n+=Ws.sum()
        for k in range(len(IB)): d[k]+=2/RP*(Ws*((i11+IB[k])**-.5+(i22+IB[k])**-.5)).sum()
    return d/n
def neww(d): return np.linalg.lstsq(G,d,rcond=1e-11)[0]
def fg(x,w,nu):
    try: E,cf=eig(x,w,nu)
    except Exception: return 1.0,np.zeros_like(x)
    a,b,c,l1,q,l2=unpack(x); W=np.outer(cf,cf); dss=w@G@w; g11=g12=g22=0; n=0
    for bs in (0,1):
        A,B,i11,i12,i22,s=pairs(a,b,c,bs)
        m11=i11*B[0]+i12*B[1]; m12=i11*B[1]+i12*B[2]; m21=i12*B[0]+i22*B[1]; m22=i12*B[1]+i22*B[2]  # Ci B
        t=6*(A[0]*m11+A[1]*m21+A[1]*m12+A[2]*m22); qw=i11+i22-2*i12
        h=t+nu*2/RP/np.sqrt(qw)
        k11=6*(m11*m11+m12*m12); k12=6*(m11*m21+m12*m22); k22=6*(m21*m21+m22*m22)
        y1=i11-i12; y2=i12-i22; f=nu/RP*qw**-1.5
        k11=k11+f*y1*y1; k12=k12+f*y1*y2; k22=k22+f*y2*y2
        for k in range(len(w)):
            u1=(i11+IB[k])**-.5; u2=(i22+IB[k])**-.5; h=h-4/RP*w[k]*(u1+u2)
            f1=-2/RP*w[k]*u1**3; f2=-2/RP*w[k]*u2**3
            k11=k11+f1*i11*i11+f2*i12*i12; k12=k12+f1*i11*i12+f2*i12*i22; k22=k22+f1*i12*i12+f2*i22*i22
        h=h+dss-E; Ws=W*s; n+=Ws.sum()
        g11=g11+(Ws*(k11-1.5*h*i11)).sum(1); g12=g12+(Ws*(k12-1.5*h*i12)).sum(1); g22=g22+(Ws*(k22-1.5*h*i22)).sum(1)
    g11,g12,g22=2*g11/n,2*g12/n,2*g22/n
    gp=g11*2*l1*l1+2*g12*l1*q; gq=2*g12*l1+g22*2*q; gs=g22*2*l2*l2
    return E,np.concatenate([gp,gq,gs])
def scf(x,w,nu,n=30,tol=1e-10):
    E0=9
    for i in range(n):
        E,cf=eig(x,w,nu); w=neww(dens(x,cf))
        if abs(E-E0)<tol: break
        E0=E
    return E,w
def value(x,cf,w,nu):
    H,S=mats(x,w,nu); return cf@H@cf/(cf@S@cf)
def rnd(rng,n):
    a=np.exp(rng.uniform(np.log(.012),np.log(.6),n)); b=np.exp(rng.uniform(np.log(.012),np.log(.6),n))
    g=np.where(rng.random(n)<.45,-rng.uniform(0,.9,n)*a*b/(a+b),np.exp(rng.uniform(np.log(.01),np.log(2.),n)))
    A11,A22,A12=a+g,b+g,-g; l1=np.sqrt(A11); q=A12/l1; l2=np.sqrt(A22-q*q)
    return np.concatenate([np.log(l1),q,np.log(l2)])
def cat(x,y): return np.concatenate([x.reshape(3,-1),y.reshape(3,-1)],1).ravel()
def main(nu,Nmax,seed,out,tmax,init=None):
    rng=np.random.default_rng(seed); t0=time.time()
    if init: d=json.load(open(init)); x=np.array(d['x']); w=np.array(d['w'])
    else:
        w=neww(np.array([2*2/RP*(1/.12+ib)**-.5 for ib in IB])); x=rnd(rng,6)
    E,w=scf(x,w,nu)
    while True:
        last=9
        for it in range(6):
            r=minimize(fg,x,args=(w,nu),jac=True,method='L-BFGS-B',options=dict(maxiter=60,maxcor=30)); x=r.x
            E,w=scf(x,w,nu)
            if last-E<2e-7 or time.time()-t0>tmax: break
            last=E
        n=len(x)//3; print(n,E,E/(2*EP),round(time.time()-t0,1),flush=True)
        json.dump(dict(nu=nu,x=list(x),w=list(w),E=E,Bk=list(Bk)),open(out,'w'))
        if n>=Nmax or time.time()-t0>tmax: break
        add=max(2,n//6)
        for _ in range(add):
            best=(9,None)
            for _ in range(12):
                y=cat(x,rnd(rng,1))
                try: e=eig(y,w,nu)[0]
                except Exception: continue
                if e<best[0]: best=(e,y)
            if best[1] is not None: x=best[1]
if __name__=='__main__':
    a=sys.argv; main(float(a[1]),int(a[2]),int(a[3]),a[4],float(a[5]),a[6] if len(a)>6 else None)
