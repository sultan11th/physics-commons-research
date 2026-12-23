import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, fit
from fit import basis,v
def pts(n=1):
    L=[]
    def add(r,th,z0): R,T=np.meshgrid(r,th); L.append((z0+R*np.cos(T),R*np.sin(T)))
    add(np.logspace(-7,np.log10(.7),50*n),np.linspace(0,np.pi,17*n),.5)
    add(np.logspace(np.log10(.3),5,60*n),np.linspace(0,np.pi/2,17*n),0)
    z=np.concatenate([a.ravel() for a,b in L]);q=np.abs(np.concatenate([b.ravel() for a,b in L]))
    k=(np.hypot(z-.5,q)>5e-8)&(z>=0); return z[k],q[k]
def solve(Ts,cen,E=-.555,its=40,lam=1e-11,verbose=0):
    z,q=pts(); F,H=basis(Ts,cen,z,q)
    ref=(1/np.hypot(z-.5,q)+1/np.hypot(z+.5,q))/(1+z*z+q*q)**1.5
    s=1/np.abs(F/ref).max(1); F=F*s[:,None];H=H*s[:,None]
    n=np.concatenate([1/Ts[:-1]-1/Ts[-1],np.zeros(len(cen))])*(np.pi/2)*s
    w=np.ones(len(z)); phi=ref; best=None
    for it in range(its):
        M=((H-E*F)*w/phi).T; m=np.sqrt(len(z))
        M=np.concatenate([M,lam*m*np.eye(len(s))])
        Q,R=np.linalg.qr(M); y=np.linalg.solve(R.T,n); x=np.linalg.solve(R,y); c=x/(n@x)
        f=c@F; g=(c@H); phi=np.maximum(f,.05*ref); r=(g-E*f)/phi
        if (f>0).all():
            e=g/f
            if best is None or e.max()-e.min()<best[1]-best[0]: best=(e.min(),e.max(),c*s,z[e.argmin()],q[e.argmin()],z[e.argmax()],q[e.argmax()])
        E+= .5*np.mean(r*w*w)/np.mean(w*w) if it<8 else .3*(r.max()+r.min())/2
        w*=(np.abs(r)/np.abs(r).max()+.03)**.25; w/=w.max()
    return best,E,c*s
if __name__=="__main__":
    for nm,Ts,cen in [
     ("small",np.array([.1,.3,1,2,4.]),[(.5,1.),(.5,.5),(0,1.),(0,.5)]),
     ("mid",np.logspace(-2,1,9),[(c,t) for c in(0,.25,.5) for t in(.35,.7,1.4,2.8)]),
     ("mid2",np.logspace(-3,1,14),[(c,t) for c in(0,.25,.5) for t in(.35,.7,1.4,2.8)]),
     ("mid3",np.logspace(-3,1,14),[(c,t) for c in(0,.2,.4,.5,.6) for t in(.1,.2,.4,.8,1.6,3.2)]),
     ("big",np.logspace(-4,1.3,22),[(c,t) for c in(0,.125,.25,.375,.5,.625) for t in(.05,.1,.2,.4,.8,1.6,3.2)])]:
        for lam in (1e-9,1e-12):
            b,E,c=solve(Ts,cen,lam=lam)
            print(nm,lam,len(c),"E",E,"maxc",abs(c).max(), "none" if b is None else (b[:2],b[3:], .405285/-b[0],.405285/-b[1]))
