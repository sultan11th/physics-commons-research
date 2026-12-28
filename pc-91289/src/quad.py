"""K_jk(P)=Tr(P C_j C_k), C_j=(1/16) sum_{wt j} Tr(WP) W. Local maxima of h(P)=c.A+48 lam v^2 and the implied bound on F*."""
import sys,numpy as np; sys.path.insert(0,'src')
from math import comb; from scipy.optimize import minimize,brentq
from sos_prof import *
W=np.einsum('aij,bkl,cmn,dop->abcdikmojlnp',sg,sg,sg,sg).reshape(256,256); wt=wt4.ravel(); Wc=W.conj()
def Cj(P): v=(Wc@P.ravel()).real; return np.array([((v*(wt==j))@W).reshape(16,16)/16 for j in range(5)]),np.array([np.sum(v[wt==j]**2) for j in range(5)])
def K(P): C,A=Cj(P); PC=P@C; return np.einsum('jab,kba->jk',PC,C).real,A
def Tj(F): return np.array([48*comb(4,j)*F**(4-j)*(1-F)**j for j in range(5)])
FB=3**.25/2
def Fbound(gam,c,lam):
    def z(F): e=1-16*F**4/3; return c@Tj(F)/48-(1-e)*gam/48-e*(1/lam+c.max())
    return brentq(z,FB-1e-5,FB) if z(FB)>0 else np.nan
def fg(x,c,lam):
    G=(x[:48]+1j*x[48:]).reshape(16,3); Si=np.linalg.inv(G.conj().T@G); P=G@Si@G.conj().T
    v=(Wc@P.ravel()).real; cw=c[wt]; C=((cw*v)@W).reshape(16,16)/16; PC=P@C; C2=C@C; t1=np.trace(P@C2).real; t2=np.trace(PC).real
    f=16*t2+16*lam*(t1-t2**2/3)
    S=C@P; S=S+S.conj().T; u=(Wc@S.ravel()).real; CS=((cw*u)@W).reshape(16,16)/16
    H=32*C+16*lam*(C2+CS-4*t2/3*C)
    g=2*(np.eye(16)-P)@H@G@Si; return -f,-np.concatenate([g.real.ravel(),g.imag.ravel()])
def hmax(c,lam,n,rng,warm=[]):
    o=[]
    for x0 in list(warm)+[rng.normal(size=96) for _ in range(n)]:
        r=minimize(fg,x0,args=(c,lam),jac=True,method='L-BFGS-B',options=dict(maxiter=800,ftol=1e-15,gtol=1e-9)); G=(r.x[:48]+1j*r.x[48:]).reshape(16,3); q,_=np.linalg.qr(G); o.append((-r.fun,np.concatenate([q.real.ravel(),q.imag.ravel()])))
    o.sort(key=lambda t:-t[0]); return o
if __name__=='__main__':
    rng=np.random.default_rng(int(sys.argv[1])); c=np.array([0,.4016,.3754,.0591,-.8338]); lam=.019
    x=rng.normal(size=96); d=rng.normal(size=96); e=1e-6; print('grad',(fg(x+e*d,c,lam)[0]-fg(x-e*d,c,lam)[0])/2/e,fg(x,c,lam)[1]@d)
    base=hmax(c,lam,25,rng); print([round(a,6) for a,_ in base[:20:3]],base[-1][0],'F bound',FB-Fbound(base[0][0],c,lam))
    warm=[b for a,b in base if a>base[0][0]-.02][:6]
    def obj(z):
        cc=np.array([0,.4016,z[0],z[1],-.8338]); l=z[2]/10
        if l<=0: return 0
        g=hmax(cc,l,1,rng,warm)[0][0]; b=Fbound(g,cc,l); return 0. if np.isnan(b) else -(FB-b)*1e7
    r=minimize(obj,[.3754,.0591,.19],method='Nelder-Mead',options=dict(maxfev=60,initial_simplex=[[.3754,.0591,.19],[.377,.0591,.19],[.3754,.062,.19],[.3754,.0591,.21]])); print(r.x,r.fun)
