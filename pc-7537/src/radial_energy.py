# Second variation of the mass in the SU(2)xU(1)-invariant sector, U(1)^3 theory, g=1, fixed fluxes.
# metric -N^2dt^2+h^2dr^2+a^2/4(s1^2+s2^2)+b^2/4(s3+Om dt)^2, A_i=al_i s3+.., A_t,Om eliminated (Routhian).
import sys, numpy as np, sympy as sp, scipy.linalg as sl
q1,q2=float(sys.argv[1]),float(sys.argv[2]); q3=q1*q2/(q1*q2-q1-q2); assert q3>0
q=[q1,q2,q3]; a0=q1*q2*q3; a1=q1*q2+q1*q3+q2*q3; a2=sum(q)
names='N a b h l1 l2 A1 A2 A3'.split(); u=sp.symbols(names); d=sp.symbols([n+'p' for n in names])
N,a,b,h,l1,l2,*al=u; Np,ap,bp,hp,l1p,l2p,*alp=d
l=[l1,l2,-l1-l2]; lp=[l1p,l2p,-l1p-l2p]; X=[sp.exp(t) for t in l]
al0=[sp.Rational(1,2)/sp.Float(t,40) for t in q]
c=[al0[1]*al0[2],al0[0]*al0[2],al0[0]*al0[1]]
p=[8*(al[1]*al[2]-c[0]),8*(al[0]*al[2]-c[1]),8*(al[0]*al[1]-c[2])]
G=lambda v:v[0]*v[1]*v[2]-sum(ci*vi for ci,vi in zip(c,v))
j=8*(G(al)-G(al0)); s=N*h*a**2*b
R=2/h*(Np*(2*a*ap*b+a**2*bp)+N*(ap**2*b+2*a*ap*bp))+s*(8/a**2-2*b**2/a**4)
R+=s*sum(-(4*alp[i]**2/(h**2*b**2)+16*al[i]**2/a**4)/(2*X[i]**2)-lp[i]**2/(2*h**2)+4/X[i] for i in range(3))
R-=sum(N*h*p[i]**2*X[i]**2/(2*a**2*b) for i in range(3))+2*N*h*j**2/(a**2*b**3)
v=list(u)+list(d); grad=[sp.diff(R,t) for t in v]
fg=sp.lambdify(v,grad,'numpy'); fh=sp.lambdify(v,[[sp.diff(x,t) for t in v] for x in grad],'numpy')
# background as functions of r
r=sp.symbols('r',positive=True); y=a0*r**2
H=a0*sp.prod([1+y/t for t in q]); H=sp.expand((y+q1)*(y+q2)*(y+q3))
W=y**2+(a2+a0)*y+a1; B=y**2+a2*y+a1; Xb=[H**sp.Rational(1,3)/(y+t) for t in q]
bg=[sp.sqrt(H**sp.Rational(1,3)*W/(a0*B)),sp.sqrt(H**sp.Rational(1,3)/a0),sp.sqrt(r**2*B/H**sp.Rational(2,3)),
    sp.sqrt(H**sp.Rational(1,3)*a0/W),sp.log(Xb[0]),sp.log(Xb[1])]+[1/(2*(y+t)) for t in q]
fb=sp.lambdify(r,bg+[sp.diff(t,r) for t in bg],'numpy')
el=[]
import mpmath as mp
mp.mp.dps=30
fbm=sp.lambdify(r,bg+[sp.diff(t,r) for t in bg],'mpmath'); fgm=sp.lambdify(v,grad,'mpmath')
for rv in (mp.mpf('0.4'),mp.mpf('1.1')):
    out=[]
    for f in range(9):
        t1=fgm(*fbm(rv))[f]; t2=mp.diff(lambda x:fgm(*fbm(x))[9+f],rv)
        out.append(float((t1-t2)/(abs(t1)+abs(t2)+mp.mpf(10)**-20)))
    print('EL residual N a b h l1 l2 A1 A2 A3:',' '.join('%.1e'%t for t in out))
def run(n,nq=400):
    x,w=np.polynomial.legendre.leggauss(nq); z=(x+1)/2; w=w/2       # z=y/(1+y)
    yy=z/(1-z); rr=np.sqrt(yy/a0); dzdr=2*a0*rr*(1-z)**2; wr=w/dzdr
    one=np.ones(nq); V=np.array([t*one for t in fb(rr)])
    g=np.array([t*one for t in fg(*V)]); Hs=np.array([[t*one for t in row] for row in fh(*V)])
    P=np.array([np.polynomial.legendre.Legendre.basis(k)(x) for k in range(n+8)]); dP=np.array([2*np.polynomial.legendre.Legendre.basis(k).deriv()(x) for k in range(n+8)])
    cols=[]  # each: 18 x nq array of (field,deriv)
    def add(f,env,denv,mult,nb=None):
        for k in range(nb or n):
            e=env*P[k]; de=(denv*P[k]+env*dP[k])*dzdr; C=np.zeros((18,nq))
            C[f]=V[f]*e if mult else e; C[9+f]=(V[9+f]*e+V[f]*de) if mult else de; cols.append(C)
    o=1-z
    add(1,o**2,-2*o,True); add(3,z*o**2,o**2-2*z*o,True,n+8)     # da/a, dh/h (dh=0 at bolt), gauge db=0
    add(4,o,-one,False); add(5,o,-one,False)
    for f in (6,7,8): add(f,z*o,1-2*z,False)
    C=np.array(cols); M=len(cols); N0=fb(1e-9)[0]; aa=fb(1e-9)[1]
    a_at0=np.zeros(M); a_at0[:n]=[aa*(-1)**k for k in range(n)]
    first=np.einsum('mfq,fq,q->m',C,g,wr)+4*N0*aa*a_at0
    scale=np.einsum('mfq,fq,q->m',abs(C),abs(g),wr)
    HC=np.einsum('fgq,mgq->mfq',Hs,C)
    Q=-np.einsum('mfq,kfq,q->mk',C,HC,wr)-4*N0*np.outer(a_at0,a_at0)
    # r^4 sum(dl_i^2) at infinity, dl=(1-z)*e, y(1-z)->1, r^4=y^2/a0^2; area factor a^2 b N/h -> a0-dependent, taken numerically
    zz=1-1e-7; yb=zz/(1-zz); Vb=fb(np.sqrt(yb/a0)); rho=Vb[0]*Vb[1]**2*Vb[2]/Vb[3]*Vb[11]/Vb[2]/yb**2
    L1=np.zeros(M); L2=np.zeros(M); L1[2*n+8:3*n+8]=1; L2[3*n+8:4*n+8]=1; L3=-L1-L2
    Q+=2*rho*sum(np.outer(t,t) for t in (L1,L2,L3))
    nt=n+16; T=[]
    for k in range(nt):
        Pk=np.polynomial.legendre.Legendre.basis(k); e=Pk(x); de=2*Pk.deriv()(x)*dzdr
        row=np.einsum('mq,q,q->m',HC[:,0],e,wr)+np.einsum('mq,q,q->m',HC[:,9],de,wr)+4*aa*a_at0*(-1)**k
        T.append(row)
    T=np.array(T)
    # solve the constraint for dh in terms of the other six functions (least squares)
    ih=np.arange(n,2*n+8); io=np.r_[np.arange(n),np.arange(2*n+8,M)]
    S=-np.linalg.lstsq(T[:,ih],T[:,io],rcond=1e-12)[0]
    res=np.abs(T[:,ih]@S+T[:,io]).max()/np.abs(T[:,io]).max()
    Z=np.zeros((M,len(io))); Z[io,np.arange(len(io))]=1; Z[ih]=S
    K=Z.T@Q@Z; K=(K+K.T)/2
    # positive reference norm: weighted L2 of the six free functions (kinetic-type weight)
    wt=V[3]*V[1]**2*V[2]/V[0]; D=np.zeros_like(K)
    for b_,f in enumerate([1,4,5,6,7,8]):
        sl_=slice(b_*n,(b_+1)*n); F=C[io][sl_,f]/(V[1] if f==1 else one)
        m=wt if f<6 else wt/V[2]**2
        D[sl_,sl_]=np.einsum('mq,kq,q->mk',F,F,wr*m)
    ev=sl.eigh(K,D,eigvals_only=True)
    print(f'q={q1:.2f},{q2:.2f},{q3:.2f} n={n} constraint res={res:.1e} negatives={(ev<-1e-7).sum()} lowest',np.round(ev[:6],5))
for n in (6,9,12,15): run(n)
