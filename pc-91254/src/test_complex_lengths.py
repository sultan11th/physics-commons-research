# independent test of Lemma 7: complex lengths L0*zeta by collocation
import sys; sys.path.insert(0,sys.path[0] or '.')
from independent_collocation import *
import cmath
def pz(s):
    t=np.sqrt(s*s+4); return 4/(s+t)**2*(2+s/t)/t**2
def kz(s,lam,z):
    s=np.abs(s).ravel(); k=np.empty(len(s),complex); dk=np.empty(len(s),complex)
    for a in range(0,len(s),20000):
        d2=(z*s[a:a+20000,None])**2+B2; d=np.sqrt(d2); f=WB/d2**2; k[a:a+20000]=(f*np.expm1(lam*d)).sum(1); dk[a:a+20000]=(f*d*np.exp(lam*d)).sum(1)
    return z*(k+pz(z*s)), z*dk
def gam(L,z,lam,n=8):
    st=setup(L,n);x,W=st[1],st[2]
    for it in range(8):
        K,dK=bld(st,n,lambda s:kz(s,lam,z)); ev,V=np.linalg.eig(K); j=np.argmin(abs(ev-1)); v=V[:,j]
        el,Wl=np.linalg.eig(K.T); y=Wl[:,np.argmin(abs(el-ev[j]))]; st_=(1-ev[j])/((y@dK@v)/(y@v)); lam+=st_
        if abs(st_)<1e-10*abs(lam): break
    return lam
def bld(st,n,fun):
    e,x,W,I,s,C=st;N=len(x);far=fun(np.subtract.outer(x,x));near=fun(s);out=[]
    for F,G in zip(far,near):
        K=F.reshape(N,N)*W
        for (i,k,o,m),c in zip(I,C): K[i,k*n:(k+1)*n]=G[o:o+m]@c
        out.append(K)
    return out
L=float(sys.argv[1]);rho=float(sys.argv[2]);eta=float(sys.argv[3]);d=np.exp(2*rho)-1
g0=gam(L,1.0,6.58/(L+.75*np.log(L)+1.1)**2)
for th in (0.,.8,1.57,2.4,3.14159):
    z=np.exp(rho*np.exp(1j*th)); g=gam(L,z,g0/z**2)
    print("L=%g th=%.2f |gam ratio-1|=%.4f (eta %.2f)"%(L,th,abs(g/g0-1),eta),flush=True)
