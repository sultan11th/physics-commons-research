"""Bias of ABOBA for N=3 particles on a circle (d=1): same collocation class as in verify.py, for finer grids.
usage: bias3.py L a nq np dts gammas"""
import sys,math,time,numpy as np
from scipy.sparse.linalg import LinearOperator,gmres
def bnp(r2):
    o=np.zeros_like(r2); k=r2<1-1e-12; o[k]=np.exp(1-1/(1-r2[k])); return o
class M3:
    """N=3 particles on a circle, d=1, L=2.1: every configuration has an active pair. Fourier times Hermite collocation.
    x=r12, y=r23, momentum xi in R^2 orthonormal in {p1+p2+p3=0}, v_m=sqrt2 n_m.xi."""
    def __init__(S,L,a,nq,npp):
        S.L,S.nq,S.np=L,nq,npp; g=np.arange(nq)*L/nq; w=lambda r:(r+L/2)%L-L/2
        S.X,Y=np.meshgrid(g,g,indexing='ij'); S.Y,S.a=Y,a; S.r=[w(S.X),w(Y),w(S.X+Y)]; S.n=np.array([[1,0],[-.5,3**.5/2],[.5,3**.5/2]])
        S.b=[bnp(r*r) for r in S.r]; S.w=np.exp(-a*sum(S.b)); S.w/=S.w.sum()
        db=lambda r:np.where(r*r<1-1e-9,-2*r/np.where(r*r<1-1e-9,1-r*r,1)**2*bnp(r*r),0)
        S.F=-sum(a*db(S.r[m])[...,None]*2**.5*S.n[m] for m in range(3))
        A=np.diag(np.sqrt(np.arange(1,npp)),1); x,T=np.linalg.eigh(A+A.T); I=np.eye(npp); S.A1,S.A2=np.kron(A,I),np.kron(I,A); S.TT=np.kron(T,T); S.ev=[]
        for m in range(3):
            am=S.n[m,0]*S.A1+S.n[m,1]*S.A2; e,Q=np.linalg.eigh(am.T@am); S.ev.append((np.maximum(e,0),Q))
        k=2*np.pi*np.fft.fftfreq(nq,1/nq)/L; S.kx,S.ky=np.meshgrid(k,k,indexing='ij'); x1,x2=np.meshgrid(x,x,indexing='ij'); S.v=2**.5*np.stack([x1.ravel(),x2.ravel()],1)@S.n.T
        S.T=T; j_,k_=np.meshgrid(np.arange(npp),np.arange(npp),indexing='ij'); S.dk=np.maximum(k_-j_,0)
        lf=np.array([math.lgamma(i+1) for i in range(npp)]); S.co=np.where(k_>=j_,np.exp(.5*(lf[k_]-lf[j_])-lf[S.dk]),0.); S.cache={}
    def B(S,f,h):
        """f(q,p+hF): exact shift of Hermite polynomials, one matrix per coordinate and per q"""
        if h not in S.cache: S.cache={**S.cache,h:[S.co*(h*S.F[...,i])[...,None,None]**S.dk for i in (0,1)]}
        E1,E2=S.cache[h]; return (E1@f.reshape(S.nq,S.nq,S.np,S.np)@E2.swapaxes(-1,-2)).reshape(f.shape)
    def Aq(S,f,h):
        g=(S.T.T@f.reshape(S.nq,S.nq,S.np,S.np)@S.T).reshape(f.shape)
        G=np.fft.fft2(g,axes=(0,1))*np.exp(1j*h*(S.kx[...,None]*S.v[:,0]+S.ky[...,None]*S.v[:,1])); g=np.fft.ifft2(G,axes=(0,1)).real
        return (S.T@g.reshape(S.nq,S.nq,S.np,S.np)@S.T.T).reshape(f.shape)
    def O(S,f,h,gam):
        for m in (1,2,0):
            e,Q=S.ev[m]; f=((f@Q)*np.exp(-(h*gam*S.b[m]*(1+S.r[m]**2))[...,None]*e))@Q.T
        return f
    def UF(S,x,y):
        """potential and force at arbitrary points, from the formula"""
        U=0.; F=0.
        for r,n in zip((x,y,x+y),S.n):
            r=(r+S.L/2)%S.L-S.L/2; r2=r*r; b=bnp(r2); U=U+S.a*b; k=r2<1-1e-9
            F=F-(S.a*np.where(k,-2*r/np.where(k,1-r2,1)**2*b,0))[...,None]*2**.5*n
        return U,F
    def bias(S,f,h):
        """mu(psi)-mu_beta(psi) for psi=cos(2 pi x/L) by the exact identity mu_beta(phi)-mu_beta(psi)+int f(e^{theta'}-1)dmu_beta,
        theta'=H-H(V^-1) evaluated pointwise. No collocation error is divided by a small number."""
        g=(S.T.T@f.reshape(S.nq,S.nq,S.np,S.np)@S.T).reshape(f.shape)
        W=S.w[...,None]*np.outer(S.T[0]**2,S.T[0]**2).ravel(); sg=np.outer(S.T[0],S.T[0]).ravel(); g=g/sg   # nodal values of f
        x=np.linalg.eigvalsh(np.diag(np.sqrt(np.arange(1,S.np)),1)+np.diag(np.sqrt(np.arange(1,S.np)),-1)); xi=np.stack([t.ravel() for t in np.meshgrid(x,x,indexing='ij')],1)
        X,Y=S.X[...,None],S.Y[...,None]; U0,F0=S.UF(X,Y); vel=lambda P,m:2**.5*(P@S.n[m])
        P0=xi-h/2*F0; X1,Y1=X-h*vel(P0,0),Y-h*vel(P0,1); U1,F1=S.UF(X1,Y1); P1=P0-h/2*F1
        th=U0-U1+(xi**2).sum(-1)/2-(P1**2).sum(-1)/2; g=g-(W*g).sum(); k=2*np.pi/S.L
        half=(W*(np.cos(k*(X+h/2*vel(xi+h/2*F0,0)))-np.cos(k*X))).sum()
        return half+(W*g*np.expm1(th)).sum()
    def solve(S,psi,h,gam,half=True):
        """bias for psi (identity), bias read off the discrete chain (has a grid error independent of dt), and the norm of the Poisson solution"""
        sh=(S.nq,S.nq,S.np**2); one=np.zeros(sh); one[...,0]=1; f0=np.zeros(sh); f0[...,0]=psi-(S.w*psi).sum(); sw=np.sqrt(S.w)[...,None]
        rhs=S.O(S.B(S.Aq(f0,h/2),h/2),h,gam) if half else f0; mean=lambda f:(S.w*f[...,0]).sum()
        def mv(g):
            f=g.reshape(sh)/sw; return ((f-S.O(S.B(S.Aq(S.B(f,h/2),h),h/2),h,gam)+mean(f)*one)*sw).ravel()
        n=int(np.prod(sh)); g,info=gmres(LinearOperator((n,n),matvec=mv),(rhs*sw).ravel(),rtol=1e-8,restart=150,maxiter=15); f=g.reshape(sh)/sw; bi=mean(f)
        return S.bias(f,h),bi,math.sqrt((S.w[...,None]*(f-bi*one)**2).sum()),info

if __name__=='__main__':
    L,a=float(sys.argv[1]),float(sys.argv[2]); S=M3(L,a,int(sys.argv[3]),int(sys.argv[4])); psi=np.cos(2*np.pi*S.X/L)
    for h in map(float,sys.argv[5].split(',')):
        S.cache={}
        for gam in map(float,sys.argv[6].split(',')):
            t=time.time(); bi,bd,nf,info=S.solve(psi,h,gam); M=min(h**-2,gam/h)
            print(f'dt={h:<7} gamma={gam:<8g} bias={bi:+.4e} bias/dt^2={bi/h**2:+.4f} |f|/M={nf/M:.3f} direct/dt^2={bd/h**2:+.4f} info={info} {time.time()-t:.1f}s',flush=True)
