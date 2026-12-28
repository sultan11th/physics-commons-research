"""Finite-N numerical test of inequality (3.6) in proof.md with the actual certificate. Floating point, not part of the proof.
python3 -I lower_bound_test.py CURVE_JSON TAU2 N N_OVER_n DELTA
Prints left side, right side and their difference (left side must be larger). The left side is log(det H_N/2^N), see (2.1).
With a sixth argument LEAD it prints instead the constant J of Proposition 3.3 for the trial densities with cut-off DELTA (N is not used)."""
import json,sys
from math import factorial,pi
import numpy as np, mpmath as mp
from numpy.polynomial import polynomial as P, chebyshev as Ch
from numpy.polynomial.legendre import leggauss
cert=json.load(open(sys.argv[1])); T=float(sys.argv[2]); N=int(sys.argv[3]); n=N/float(sys.argv[4]); de=float(sys.argv[5])
d=2*T; h=d/n
def AB(B):
    r=np.roots([B**3+6*B,-3*B**4-2*B**3+14*B**2-32*B+32,6*B**4-30*B**3-80*B**2+80*B-96,-6*B**4+16*B**3-16*B**2-224*B])
    return max(z.real for z in r if abs(z.imag)<1e-6*abs(z))
def TB(B):
    A=AB(B); return np.sqrt(B*B-4)*(B-2)*(3*B*B-4)*(-(B*B+B+4)*A*A+(3*B**3+4*B*B-8*B+16)*A-3*B*(B*B-4*B-16))/(64*np.sqrt(A*A-4)*(A*A*B*B-A*A*B-A*A-A*B*B+6*A*B-4*A-B*B-4*B+16))
lo,hi=2.01,1e4
for _ in range(100):
    m=(lo+hi)/2; lo,hi=(m,hi) if TB(m)<T else (lo,m)
B=lo; A=AB(B); y=(B-np.sqrt(B*B-4))/2; b=np.sqrt(y)
ev=lambda s:float(eval(compile(s,'c','eval'),{'__builtins__':{}},{'A':A,'y':y}))     # our own certificate file, plain polynomials
nu=np.array([ev(s) for s in cert['n']])/(b*ev(cert['Den']))
odd=lambda c:np.array([v for k in c for v in (0,k)]); even=lambda c:np.array([v for k in c for v in (k,0)][:-1])
q1=P.polymul([1,A,1],[1,0]); base=[1,A,1]
num=odd(nu); den=even(P.polymul(base,P.polymul([-1/y,1],[-1/y,1])))                     # x = num/den
numh=odd(nu[::-1]); denh=even(P.polymul(base,P.polymul([1,-1/y],[1,-1/y])))              # x(1/q)
f=lambda q:P.polyval(q,num)/P.polyval(q,den); fh=lambda q:P.polyval(q,numh)/P.polyval(q,denh)
def dq(nm,dn,q): D=P.polyval(q,dn); return (P.polyval(q,P.polyder(nm))*D-P.polyval(q,nm)*P.polyval(q,P.polyder(dn)))/D**2
df=lambda q:dq(num,den,q); dfh=lambda q:dq(numh,denh,q)
def edge(t):
    lo,hi=b*(1+1e-7),(1-1e-7)/b; g=lambda q:(1-t)*df(q)+t*dfh(q)
    for _ in range(90):
        m=(lo+hi)/2; lo,hi=(m,hi) if g(m)<0 else (lo,m)
    return (1-t)*f(lo)+t*fh(lo)
c2=P.polymul([-1/y,0,1],[-1/y,0,1]); c1=P.polymul([1,0,-1/y],[1,0,-1/y]); b4=even(np.array(base,float))
def slice_(t,nodes):
    """X, and rho,u,rho_x,u_x at x=X sin(phi)"""
    X=edge(t); out=[]
    Nn=P.polyadd((1-t)*P.polymul(num,c1),t*P.polymul(numh,c2)); Dn=P.polymul(b4,P.polymul(c1,c2))
    for p in nodes:
        z=P.polyroots(P.polysub(Nn,X*np.sin(p)*Dn)); z=z[(z.imag>1e-9)&(abs(z)>b)&(abs(z)<1/b)]
        z=[q for q in z if f(q).imag>0 and fh(q).imag<0]; assert len(z)==1,(t,p,len(z))
        q=z[0]; w=fh(q)-f(q); wx=(dfh(q)-df(q))/((1-t)*df(q)+t*dfh(q)); out.append((w.real,-w.imag/(pi*d),wx.real,-wx.imag/(pi*d)))
    return (X,)+tuple(np.array(out).T)
gx,gw=leggauss(44); ph=(gx+1)*pi/4; wp=gw*pi/4
e=lambda M:np.array([np.sqrt(2)*np.cos((k-.5)*pi*M) for k in range(1,N+1)])
de_=lambda M:np.array([-np.sqrt(2)*(k-.5)*pi*np.sin((k-.5)*pi*M) for k in range(1,N+1)])
def full(t):
    X,u,rho,ux,rx=slice_(t,ph); jac=X*np.cos(ph)
    C=Ch.chebfit(gx,rho*jac*pi/4,40); I=Ch.chebint(C,lbnd=-1); return X,u,rho,ux,rx,jac*wp,Ch.chebval(gx,I),Ch.chebval(1,I)
if len(sys.argv)>6:                      # leading constant J(1) of Proposition 3.3 at cut-off DELTA
    def energy(t):
        X,u,rho,ux,rx,W,M,m1=full(t); r=np.cos(ph); m=W*rho
        # log singularity: subtract with fine interpolation grid
        gg,gwt=leggauss(400); p2=(gg+1)*pi/4; cf=Ch.chebfit(gx,rho*X*np.cos(ph),40); f2=Ch.chebval(gg,cf)*gwt*pi/4; r2=np.cos(p2)
        # exact: int log|cos a-cos b| handled by offset grids
        g3,w3=leggauss(401); p3=(g3+1)*pi/4; f3=Ch.chebval(g3,cf)*w3*pi/4; r3=np.cos(p3)
        return float(f2@np.log(np.abs(r2[:,None]-r3[None,:]))@f3)
    c=1/edge(de)
    tx,tw=leggauss(24); s1=s2=0
    for z,wt in zip(tx,tw):
        # theta grid clustered at both ends
        v=(z+1)/2; th=v**3*(10-15*v+6*v*v); jac=30*v*v*(1-v)**2*wt/2
        X,u,rho,ux,rx,W,M,m1=full(de+(1-2*de)*th)
        s1+=jac*np.sum(W*rho*u*u); s2+=jac*np.sum(W*rho**3)
    kinu=c*c*(1-2*de)**2*s1; kinr=s2/c**2
    E0=energy(de); J=E0-(kinu+pi**2*d*d/3*kinr)/(2*d)
    print('delta',de,'E',round(E0,6),'rho u2',round(kinu,6),'rho3',round(kinr,6),'J',round(J,6),'mass',round(m1,6))
    sys.exit()
c=1/edge(de); tx,tw=leggauss(16); K=0; masses=[]
for th,wt in zip((tx+1)/2,tw/2):
    X,u,rho,ux,rx,W,M,m1=full(de+(1-2*de)*th); masses.append(m1); E=e(M); kap=(E**2).sum(0)
    kin=((rx/(2*np.sqrt(rho))*E+rho**1.5*de_(M))**2).sum(0)
    K+=wt*((c*(1-2*de))**2/(2*h)*np.sum(W*rho*u*u*kap)+h/2/c**2*np.sum(W*kin)+.5*(1-2*de)*np.sum(W*rho*ux*kap))
def ends(t):
    X,u,rho,ux,rx,W,M,m1=full(t); x=np.sin(ph); r=np.cos(ph)                             # x/X, after dilation the support is [0,1]
    E=e(M); G=E.T@E; one=(E**2).sum(0); m=W*rho
    lr=np.log(np.abs(r[:,None]-r[None,:])+np.eye(len(r))); two=one[:,None]*one[None,:]-G**2
    LF=.5*np.einsum('i,j,ij,ij',m,m,two,lr)+np.sum(m*one*np.log(r))
    dens=rho/c                                                                          # density after dilation
    idx=np.meshgrid(*[np.arange(len(m))]*N,indexing='ij'); S=np.stack([i.ravel() for i in idx],1)
    dt=np.linalg.det(np.transpose(E[:,S],(1,0,2)))**2; ww=np.prod(m[S],1); q=dt*np.prod(dens[S],1)
    norm=np.sum(ww*dt)/factorial(N); ent=np.sum(ww*dt*np.log(q+1e-300))/factorial(N); return LF,ent,norm
L0,_,_=ends(de); L1,ent,norm=ends(1-de)
rhs=L1+L0-ent-K
mp.mp.dps=40
def H(j,l):
    F=lambda a,bb:mp.cos(a)**(j+2)*mp.cos(bb)**(l+2)*(mp.exp(-(mp.sin(a)-mp.sin(bb))**2/(2*h))+mp.exp(-(mp.sin(a)+mp.sin(bb))**2/(2*h)))*2/mp.sqrt(2*mp.pi*h)
    return sum(wa*wb*F(a,bb) for a,wa in GL for bb,wb in GL)
xs,ws=leggauss(40); GL=[]
for x0,w0 in zip(xs,ws):
    z=mp.mpf(x0)
    for _ in range(3): z-=mp.legendre(40,z)*(z*z-1)/(40*(z*mp.legendre(40,z)-mp.legendre(39,z)))
    dp=40*(z*mp.legendre(40,z)-mp.legendre(39,z))/(z*z-1); GL.append(((z+1)*mp.pi/4,2/((1-z*z)*dp*dp)*mp.pi/4))
Hm=mp.matrix(N,N)
for j in range(N):
    for l in range(j,N): Hm[j,l]=Hm[l,j]=H(j,l)
lhs=float(mp.log(mp.det(Hm)/2**N))
print(f'tau2={T} N={N} n={n} delta={de}: left {lhs:.6f} right {rhs:.6f} difference {lhs-rhs:.6f} per N^2 {(lhs-rhs)/N**2:.4f} | mass {min(masses):.6f}..{max(masses):.6f} norm {norm:.5f}  {"ok" if lhs>rhs else "BAD"}')
