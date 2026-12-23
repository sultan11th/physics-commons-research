import numpy as np,sys
v=2/np.pi
# axis z, nuclei at z=+-1/2, even functions
def A(T,r): return np.arctan2(T,r)/r, 1/(r*r)-1/(T*T+r*r)
def P(t,r): d=t*t+r*r; return t/d**2, (3*t*t-r*r)/d**2/d*1.0   # |p|P=-dP/dt
def basis(Ts,cen,z,rho):
    r1=np.hypot(z-.5,rho); r2=np.hypot(z+.5,rho); V=v*(1/r1+1/r2)
    F=[];G=[]
    T0=Ts[-1]
    a0=[A(T0,r) for r in(r1,r2)]
    for T in Ts[:-1]:
        a=[A(T,r) for r in(r1,r2)]
        F.append(sum(x[0]/T for x in a)-sum(x[0]/T0 for x in a0)); G.append(sum(x[1]/T for x in a)-sum(x[1]/T0 for x in a0))
    for (c,t) in cen:
        f=0;g=0
        for s in ((1,-1) if c else (1,)):
            p=P(t,np.hypot(z-s*c,rho)); f=f+p[0]; g=g+p[1]
        F.append(f);G.append(g)
    F=np.array(F);G=np.array(G)
    return F,G-V*F
def pts():
    L=[]
    r=np.logspace(-6,np.log10(.5),60); th=np.linspace(0,np.pi,25)
    R,T=np.meshgrid(r,th); L.append((.5+R*np.cos(T),R*np.sin(T)))
    r=np.logspace(np.log10(.35),4,70); th=np.linspace(0,np.pi/2,25); R,T=np.meshgrid(r,th); L.append((R*np.cos(T),R*np.sin(T)))
    z,q=np.meshgrid(np.linspace(0,1.2,30),np.linspace(0,.8,25)); L.append((z.ravel()+.00123,q.ravel()+1e-9))
    z=np.concatenate([a.ravel() for a,b in L]);q=np.concatenate([b.ravel() for a,b in L])
    k=np.hypot(z-.5,q)>1e-7
    return z[k],np.abs(q[k])
if __name__=="__main__":
    z,q=pts()
    for name,Ts,cen in [
     ("small",np.array([.1,.3,1,2,4.]),[(.5,1.),(.5,.5),(0,1.),(0,.5)]),
     ("mid",np.logspace(-2,1,9),[(c,t) for c in(0,.25,.5) for t in(.35,.7,1.4,2.8)]),
     ("big",np.logspace(-3,1,14),[(c,t) for c in(0,.2,.35,.5,.65) for t in(.2,.4,.8,1.6,3.)])]:
        F,H=basis(Ts,cen,z,q)
        sc=1/np.abs(F).max(0)
        E=-.555; 
        c=None; w=np.ones(len(z))
        phi=F[0]*0+ (1/np.hypot(z-.5,q)+1/np.hypot(z+.5,q))/(1+np.hypot(z,q))**3
        for it in range(60):
            W=w/np.abs(phi)
            M=np.concatenate([((H-E*F)*W).T, 3e-9*np.eye(len(F))*len(z)**.5]);
            # normalise coefficient of 1/r : sum c/T=1
            n=np.concatenate([1/Ts[:-1]-1/Ts[-1],np.zeros(len(cen))])*(np.pi/2)
            # solve min |M c| s.t. n.c=1
            Q,R=np.linalg.qr(M); y=np.linalg.solve(R.T,n); x=np.linalg.solve(R,y); c=x/(n@x)
            phi=c@F; e=(c@H)/phi
            if (phi<=0).any(): phi=np.abs(phi)+1e-9*0+1e-12
            E=.5*np.median(e)+.25*(e.min()+e.max()) if it<30 else .5*(e.min()+e.max())
            w*= (np.abs(e-E)/np.abs(e-E).max()+.02)**.3; w/=w.max()
        print(name,len(c),"E in",e.min(),e.max(),"phi>0",(c@F>0).all(),"max|c|",abs(c).max(),"alpha",4/np.pi**2/-e.min(),4/np.pi**2/-e.max())
