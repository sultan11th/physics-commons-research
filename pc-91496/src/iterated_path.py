# iterative path: phase 1 (no restart) then phase 2, Gauss-Legendre collocation in time, exact lattice second difference
import sys,numpy as np,time
from scipy.integrate import quad
m=int(sys.argv[1]); fac=float(sys.argv[2]); K=int(sys.argv[3]); Xs=float(sys.argv[4]); Xe=float(sys.argv[5])
As=0.27412280437; d=1/m; q=d*d; E=d**4; s0=-1.2; P=10
c=2*np.sqrt(2/np.pi)
phi=c*quad(lambda r:2*np.exp(-8*(r*r-s0)**2),0,3)[0]; psi=2*c*quad(lambda r:2*r*r*np.exp(-8*(r*r-s0)**2),0,3)[0]
Ly=6; N=int(Ly*m*m); N+=N%2; j=np.arange(N); Ly=N*d*d; y=j*d*d-Ly/2
A=As*fac*np.exp(-(Ly/np.pi*np.sin(np.pi*y/Ly))**2/3)
x,_=np.polynomial.legendre.leggauss(P); nod=np.concatenate([[-1],x])   # value at left end + nodes
V=np.vander(nod,increasing=True); dV=np.zeros_like(V)
for k in range(1,P+1): dV[:,k]=k*nod**(k-1)
Df=dV@np.linalg.inv(V)      # derivative matrix on P+1 points
Eo=(1.0**np.arange(P+1))@np.linalg.inv(V)  # value at right end
Dn=Df[1:,1:]; D0=Df[1:,0]; IDn=np.linalg.inv(Dn)
Dd=lambda f:(2*f-np.roll(f,1,-1)-np.roll(f,-1,-1))/4
wv=2*np.pi*np.fft.rfftfreq(N,1/N)/Ly; Hc=[0.]
fil=lambda f:np.fft.irfft(np.fft.rfft(f,axis=-1)*(wv<12+22*Hc[0]),N,axis=-1)
def F(X,Z,Y,Q,Xt,Zt,u):
    out=[]
    for sg in (1,-1):
        a=sg*X+Z;b=sg*Y+Q
        out.append((u-b)**3/(1+a)**6*(sg*Xt+Zt)+(-b-u*(2*a+a*a))/(1+a)**2)
    return (out[0]-out[1])/2,(out[0]+out[1])/2
def ode(X0,Y0,Z,Zt,Q,f,s,h,exact3):   # solve on a panel; returns X,Y,Xt at nodes (P,N)
    T=2/(h*m*m); u=(.5-q*s)[:,None]
    X=np.repeat(X0[None],P,0); g=lambda X:Y0+E/T*(IDn@X)  # Y'=E X
    for it in range(30):
        Y=g(X); Xt=T*(Dn@X+D0[:,None]*X0)
        if exact3: R=1.0; G=-q*(-16*s[:,None]*X+16*m*m*X**3)-8*Y+Xt; J=-q*(-16*s[:,None]+48*m*m*X*X); 
        else:
            G=F(X,Z,Y,Q,Xt,Zt,u)[0]+X+f
            Rp=(u-Y-Q)**3/(1+X+Z)**6; Rm=(u+Y-Q)**3/(1-X+Z)**6; R=(Rp+Rm)/2
            J=1+(-6*Rp/(1+X+Z)*(Xt+Zt)-2*(u-Y-Q)/(1+X+Z)**3-6*Rm/(1-X+Z)*(Xt-Zt)-2*(u+Y-Q)/(1-X+Z)**3)/2
        # Newton: (R*T*Dn + J) dX = -G (batched), Y-coupling lagged
        M=(R*np.ones_like(X)).T[:,:,None]*(T*Dn)[None]; M[:,range(P),range(P)]+=J.T
        dX=-np.linalg.solve(M,G.T[:,:,None])[:,:,0].T; X=X+dX
        if np.abs(dX).max()<3e-13*np.abs(X).max(): break
    Y=g(X); return X,Y,T*(Dn@X+D0[:,None]*X0)
def run(X0,Y0,Q0,s,stop,smax,restart=False):
    # panels are advanced for all levels simultaneously
    st=[dict(X=X0.copy(),Y=Y0.copy(),Q=Q0.copy()) for _ in range(K+1)]; rec=[]
    while True:
        mx=max(np.abs(z['X']).max() for z in st)*m; Hc[0]=mx*1.15; h=min(.05,.008/ max(mx,1e-9)**2, smax-s)
        if h<1e-13: break
        sn=s+(x+1)*h/2; u=(.5-q*sn)[:,None]; T=2/(h*m*m); prev=None; Zend=[]; lev=[]
        for n in range(K+1):
            if n==0: Z=np.zeros((P,N)); Zt=Z; Q=Z; f=Z
            else:
                p=prev; Z=fil(-Dd(p['Fe'])); w=np.linalg.pinv(np.vander(x,increasing=True))
                Zt=T*((np.array([[k*xx**(k-1) if k else 0 for k in range(P)] for xx in x])@w)@Z)
                Q=st[n]['Q']+E/T*(IDn@Z)
                f=0; gX=p['X']
                for i in range(K): gX=Dd(gX); f=f+gX
            X,Y,Xt=ode(st[n]['X'],st[n]['Y'],Z,Zt,Q,f,sn,h,n==0)
            Fo,Fe=F(X,Z,Y,Q,Xt,Zt,u); X=fil(X);prev=dict(X=X,Fe=Fe)
            lev.append((X,Z,Fo,Fe))
            st[n]=dict(X=Eo[0]*st[n]['X']+Eo[1:]@X,Y=Y0*0+Eo[0]*st[n]['Y']+Eo[1:]@Y,Q=Eo[0]*st[n]['Q']+Eo[1:]@Q,Z=Z[-1])
        s+=h
        res=[max(np.abs(X+Fo-Dd(Fo)).max(),np.abs(Z+Dd(Fe)).max()) for X,Z,Fo,Fe in lev]
        dif=[np.abs(lev[n][0]-lev[n-1][0]).max() for n in range(1,K+1)]
        rec.append((s,[np.abs(z['X']).max() for z in st],dif,res,np.abs(lev[-1][1]).max()))
        if restart: st=[dict(X=st[-1]['X'].copy(),Y=st[-1]['Y'].copy(),Q=st[-1]['Q'].copy()) for _ in range(K+1)]
        if max(np.abs(z['X']).max() for z in st[:2])>=stop or np.abs(st[-1]['X']).max()>=stop: break
    return st,s,rec
t0=time.time(); np.set_printoptions(precision=3,linewidth=160)
st,s,rec=run(d*A*phi,d**3*A*psi,0*A,s0,Xs,.2)
def show(rec,ii):
    for i in ii:
        r=rec[i]; L=1+r[1][0]*m; print('s %.6f Xmax'%r[0],np.array(r[1]),'dif*m^2n/(d L^3)',np.array([v*m**(2*n+2)/d/L**3 for n,v in enumerate(r[2])]),'res',np.array(r[3]),'Z %.1e'%r[4])
print('phase1',len(rec)); show(rec,sorted({0,len(rec)//2,len(rec)-6,len(rec)-1}&set(range(len(rec)))))
z=st[-1]; st,s,rec=run(z['X'],z['Y'],z['Q'],s,Xe,.2,True)
print('phase2',len(rec)); show(rec,sorted({0,len(rec)//2,len(rec)-1})); print('time',time.time()-t0)
