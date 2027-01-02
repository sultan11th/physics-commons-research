#!/usr/bin/env python3
"""Numerical and exact tests of consequences of the theorems in proof.md.
Run: python3 -I verify.py   (numpy, scipy, mpmath, sympy). About one minute on one core.
Optional: part names (A C1 C2 C3 E F G H I) run only these parts, without the CLAIM lines.
A line CLAIM n: PASS says that the listed tests passed. The claims themselves rest on the written proof."""
import sys, time
import numpy as np, mpmath as mp, sympy as sp
from scipy.special import hyp1f1, lpmv, gamma
from scipy.linalg import solve_banded
PARTS=set(sys.argv[1:]) or set('A C1 C2 C3 E F G H I'.split()); FULL=len(sys.argv)==1; T0=time.time(); rng=np.random.default_rng(3130); ok={}
def rec(n,name,cond,info=''):
    ok.setdefault(n,[]).append(bool(cond)); print(f"  [{n}] {'ok  ' if cond else 'FAIL'} {name} {info}",flush=True)

# ---------------------------------------------------------------- velocity covariance
# cut-off spectrum |k|^(-d-xi) exp(-k^2).  Increment covariance LL (longitudinal), NN (transverse), normalised so that
# LL -> (d-1) r^xi and NN -> (d-1+xi) r^xi at large r.
def M1(a,b,z):                                   # 1F1(a;b;-z)-1 , z>=0
    z=np.asarray(z,float); out=np.empty_like(z); big=z>60; s=z<1e-4
    m=~big&~s; out[m]=hyp1f1(a,b,-z[m])-1
    zs=z[s]; out[s]=-a/b*zs*(1-(a+1)/(b+1)*zs/2)
    zb=z[big]; t=np.ones_like(zb); S=t.copy()
    for k in range(8): t=t*(a+k)*(a-b+1+k)/((k+1)*zb); S=S+t
    out[big]=gamma(b)/gamma(b-a)*zb**(-a)*S-1
    return out
def cov(r,xi,d):
    z=np.asarray(r,float)**2/4; K=gamma(d/2+1)/gamma(d/2+1+xi/2)/4**(xi/2)/d
    LL=(d-1)/d*M1(-xi/2,d/2+1,z); g=M1(-xi/2,d/2,z)
    return LL/K, (g-LL/(d-1))/K
def cov0(r,xi,d): r=np.asarray(r,float); return (d-1)*r**xi,(d-1+xi)*r**xi
def zeta2(l,xi,d): b=d-2+xi; return (-b+np.sqrt(b*b+4*l*(l+d-2)*(d-1+xi)/(d-1)))/2

# ---------------------------------------------------------------- part A: the form A (claim 1)
def formA(x,xi,d,reg,kap):                       # matrix of A on gradients (a_1..a_N), sum a_n=0
    N=len(x); M=np.zeros((N*d,N*d))
    for n in range(N):
        for m in range(n):
            r=x[n]-x[m]; R=np.linalg.norm(r); u=r/R
            L,T=(cov if reg else cov0)(np.array([R]),xi,d); D=T[0]*np.eye(d)+(L[0]-T[0])*np.outer(u,u)
            M[n*d:n*d+d,m*d:m*d+d]=M[m*d:m*d+d,n*d:n*d+d]=-D/2
    Q=np.linalg.svd(np.ones((1,N)))[2][1:]        # orthonormal basis of the sum-zero vectors
    B=np.kron(Q,np.eye(d)); return B@M@B.T+(kap*np.eye((N-1)*d) if reg else 0)
def partA():
  lo=1e9; dif=0; low2=1e9
  for N,d in((2,2),(3,2),(4,2),(3,3),(4,3)):
      for xi in(.3,1.,1.7):
          for _ in range(250):
              x=rng.normal(size=(N,d))*10**rng.uniform(-1,2)
              if rng.random()<.5: x[1]=x[0]+rng.normal(size=d)*10**rng.uniform(-2,0)
              rho=min(np.linalg.norm(x[i]-x[j]) for i in range(N) for j in range(i))
              A0=formA(x,xi,d,False,0); kap=.3; A1=formA(x,xi,d,True,kap)
              lo=min(lo,np.linalg.eigvalsh(A0)[0]/rho**xi)
              C=np.abs(np.linalg.eigvalsh(A1-A0)).max(); dif=max(dif,C)
              C1=6*N; lam=min(1,kap/(2*C1)); low2=min(low2,np.linalg.eigvalsh(A1-lam*A0-kap/2*np.eye(len(A0)))[0])
  rec(1,'A >= c rho^xi on 3750 random configurations',lo>1e-3,f'min ratio {lo:.4f}')
  rec(1,'A^1-A stays bounded, A^1 >= lam A + kappa/2',dif<24 and low2>-1e-7,f'max {dif:.3f}, min eig {low2:.2e}')
  # N=2, exact: every zero mode heads an infinite free tower r^(zeta+k(2-xi)) Y_l
  z,k=sp.symbols('z k',positive=True); good=True
  for d in(2,3,4):
      for xi in(sp.Rational(1,3),sp.Integer(1),sp.Rational(7,4)):
          for l in range(0,7):
              b=d-2+xi; ze=(-b+sp.sqrt(b*b+sp.Rational(4*l*(l+d-2))*(d-1+xi)/(d-1)))/2
              p=lambda y:(d-1)*y*(y+b)-(d-1+xi)*l*(l+d-2)
              good&=sp.simplify(p(ze))==0 and all(sp.N(p(ze+j*(2-xi)),30)>1e-9 for j in range(1,8))
  rec(1,'N=2: M r^zeta Y_l = 0 exactly and M is onto along each tower',good)
if 'A' in PARTS: partA()

# ---------------------------------------------------------------- part B: N=2 crossover (claim 2)
def riccati2(l,xi,d,kap,R1,h=.01,R0=1e-3):       # phi'=G phi in log r for the regular solution of M^1
    f=lambda t,S:(lambda r,c:l*(l+d-2)*(c[1]+2*kap)-(d-2)*S-S*S/(c[0]+2*kap))(np.exp(t),cov(np.exp(t),xi,d))
    t=np.log(R0); S=l*2*kap; n=int((np.log(R1)-t)/h)
    for _ in range(n):
        a=f(t,S);b_=f(t+h/2,S+h/2*a);c=f(t+h/2,S+h/2*b_);e=f(t+h,S+h*c); S=S+h/6*(a+2*b_+2*c+e); t+=h
    return S/(cov(np.exp(t),xi,d)[0]+2*kap)
worst=0
for d in(2,3) if 'A' in PARTS else():
    for xi in(.5,1.,1.5):
        for l in(1,2,4): worst=max(worst,abs(float(riccati2(l,xi,d,.1,10**(8/min(xi,1.))))-zeta2(l,xi,d)))
if 'A' in PARTS: rec(2,'N=2: smooth regular solutions grow with the zero-mode degree (18 cases)',worst<2e-6,f'max error {worst:.1e}')

# ---------------------------------------------------------------- part C: N=3, d=2, symmetric scalar sector
# The shape sphere S^3/SO(2) is S^2 (Hopf map). S_3 rotates the azimuth by 120 degrees.
# In dimension d the invariant measure of the shape is |cos|^(d-2) times the one for d=2, and all gradients of invariant
# functions lie in the plane of the three points, so only the in-plane block of A is needed.
def setup(J,nt=40,nf=72,d=2):
    c,w=np.polynomial.legendre.leggauss(nt); w=w*np.abs(c)**(d-2); f=(np.arange(nf)+.37)*2*np.pi/nf
    C,F=[q.ravel() for q in np.meshgrid(c,f,indexing='ij')]; W=np.repeat(w,nf)*2*np.pi/nf; S=np.sqrt(1-C*C)
    a=(1+S*np.cos(F))/2; x=np.stack([np.sqrt(a),0*a],1); y=np.stack([S*np.sin(F),C],1)/(2*np.sqrt(a))[:,None]
    X=np.concatenate([x,y],1); P=lambda g:g-(g*X).sum(1)[:,None]*X
    g1=P(np.concatenate([2*x,-2*y],1)); g2=P(np.concatenate([2*y,2*x],1)); g3=P(2*np.stack([y[:,1],-y[:,0],-x[:,1],x[:,0]],1))
    gF=(np.cos(F)[:,None]*g2-np.sin(F)[:,None]*g1)/S[:,None]; Y=[];G=[];js=[]
    for j in range(J+1):
        for m in range(j%2*3,j+1,6):
            p=lpmv(m,j,C); dp=(j*C*p-(j+m)*(lpmv(m,j-1,C) if j else 0*C))/(C*C-1)
            v=p*np.cos(m*F); g=(dp*np.cos(m*F))[:,None]*g3-(m*p*np.sin(m*F))[:,None]*gF
            n=np.sqrt((W*v*v).sum()); Y.append(v/n); G.append(g/n); js.append(2*j)
    return X,W,np.array(Y),np.array(G),np.array(js,float)
Rm=np.array([[1/2**.5,1/6**.5],[-1/2**.5,1/6**.5],[0,-2/6**.5]])
def abc(S,s,xi,kap,reg,d=2,Rm=Rm):                          # angular matrices of A at radius s (reg) or of r^(-xi)A (ideal)
    X,W,Y,G,_=S; k=X.shape[1]; pos=np.einsum('na,qai->qni',Rm,X.reshape(-1,k//2,2))*s; A=np.zeros((len(X),k,k)); I=np.eye(2)
    for n,m in((i,j) for j in range(len(Rm)) for i in range(j)):
        r=pos[:,n]-pos[:,m]; rr=np.sqrt((r*r).sum(1)); L,T=(cov if reg else cov0)(rr,xi,d); u=r/rr[:,None]
        D=T[:,None,None]*I+(L-T)[:,None,None]*u[:,:,None]*u[:,None,:]; K=-np.outer(Rm[n],Rm[m]); K=(K+K.T)/2
        A+=np.einsum('ab,qij->qaibj',K,D).reshape(-1,k,k)
    if reg: A+=kap*np.eye(k)
    AX=np.einsum('qij,qj->qi',A,X); AG=np.einsum('qij,kqj->kqi',A,G)
    return ((Y*(W*(AX*X).sum(1)))@Y.T, (Y*W)@(AG*X).sum(2).T, np.einsum('q,iqk,jqk->ij',W,G,AG))
def pencil(S,xi,d=2,Rm=Rm):                                 # homogeneous zero modes of the ideal operator: r^z phi
    a,b,c=abc(S,1.,xi,0,False,d,Rm); n=len(a); q=(len(Rm)-1)*d-2+xi; ai=np.linalg.inv(a)
    w,v=np.linalg.eig(np.block([[np.zeros((n,n)),np.eye(n)],[-ai@(q*b-c),-ai@(b-b.T+q*a)]]))
    keep=w.real>-1e-6; w=w[keep]; v=v[:n,keep]; o=np.argsort(w.real); return w[o],v[:,o]
def cocycle(S,xi,kap,R1,h=.04,R0=1e-2,d=2,Rm=Rm):           # step matrices of the regular solutions of M^1, phi(r_{n+1})=E_n phi(r_n)
    js=S[4]; n=int(np.log(R1/R0)/h); D2=(len(Rm)-1)*d-2; k=abc(S,R0,xi,kap,True,d,Rm); E=[]; I=np.eye(len(k[0]))
    f=lambda St,k:k[2]-D2*St-(St-k[1].T)@np.linalg.solve(k[0],St-k[1]); g=lambda St,k:np.linalg.solve(k[0],St-k[1])
    if js is not None: St=k[0]@np.diag(js)
    else:                                         # regular solution near 0: stable fixed point of the frozen equation
        St=5*I
        for i in range(1500): a=f(St,k); b=f(St+.005*a,k); St=St+.01*b
    for i in range(n):
        k1=abc(S,R0*np.exp((i+.5)*h),xi,kap,True,d,Rm); k2=abc(S,R0*np.exp((i+1)*h),xi,kap,True,d,Rm)
        a=f(St,k);A=g(St,k); s=St+h/2*a; b=f(s,k1);B=g(s,k1)@(I+h/2*A); s=St+h/2*b; c=f(s,k1);C=g(s,k1)@(I+h/2*B)
        s=St+h*c; e_=f(s,k2); D=g(s,k2)@(I+h*C)
        E.append(I+h/6*(A+2*B+2*C+D)); St=St+h/6*(a+2*b+2*c+e_); St=(St+St.T)/2; k=k2
    return E,g(St,k)
S=setup(8); res={}
for part,xi,kap,R1 in(('C1',.5,.2,1e10),('C2',1.,.2,1e6),('C3',1.5,.05,1e5)):
    if part not in PARTS: continue
    w,v=pencil(S,xi); E,Gm=cocycle(S,xi,kap,R1); g=np.sort_complex(np.linalg.eigvals(Gm)); K=6
    err=np.abs(g[:K]-w[:K]).max(); res[xi]=(E,w,v,Gm); print('    xi',xi,'zero modes',np.round(w[:K].real,4),'growth',np.round(g[:K].real,4))
    rec(2,f'N=3, xi={xi}: regular solutions of the smooth theory grow with the zero-mode degrees',err<2e-3,f'max error {err:.1e} over {K} modes')
    bad=pencil(S,xi+.1)[0]; rec(2,'negative control: degrees for xi+0.1 are rejected',not np.abs(g[:K]-bad[:K]).max()<2e-3)

# ---------------------------------------------------------------- part D: local operators for N=3 (claim 3)
# Stationary solutions phi(r) of M^eps with data g at r=1. Jets at 0 <-> phi(R0 eps). The operator P_eps is built ONLY from
# the smooth theory (entire solutions of degree < s), then applied to solutions with arbitrary data.
def partD():
  mp.mp.dps=120; xi=1.; E,w,v,Gm=res[xi]; h=.04; R0=1e-2; n=len(w_:=S[4]); tm=lambda A:mp.matrix(A.tolist())
  Phi=[mp.eye(n)]
  for e in E: Phi.append(tm(e)*Phi[-1])
  ww,Vr=np.linalg.eig(Gm); o=np.argsort(ww.real); ww=ww[o].real; Vr=Vr[:,o].real; Lf=np.linalg.inv(Vr)   # rows: coefficient functionals
  K=4; slow=(Phi[-1]**-1)*tm(Vr[:,:K])   # data at R0 of degree < s solutions
  Jt=mp.matrix(n,1)
  ideal=pencil(S,xi); Li=np.linalg.inv(ideal[1].real); 
  # normalise the two sets of functionals in the same way (value 1 on the same right vectors)
  for a in range(K):
      c=(Lf[a]@ideal[1][:,a].real); Lf[a]/=c
  G0=rng.normal(size=(n,5))*np.array([1/(1+j) for j in S[4]])[:,None]; tab=[]
  for Reps in(1e2,1e3,1e4,1e5):
      m=int(round(np.log(Reps/R0)/h)); Ph=Phi[m]; inv=Ph**-1; errs=[]
      for a in range(1,K):
          rhs=(tm(Lf[a:a+1])*Ph*slow).T                                   # l(w(1/eps .)) for entire w of degree < s
          p=mp.lu_solve(slow[:K,:].T,rhs)                                  # local polynomial: uses K jets only
          val=p.T*(inv*tm(G0))[:K,:]                                       # P_eps applied to arbitrary solutions
          errs.append(max(abs(float(val[0,i])-Li[a]@G0[:,i]) for i in range(5)))
      tab.append(errs); print('    1/eps %.0e'%Reps,'error of lim<P_eps>, operators 1..3:',' '.join('%.1e'%e for e in errs))
  tab=np.array(tab)
  rec(3,'N=3: renormalised local polynomials converge to the zero-mode coefficients',tab[-1].max()<1e-2 and (tab[-1]<tab[0]/20).all())
  a=1; m=int(round(np.log(1e5/R0)/h)); m0=int(round(np.log(1e3/R0)/h))
  def pvec(m,K):return mp.lu_solve(slow[:K,:K].T,(tm(Lf[a:a+1])*Phi[m]*slow[:,:K]).T)
  # scaling of the mixing constants: eps^(-zeta_a) for the minimal choice of s (just above zeta_a). For a larger s the
  # constants may grow up to eps^(-s): the coefficient functional at finite eps also sees higher modes, with a factor eps^xi.
  sl=lambda K:float(mp.log(abs(pvec(m,K)[a]/pvec(m0,K)[a])))/(h*(m-m0)); s2,s4=sl(2),sl(4)
  rec(3,'mixing constant of the minimal choice scales as eps^(-zeta)',abs(s2-w[a].real)<5e-3,f'{s2:.4f} against {w[a].real:.4f}')
  rec(3,'for larger s it stays below eps^(-s)',s4<w[K].real,f'{s4:.4f} < {w[K].real:.4f}')
  wrong=mp.matrix([pvec(m,K)[i]*(1 if i==a else 0) for i in range(K)]); val=(wrong.T*(Phi[m]**-1*tm(G0))[:K,:])
  rec(3,'negative control: one bare monomial without mixing does not converge',max(abs(float(val[0,i])-Li[a]@G0[:,i]) for i in range(5))>1e-2)
if 'C2' in PARTS: partD()

# ---------------------------------------------------------------- part E: exact duality at the smooth end point xi=0 (claim 4)
def duality(N,d,deg):                             # Delta on polynomials of degree deg, k^2 on symbols of degree deg-2, by S_N trace
    D=(N-1)*d; X=sp.symbols('x0:%d'%D)
    from itertools import combinations_with_replacement as cw
    def mon(n):
        L=[]
        for c in cw(range(D),n):
            e=[0]*D
            for i in c:e[i]+=1
            L.append(tuple(e))
        return L
    hi,loo=mon(deg),mon(deg-2); ih={e:i for i,e in enumerate(hi)}
    # quadratic form of the Laplacian in non-orthogonal coordinates y_i=x_i-x_N : sum_i d_i^2 + (sum d_i)^2
    q={}
    for c in range(d):
        for i in range(N-1):
            for j in range(N-1):
                e=[0]*D; e[i*d+c]+=1; e[j*d+c]+=1; q[tuple(e)]=q.get(tuple(e),0)+(2 if i==j else 1)
    from math import factorial,prod
    Lap=sp.zeros(len(loo),len(hi)); Mul=sp.zeros(len(hi),len(loo))
    for b,e in enumerate(loo):
        for f,cf in q.items():
            t=tuple(x+y for x,y in zip(e,f)); Mul[ih[t],b]+=cf
            Lap[b,ih[t]]+=cf*prod(sp.ff(t[i],f[i]) for i in range(D))
    fac=lambda e:prod(factorial(i) for i in e)   # pairing P(d)f(0)
    transpose=all(Mul[i,b]*fac(hi[i])==Lap[b,i]*fac(loo[b]) for i in range(len(hi)) for b in range(len(loo)))
    from sympy.polys.matrices import DomainMatrix
    rL,rM=DomainMatrix.from_Matrix(Lap).to_field().rank(),DomainMatrix.from_Matrix(Mul).to_field().rank()
    return transpose,len(hi)-rL,len(hi)-rM,len(loo)-rL
dd=[duality(N,d,g) for N,d,g in((2,2,4),(2,3,4),(3,2,2),(3,2,4),(3,2,5),(4,2,3))] if 'E' in PARTS else []
if dd: rec(4,'xi=0, exact: descendants are the transpose, primaries = zero modes, M onto',all(t and a==b and c==0 for t,a,b,c in dd),str([a for _,a,_,_ in dd]))
# Dimensions read off the local operators themselves. For each zero mode a take the smallest admissible s. The local polynomial
# that reproduces the coefficient functional of mode a on all entire smooth solutions of degree < s uses a+1 jets. It exists only if the
# jets separate these solutions (multiplicity). Its mixing constants scale as eps^(-zeta), so d = slope - N(2-xi)/2.
def partDim(xi,K=4,h=.04,R0=1e-2):
    mp.mp.dps=280; E,w,v,Gm=res[xi]; n=len(Gm); tm=lambda A:mp.matrix(A.tolist()); Ph=mp.eye(n); m1=len(E); m0=m1-int(np.log(100)/h)
    for i,e in enumerate(E):
        if i==m0: P0=Ph
        if i==int(round(np.log(1/R0)/h)): P1=Ph
        Ph=tm(e)*Ph
    ww,Vr=np.linalg.eig(Gm); o=np.argsort(ww.real); Vr=Vr[:,o].real; Lf=np.linalg.inv(Vr); slow=(Ph**-1)*tm(Vr[:,:K]); D=[]; dets=[]; rank=True
    # Jets in units of eps of a basis of the slow solutions that is orthonormal at r=eps (columns of slow are defined only up to slower modes)
    J=mp.diag([mp.mpf(R0)**(-int(j)) for j in S[4]])*(P1**-1)*mp.qr(P1*slow,mode='skinny')[0]
    for a in range(K):
        dets.append(float(abs(mp.det(J[:a+1,:a+1])))); rank&=dets[-1]>.05
        q=[mp.lu_solve(slow[:a+1,:a+1].T,(tm(Lf[a:a+1])*X*slow[:,:a+1]).T)[a] for X in(P0,Ph)]
        D.append(float(mp.log(abs(q[1]/q[0])))/(h*(m1-m0))-3*(2-xi)/2)
    return np.array(D),-(3*(2-xi)/2-w[:K].real),rank,min(dets)
for xi in res:
    D,mD,rank,dt=partDim(xi); print('    xi',xi,'d from mixing constants',np.round(D,4),' -Delta from zero modes',np.round(mD,4))
    rec(4,f'N=3, xi={xi}: dimensions of four primaries from their mixing constants equal -Delta_a',rank and np.abs(D-mD).max()<2e-3,f'max error {np.abs(D-mD).max():.1e}, smallest jet minor {dt:.1e}')

# ---------------------------------------------------------------- parts G, H: N=3 in d=3 and N=4 in d=2 (claim 2)
def setup4(nq=6000):                              # S_4 x O(2) invariant polynomials in the squared distances, degrees 0, 4, 6 in x
    from itertools import permutations,combinations_with_replacement as cw
    Q=np.array([[1,-1,0,0],[1,1,-2,0],[1,1,1,-3]],float); Q=(Q/np.linalg.norm(Q,axis=1)[:,None]).T
    g=np.random.default_rng(4).normal(size=(nq,6)); X=g/np.linalg.norm(g,axis=1)[:,None]; W=np.full(nq,1/nq)
    ed=[(i,j) for j in range(4) for i in range(j)]; ix={e:k for k,e in enumerate(ed)}; pos=np.einsum('na,qai->qni',Q,X.reshape(-1,3,2))
    r=np.stack([pos[:,i]-pos[:,j] for i,j in ed],1); sq=(r*r).sum(2); ds=np.stack([2*np.einsum('a,qi->qai',Q[i]-Q[j],r[:,k]).reshape(nq,6) for k,(i,j) in enumerate(ed)],1)
    Y=[np.ones(nq)]; G=[np.zeros((nq,6))]; seen=set()
    for deg in(2,3):
        for t in cw(range(6),deg):
            orb={tuple(sorted(ix[tuple(sorted((p[ed[k][0]],p[ed[k][1]])))] for k in t)) for p in permutations(range(4))}
            key=min(orb)
            if key in seen: continue
            seen.add(key); y=0; gr=0
            for o in orb:
                y=y+np.prod(sq[:,o],axis=1)
                for l in range(deg): gr=gr+np.prod(sq[:,o[:l]+o[l+1:]],axis=1)[:,None]*ds[:,o[l]]
            gr=gr-(gr*X).sum(1)[:,None]*X; Y.append(y); G.append(gr)
    Y=np.array(Y); G=np.array(G); n=np.sqrt((W*Y*Y).sum(1)); Y/=n[:,None]; G/=n[:,None,None]
    e,U=np.linalg.eigh((Y*W)@Y.T); keep=e>1e-6; T=(U[:,keep]/np.sqrt(e[keep])).T      # the relation sum |x_ij|^2 = 4|x|^2 is removed
    return X,W,T@Y,np.einsum('ij,jqk->iqk',T,G),None,Q
if 'G' in PARTS:
    S3=setup(7,d=3)[:4]+(None,); w=pencil(S3,1.,3)[0]; g=np.sort_complex(np.linalg.eigvals(cocycle(S3,1.,.2,1e6,d=3)[1]))[:5]; e=np.abs(g-w[:5]).max()
    print('    d=3 zero modes',np.round(w[:5].real,4),'growth',np.round(g.real,4)); rec(2,'N=3, d=3, xi=1: growth equals the zero-mode degrees',e<2e-3,f'max error {e:.1e} over 5 modes')
if 'H' in PARTS:
    S4=setup4(); Q=S4[5]; S4=S4[:5]; w=pencil(S4,1.,2,Q)[0]; g=np.sort_complex(np.linalg.eigvals(cocycle(S4,1.,.2,1e5,d=2,Rm=Q)[1])); K=min(5,len(g)); e=np.abs(g[:K]-w[:K]).max()
    print('    N=4 basis',len(g),'zero modes (truncated model)',np.round(w[:K].real,4),'growth',np.round(g[:K].real,4))
    rec(2,'N=4, d=2, xi=1: growth equals the zero-mode degrees of the truncated model',e<2e-3,f'max error {e:.1e} over {K} modes')

# ---------------------------------------------------------------- part I: decaying state, N=2: primary theta^2 and its first descendant (claim 4)
# Ideal solution C=t^(-d/g) exp(-r^g/((d-1)g^2 t)), g=2-xi. The smooth theory starts from it at t=1 and is evolved to t=2.
# Local operators: theta^2, and eps^xi kappa times the Laplacian jet (the dissipation). The second must tend to d/dt of the first,
# which is also d(d-1)g times the coefficient of r^g, a slow mode and not a zero mode.
def decay(eps,xi,d,kap=.1,n=3000,nt=600):
    g=2-xi; t=np.linspace(np.log(eps*1e-2),np.log(60**(1/g)*(4*(d-1)*g*g)**(1/g)),n); h=t[1]-t[0]; r=np.exp(t); mid=np.exp(t[:-1]+h/2)
    L=mid**(d-2)*eps**xi*(cov(mid/eps,xi,d)[0]+2*kap)/h; V=r**d*h; V[0]=np.exp(d*(t[0]+h/2))/d; dt=1/nt; C=np.exp(-r**g/((d-1)*g*g))
    lo=np.zeros(n); up=np.zeros(n); di=np.zeros(n); up[1:]=L; lo[:-1]=L; di[:-1]-=L; di[1:]-=L
    def step(C,a): return solve_banded((1,1),np.array([-a*up,V-a*di,-a*lo]),V*C)
    al=1-1/2**.5                                   # L-stable second-order scheme (SDIRK2)
    op=lambda C:(di*C+np.append(up[1:]*C[1:],0)+np.insert(lo[:-1]*C[:-1],0,0))/V
    for _ in range(nt):
        k1=op(step(C,al*dt)); k2=op(step(C+(1-al)*dt*k1,al*dt)); C=C+dt*((1-al)*k1+al*k2)
    def q(c): k=np.searchsorted(r,c*eps); return r[k]**2,2*d*(C[k]-C[0])/(r[k]**2-r[0]**2)
    (r1,l1),(r2,l2)=q(.2),q(.4); lap=(r2*l1-r1*l2)/(r2-r1)   # Laplacian at 0 of a smooth even function, extrapolated to r=0
    return C[0],2*kap*eps**xi*lap
if 'I' in PARTS:
    for xi,d in((1.,2),(1.3,3)):
        g=2-xi; A=2**(-d/g); B=-d/g*A/2; out=[]
        for eps in(1e-2,1e-3,1e-4): a,b=decay(eps,xi,d); out.append((a/A-1,b/B-1))
        print('    xi',xi,'d',d,'relative errors (theta^2, dissipation) for eps=1e-2..1e-4:',' '.join('(%.1e,%.1e)'%q for q in out))
        rec(4,f'N=2, d={d}, xi={xi}: the dissipation operator tends to d/dt of theta^2, the first descendant',max(map(abs,out[-1]))<2e-2 and abs(out[-1][1])<abs(out[0][1]))

# ---------------------------------------------------------------- part F: forced stationary state, N=2, d=2, l=2 (claim 5)
def forced(eps,xi,kap,l=2,d=2,n=60001):           # M^eps C = -r^2 exp(-r^2), finite differences in log r
    t=np.linspace(np.log(eps*1e-3),np.log(60.),n); h=t[1]-t[0]; r=np.exp(t); mid=np.exp(t[:-1]+h/2)
    f=lambda q:tuple(eps**xi*(c+2*kap) for c in cov(q/eps,xi,d)); Lm=mid**(d-2)*f(mid)[0]/h**2; Nn=f(r)[1]
    di=np.zeros(n);up=np.zeros(n);dn=np.zeros(n);rh=np.zeros(n)
    di[1:-1]=-(Lm[1:]+Lm[:-1])-l*(l+d-2)*Nn[1:-1]*r[1:-1]**(d-2); up[2:]=Lm[1:]; dn[:-2]=Lm[:-1]; rh[1:-1]=-r[1:-1]**(d+2)*np.exp(-r[1:-1]**2)
    di[0]=1;up[1]=-np.exp(-l*h);di[-1]=1;zm=-(d-2+xi)-zeta2(l,xi,d);dn[-2]=-np.exp(zm*h)
    return r,solve_banded((1,1),np.array([up,di,dn]),rh)
from scipy.integrate import quad
for xi in(.7,1.,1.3) if 'F' in PARTS else():
    kap=.1; ze=zeta2(2,xi,2); zm=-xi-ze; out=[]
    ideal_c=quad(lambda s:s**(3+zm)*np.exp(-s*s),0,np.inf)[0]/(ze-zm)     # coefficient of r^zeta in the ideal stationary state
    # K1: regular solution of M^1 normalised to r^2 at 0 behaves as K1 r^zeta
    t=np.log(1e-3);hh=.01;lg=2*t;S_=4*kap;R=[]
    f=lambda t,S:(lambda c:4*(c[1]+2*kap)-S*S/(c[0]+2*kap))(cov(np.exp(t),xi,2)); G=lambda t,S:S/(cov(np.exp(t),xi,2)[0]+2*kap)
    for i in range(int((np.log(10**(9/min(1,xi)))-t)/hh)):
        a=f(t,S_);b=f(t+hh/2,S_+hh/2*a);c=f(t+hh/2,S_+hh/2*b);e=f(t+hh,S_+hh*c);Sn=S_+hh/6*(a+2*b+2*c+e)
        lg+=hh/6*(G(t,S_)+4*G(t+hh/2,(S_+Sn)/2+hh/8*(a-e))+G(t+hh,Sn));S_=Sn;t+=hh
    K1=float(np.exp(lg-ze*t))
    for eps in(1e-2,1e-3,1e-4,1e-5):
        r,C=forced(eps,xi,kap); out.append(C[0]/r[0]**2*eps**(2-ze)*K1/ideal_c-1)
    print('    xi',xi,'relative error of the operator average for eps=1e-2..1e-5:',' '.join('%.1e'%q for q in out))
    rec(5,f'N=2 forced stationary state, xi={xi}: local second-rank operator converges to the zero-mode coefficient',abs(out[-1])<3e-2 and abs(out[-1])<abs(out[0]))
print(f'time {time.time()-T0:.0f} s')
what={1:'ideal problem: form bounds and towers',2:'crossover: growth of smooth solutions = zero-mode degrees',3:'local operators converge and realise the zero-mode functionals',
      4:'primaries against zero modes, with multiplicity',5:'forced states'}
for n in sorted(ok) if FULL else(): print(f"CLAIM {n}: {'PASS' if all(ok[n]) else 'FAIL'} (tests: {what[n]}. The claim rests on proof.md)")
sys.exit(0 if all(all(x) for x in ok.values()) else 1)
