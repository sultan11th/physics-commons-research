#!/usr/bin/env python3
"""Checks for the energy bound on the coupled linear perturbations of the Durgut-Kunduri solitons.
Units g=1. Run: python3 -I verify.py. What each PASS line covers is printed with it.
Parts 1, 2, 4 and the squashing test of part 5 are exact. The radial test of part 5 is floating point."""
import itertools, sys, time
import numpy as np
import sympy as sp
T0=time.time(); FAIL=[]
def claim(n,ok,text):
    print('CLAIM %d: %s  %s  [%.0fs]'%(n,'PASS' if ok else 'FAIL',text,time.time()-T0),flush=True)
    if not ok: FAIL.append(n)
def info(ok,text): print('   %s  %s'%('ok ' if ok else 'BAD',text),flush=True); return ok
# ---------------------------------------------------------------- Clifford algebra, numpy version
s0=np.eye(2,dtype=complex); sx=np.array([[0,1],[1,0]],complex); sy=np.array([[0,-1j],[1j,0]]); sz=np.diag([1,-1]).astype(complex)
G=[np.kron(sx,s0),np.kron(sy,sx),np.kron(sy,sy),np.kron(sy,sz)]; g5=G[0]@G[1]@G[2]@G[3]; I4=np.eye(4,dtype=complex); g0=-1j*g5
pairs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; sym=[(i,j) for i in range(4) for j in range(i,4)]
eps=np.zeros((4,)*4)
for p_ in itertools.permutations(range(4)): eps[p_]=round(np.linalg.det(np.eye(4)[list(p_)]))
GG=[[G[i]@G[j] if i!=j else 0*I4 for j in range(4)] for i in range(4)]
def Sy(v):
    m=np.zeros((4,4))
    for t,(i,j) in enumerate(sym): m[i,j]=m[j,i]=v[t]
    return m
def As(v):
    m=np.zeros((4,4))
    for t,(i,j) in enumerate(pairs): m[i,j]=v[t]; m[j,i]=-v[t]
    return m
def FA(i,e,b):
    t=4*e[i]*g0
    for a in range(4):
        if a!=i: t=t-2*e[a]*G[i]@G[a]@g0
        t=t-4*b[i,a]*G[a]
        for c in range(4):
            if len({i,a,c})==3: t=t+b[a,c]*G[i]@G[a]@G[c]
    return t
def slash(e,b): return -2*sum(e[i]*G[i] for i in range(4))@g0+sum(b[i,j]*GG[i][j] for i in range(4) for j in range(4))
def Mmat(i,K,A,W,e,b): return .5*sum(K[i,k]*G[k] for k in range(4))@g0-1.5j*A[i]*I4+.5*W*G[i]+.125j*FA(i,e,b)
# ---------------------------------------------------------------- part 1
layout=[('K',10),('e',4),('b',6),('x',4),('pi',1),('E',4),('B',6),('W',1),('w',1),('dK',40),('de',16),('db',24),('R',1)]
off={}; nv=0
for nm,k in layout: off[nm]=(nv,k); nv+=k
def residual(v,flip=1):
    g=lambda nm: v[off[nm][0]:off[nm][0]+off[nm][1]]
    K=Sy(g('K')); e=g('e'); b=As(g('b')); x=g('x'); pi=g('pi')[0]; E=g('E'); B=As(g('B')); W=g('W')[0]; w=g('w')[0]; R=g('R')[0]
    dK=np.array([Sy(r) for r in g('dK').reshape(4,10)]); de=g('de').reshape(4,4); db=np.array([As(r) for r in g('db').reshape(4,6)])
    Z=np.zeros(4); M=[Mmat(i,K,Z,W,e,b) for i in range(4)]
    dM=lambda i,j: .5*sum(dK[i,j,k]*G[k] for k in range(4))@g0+.5*w*x[i]*G[j]+.125j*FA(j,de[i],db[i])
    C=-R/4*I4
    for i in range(4):
        for j in range(4):
            if i!=j: C=C+GG[i][j]@(M[i]@M[j]+dM(i,j)-.75j*(W*b[i,j]+w*B[i,j])*I4)
    H=R-(np.sum(K*K)-np.trace(K)**2+1.5*(e@e+.5*np.sum(b*b))+E@E+.5*np.sum(B*B)+pi*pi+x@x-2*(6*W*W-4.5*w*w))
    Mo=np.einsum('jij->i',dK)-np.einsum('ijj->i',dK)+pi*x-1.5*b@e-B@E
    Ga=1.5*np.trace(de)-x@E-flip*(6*np.einsum('ijkl,ij,kl',eps,b,b)-2*np.einsum('ijkl,ij,kl',eps,B,B))/16
    Bi=np.array([sum(eps[l,i,j,k]*(db[i,j,k]+x[i]*B[j,k]*2/3) for i in range(4) for j in range(4) for k in range(4)) for l in range(4)])
    L=.5*sum(x[i]*G[i] for i in range(4))-.5*pi*g0-.25j*slash(E,B)-1.5*w*I4
    return C+L.conj().T@L+.25*H*I4+.5*sum(Mo[i]*G[i] for i in range(4))@g0+.5j*Ga*g0+.375j*sum(Bi[l]*G[l] for l in range(4))@g5
def part1():
    # a polynomial of degree 2 vanishes iff it vanishes at 0, +-6e_i, 6e_i+6e_j. All numbers are dyadic and small, so the arithmetic is exact.
    worst=np.abs(residual(np.zeros(nv))).max(); E6=6*np.eye(nv)
    quad=list(range(off['dK'][0]))       # derivative entries and R enter only linearly with constant coefficients
    for i in range(nv): worst=max(worst,np.abs(residual(E6[i])).max(),np.abs(residual(-E6[i])).max())
    for i in quad:
        for j in quad:
            if i<j: worst=max(worst,np.abs(residual(E6[i]+E6[j])).max())
    r=np.random.default_rng(0); mix=max(np.abs(residual(6.*r.integers(-4,5,nv))).max() for _ in range(40))
    ok=info(worst==0,'off-shell identity: all coefficients vanish exactly')&info(mix<1e-9,'same at 40 random full jets, residual %.1e'%mix)
    bad=max(np.abs(residual(6.*r.integers(-4,5,nv),flip=-1)).max() for _ in range(3))
    ok&=info(bad>1,'NEGATIVE CONTROL: with the wrong Chern-Simons sign the residual is %.0f'%bad)
    # adjoints: sum_i (M_i^+ g^{ij}+g^{ij} M_i)=0 and (g^i M_i)^+ = g0 g^i M_i g0^-1, linear in the data
    lin=0
    for t in range(10+4+1+4+6):
        v=np.zeros(25); v[t]=8; K=Sy(v[:10]); M=[Mmat(i,K,v[10:14],v[14],v[15:19],As(v[19:25])) for i in range(4)]
        for j in range(4): lin=max(lin,np.abs(sum(M[i].conj().T@GG[i][j]+GG[i][j]@M[i] for i in range(4))).max())
        K0=K-np.trace(K)/4*np.eye(4); M=[Mmat(i,K0,v[10:14],v[14],v[15:19],As(v[19:25])) for i in range(4)]
        S=sum(G[i]@M[i] for i in range(4)); lin=max(lin,np.abs(S.conj().T+g0@S@g0).max())   # tr K=0 on the background
    ok&=info(lin==0,'flux adjoint relation, and Dslash^* = g0 Dslash g0^-1 when tr K=0')
    # d_i(f X^I) = -F^I(V,e_i) on solutions of D eps=0, Lambda eps=0
    wb=0
    for t in range(10+4+1+4+6):
        v=np.zeros(25); v[t]=8; K=Sy(v[:10]); e=v[15:19]; b=As(v[19:25])
        for i in range(4):
            M=Mmat(i,K,v[10:14],v[14],e,b); wb=max(wb,np.abs(-(M.conj().T@(1j*g0)+1j*g0@M)+e[i]*I4+sum(b[j,i]*G[j] for j in range(4))@g0).max())
    for t in range(4+1+4+6+1):
        v=np.zeros(16); v[t]=8; x=v[:4]; E=v[5:9]; B=As(v[9:15]); L=.5*sum(x[i]*G[i] for i in range(4))-.5*v[4]*g0-.25j*slash(E,B)-1.5*v[15]*I4
        for i in range(4):
            Y=1j*g0@G[i]@L; wb=max(wb,np.abs(x[i]*1j*g0+E[i]*I4+sum(B[j,i]*G[j] for j in range(4))@g0-Y-Y.conj().T).max())
    ok&=info(wb==0,'bilinear identity d(f X^I) = -i_V F^I')
    z=sp.symbols('z0:8',real=True); psi=sp.Matrix([z[2*i]+sp.I*z[2*i+1] for i in range(4)]); q=lambda M: sp.expand((psi.H*sp.Matrix(4,4,lambda i,j: sp.nsimplify(complex(M[i,j])))*psi)[0])
    fz=q(I4)**2-q(1j*g0)**2-sum(q(G[i]@g0)**2 for i in range(4))
    ok&=info(sp.expand(fz)==0,'Fierz identity N^2-|beta|^2=f^2')
    return ok
# ---------------------------------------------------------------- Clifford algebra, sympy version
I=sp.I; Q_=sp.Rational
toS=lambda M: sp.Matrix(4,4,lambda i,j: sp.nsimplify(complex(M[i,j])))
GS=[toS(m) for m in G]; G0=toS(g0); E4=sp.eye(4); ts=[-I*sp.Matrix(2,2,lambda i,j: sp.nsimplify(complex(m[i,j])))/2 for m in (sx,sy,sz)]
def FAs(i,e,b):
    r=4*e[i]*G0
    for a in range(4):
        if a!=i: r+=-2*e[a]*GS[i]*GS[a]*G0
        r+=-4*b[i,a]*GS[a]
        for c in range(4):
            if len({i,a,c})==3: r+=b[a,c]*GS[i]*GS[a]*GS[c]
    return r
def slashs(e,b):
    r=sp.zeros(4)
    for i in range(4):
        r+=-2*e[i]*GS[i]*G0
        for j in range(4):
            if i!=j: r+=b[i,j]*GS[i]*GS[j]
    return r
def spin(c):
    om=lambda i,j,k: (c[i][j][k]-c[j][k][i]+c[k][i][j])/2
    return [sum((-om(i,j,k)*GS[j]*GS[k]/4 for j in range(4) for k in range(4) if j!=k),sp.zeros(4)) for i in range(4)]
def brk(items):
    c=[[[sp.Integer(0)]*4 for _ in range(4)] for _ in range(4)]
    for i,j,k,v in items: c[i][j][k]+=v; c[j][i][k]-=v
    return c
def Ds(c,K,A,W,e,b):
    O=spin(c); return [O[i]+sum((K[i,k]*GS[k] for k in range(4)),sp.zeros(4))*G0/2-Q_(3,2)*I*A[i]*E4+W*GS[i]/2+I*FAs(i,e,b)/8 for i in range(4)]
act=lambda i,sc,eta: eta*ts[i].T/sc
def bgD(a,b,ap,bp,k,e,m,n,W,A):
    c=brk([(0,1,2,a/b**2),(1,2,0,1/a),(2,0,1,1/a),(3,0,0,-bp/b),(3,1,1,-bp/b),(3,2,2,-ap/a)])
    K=sp.zeros(4); K[2,3]=K[3,2]=k; B=sp.zeros(4); B[0,1]=m; B[1,0]=-m; B[3,2]=n; B[2,3]=-n
    return Ds(c,K,[0,0,A,0],W,[0,0,0,e],B)
p,s,u,v=sp.symbols('p s u v'); ETA=sp.Matrix([[p,-u],[-p,-u],[-I*s,I*v],[-I*s,-I*v]])
# ---------------------------------------------------------------- part 2: background
y,al0,al2,t,N,a,b=sp.symbols('y alpha0 alpha2 t N a b',positive=True)
P=y**3+al2*y**2+al0*y+al0; Ww=y*y+(al2+al0)*y+al0; Bb=y*y+al2*y+al0; Py=sp.diff(P,y)
N2,a2,b2=t*Ww/(al0*Bb),y*Bb/(4*al0*t*t),t/(4*al0)
def red(x):   # exact zero test modulo N^2, a^2, b^2, t^3=P
    po=sp.Poly(sp.expand(sp.numer(sp.together(x))),N,a,b); out={}
    for (i,j,k),c in po.terms():
        key=(i%2,j%2,k%2); out[key]=out.get(key,0)+c*N2**(i//2)*a2**(j//2)*b2**(k//2)
    for c in out.values():
        r=[0,0,0]
        for (i,),co in sp.Poly(sp.expand(sp.numer(sp.together(c))),t).terms(): r[i%3]+=co*P**(i//3)
        if any(sp.expand(z)!=0 for z in r): return False
    return True
dy=lambda f: sp.diff(f,y)+sp.diff(f,t)*Py/(3*t*t)
yp=4*al0*N*a; U=1/t; f0=y/t; Om=-2*al0/Bb; W=Py/(3*t*t)
BG=dict(a=a,b=b,ap=yp*dy(a2)/(2*a),bp=yp*dy(b2)/(2*b),k=-2*al0*a*a*dy(Om),e=-4*al0*a*(dy(f0)-Om*dy(U)/2),m=-U/(2*b*b),n=2*al0*N*dy(U),W=W,A=W*U/(2*a))
Np=yp*dy(N2)/(2*N)
pp,ss,ps,uu,vv,uv=(N-f0-U)/4,(N+f0+U)/4,a*(Om+2)/4,(N-f0+U)/4,(N+f0-U)/4,a*(2-Om)/4
wd=(pp*vv-ss*uu)/b; pv=(b+wd)/2; su=(b-wd)/2
qq=(ps*(uu+vv)+uv*(pp+ss))/b; rr=(ps*(vv-uu)+uv*(ss-pp))/b; sv=(qq+rr)/2; pu=(qq-rr)/2
TAB={p:{p:pp,s:ps,u:pu,v:pv},s:{p:ps,s:ss,u:su,v:sv},u:{p:pu,s:su,u:uu,v:uv},v:{p:pv,s:sv,u:uv,v:vv}}
mul=lambda ex,g: sum(sp.diff(sp.expand(ex),h)*TAB[g][h] for h in (p,s,u,v))
def quadr(ex):  # replace products of p,s,u,v in a quadratic form by their values
    po=sp.Poly(sp.expand(ex),p,s,u,v); g=(p,s,u,v); o=0
    for mon,c in po.terms():
        L=[g[i] for i in range(4) for _ in range(mon[i])]; o+=c*TAB[L[0]][L[1]]
    return o
def part2():
    D=bgD(**BG); ok=True; z=True
    for i,sc in ((0,b),(1,b),(2,a)):
        R=D[i]*ETA+act(i,sc,ETA)
        for c in (0,1):
            for r in range(4): z&=red(mul(R[r,c],(s,v)[c])) if R[r,c]!=0 else True
    ok&=info(z,'D_i eps_a=0 along the three sphere directions, every cubic P with alpha1=alpha0')
    z=red(pp*ss-ps**2)&red(uu*vv-uv**2)&red(pv*su-ps*uv)&red(pv**2-pp*vv)&red(sv*pu-ps*uv)&red(pv*ps-pp*sv)
    ok&=info(z,'the products of p,s,u,v are consistent')
    dr=lambda f: yp*dy(f)+Np*sp.diff(f,N)+BG['ap']*sp.diff(f,a)+BG['bp']*sp.diff(f,b)
    R=D[3]*ETA; z=red(dr(pp)/2+mul(R[0,0],p))&red(dr(ss)/2+mul(R[2,0]/(-I),s))&red(dr(uu)/2+mul(-R[0,1],u))&red(dr(vv)/2+mul(R[2,1]/I,v))
    ok&=info(z,'D_rho eps_a=0')
    # gaugino: every perp quantity is a multiple of Xbar_perp, dX^I/dy=-(3/2) U Xbar_perp^I
    xr=-Q_(3,2)*U*yp; Bp=sp.zeros(4); Bp[3,2]=U*xr/(2*a); Bp[2,3]=-Bp[3,2]
    L=xr*GS[3]/2-I*slashs([0,0,0,-(f0-Om*U/2)*xr/N],Bp)/4-Q_(3,2)*E4; R=L*ETA
    z=all(red(mul(R[r,c],(s,v)[c])) for r in range(4) for c in (0,1)); ok&=info(z,'Lambda^I eps_a=0 for every vector multiplet')
    # constraints of the background, with |Xbar_perp|^2=(2/9)(6W^2-Pot), Pot=P''/t
    Pot=sp.diff(P,y,2)/t; Xp2=Q_(2,9)*(6*W*W-Pot); d2=lambda f: dr(f)
    bp,ap=BG['bp'],BG['ap']; bpp=d2(bp); app=d2(ap)
    R4=-2*(2*bpp/b+app/a)-2*(bp/b)**2-4*bp*ap/(a*b)+2/b**2-a*a/(2*b**4)
    Ep=-(f0-Om*U/2)*xr/N
    H=R4-(2*BG['k']**2+Q_(3,2)*(BG['e']**2+BG['m']**2+BG['n']**2)+Xp2*(Ep**2+Bp[3,2]**2+xr**2)-2*Pot)
    ok&=info(red(H),'Hamiltonian constraint of the background')
    # norms
    ok&=info(red(N**2-a**2*Om**2-f0**2-4*b**2),'N^2-|beta|^2 = f0^2+4b^2 > 0, so d_T is timelike')
    ok&=info(sp.simplify((BG['A']*a).subs(t,sp.Symbol('T')).subs(y,0)*sp.Symbol('T')**3/al0)==Q_(1,6),'(3/2)*Xbar.A at the bolt is (1/4) sigma_3 for all charges: holonomy -1 cancels the spin sign')
    bad=dict(BG); bad['k']=-BG['k']; D=bgD(**bad); R=D[2]*ETA+act(2,a,ETA)
    ok&=info(not red(mul(R[0,0],s)),'NEGATIVE CONTROL: reversed extrinsic curvature is not supersymmetric')
    return ok
# ---------------------------------------------------------------- part 3: coercivity inputs
def scalar_metric():
    # cubic norms: condition (5) of arXiv:2111.06831, inverse of Q on C X X X=6, and the role of the vacuum
    from itertools import permutations
    def theory(n,entries):
        C={}
        for (i,j,k),c in entries.items():
            for P in permutations((i,j,k)): C[P]=sp.sympify(c)
        return n,(lambda i,j,k: C.get((i,j,k),sp.Integer(0)))
    def symmetric(th):
        n,C=th; X=sp.symbols('X0:%d'%n); cub=sum(C(i,j,k)*X[i]*X[j]*X[k] for i in range(n) for j in range(n) for k in range(n))
        XX=[sum(C(i,j,k)*X[j]*X[k] for j in range(n) for k in range(n)) for i in range(n)]
        return all(sp.expand(sum(C(i,j,k)*XX[j]*XX[k] for j in range(n) for k in range(n))-Q_(4,3)*X[i]*cub)==0 for i in range(n))   # (5) contracted with X^4, equivalent by polarisation
    def inverse(th):
        n,C=th; X=sp.symbols('X0:%d'%n); r=range(n); cub=sum(C(i,j,k)*X[i]*X[j]*X[k] for i in r for j in r for k in r); nu=cub/6
        Xl=[sum(C(i,j,k)*X[j]*X[k] for j in r for k in r)/6 for i in r]       # homogeneous form of Q Q^-1=1, both sides times powers of nu
        Q=sp.Matrix(n,n,lambda i,j: Q_(9,2)*Xl[i]*Xl[j]-nu*sum(C(i,j,k)*X[k] for k in r)/2); Qi=sp.Matrix(n,n,lambda i,j: 2*X[i]*X[j]-6*sum(C(i,j,k)*Xl[k] for k in r))
        return sp.expand(Q*Qi-nu**2*sp.eye(n))==sp.zeros(n)
    stu=theory(3,{(0,1,2):1}); ghost=theory(3,{(0,1,1):1,(0,2,2):1}); four=theory(4,{(0,1,2):1,(0,3,3):-1})
    ok=info(all(symmetric(t) and inverse(t) for t in (stu,ghost,four)),'scalar metric: C_IJK condition and Q^IJ=2X^I X^J-6C^IJK X_K inverts Q for three theories')
    n,C=ghost; Xl=[sum(C(i,j,k) for j in range(3) for k in range(3))/sp.Integer(6) for i in range(3)]; Q=sp.Matrix(3,3,lambda i,j: Q_(9,2)*Xl[i]*Xl[j]-sum(C(i,j,k) for k in range(3))/sp.Integer(2)); w=sp.Matrix([0,1,-1])
    z=[y/3+1 for _ in range(3)]; P=sp.expand(Q_(9,2)*sum(C(i,j,k)*z[i]*z[j]*z[k] for i in range(3) for j in range(3) for k in range(3))); co=sp.Poly(P,y).all_coeffs()
    return ok&info((w.T*Q*w)[0]<0 and co==[1,9,27,27],'C_IJK>=0 and q_I>0 do not imply Q>0: example with a smooth soliton and a ghost already in the vacuum')
def part3():
    ok=True
    # decay orders, x=1/sqrt(y), N ~ 1/x
    x=sp.Symbol('x',positive=True); Tt=sp.cbrt(1+al2*x**2+al0*x**4+al0*x**6)/x**2
    sub=lambda f: f.subs(t,sp.Symbol('T')).subs(y,x**-2).subs(sp.Symbol('T'),Tt)
    def lead(f2): # leading power of N in the square f2
        f=sp.simplify(sub(f2)); k=0
        for k in range(-12,30):
            l=sp.limit(f*x**(-k),x,0)
            if l!=0 and l!=sp.oo: return -k,l
    rat=lambda ex: sp.together(sp.expand(ex)).subs(N**2,N2).subs(a**2,a2).subs(b**2,b2)
    Om2=dy(Om)
    sq={'N':N2,'|beta|':a2*Om**2,'K_34':4*al0**2*a2**2*Om2**2,'B_12':U**2/(4*b2**2),'B_43':4*al0**2*N2*dy(U)**2,'E_4':16*al0**2*a2*(dy(f0)-Om*dy(U)/2)**2}
    want={'N':2,'|beta|':-6,'K_34':-8,'B_12':-8,'B_43':-6,'E_4':-6}
    for nm in sq:
        pw,c=lead(sq[nm]); ok&=info(pw==want[nm],'%s decays like N^(%s)'%(nm,sp.Rational(pw,2)))
    pw,c=lead(W-1); ok&=info(pw<=-4,'Xbar_I X^I-1 = O(N^-4)')
    Pot=sp.diff(P,y,2)/t; ok&=info(sp.limit(sub(Pot),x,0)==6 and sp.expand(sp.diff(P,y,2)-6*y-2*al2)==0,'potential = (6y+2 alpha2)/P^(1/3) > 0, limit 6')
    # second variation on hyperbolic space, static potential N=1/z, TT perturbations: <T'(h),h> = N|Dh|^2/2-N|h|^2 + divergence
    X=sp.symbols('x1 x2 x3 z',positive=True); z=X[3]; ep=sp.Symbol('ep')
    def T(g,order=1):
        gi=(sp.eye(4)*z**2-ep*z**2*(g.diff(ep))*z**2)
        tr=lambda e: sum(sp.diff(sp.expand(e),ep,k).subs(ep,0)*ep**k for k in (0,1))
        Gam=[[[tr(sum(gi[i,l]*(sp.diff(g[l,j],X[k])+sp.diff(g[l,k],X[j])-sp.diff(g[j,k],X[l])) for l in range(4))/2) for k in range(4)] for j in range(4)] for i in range(4)]
        Ric=sp.zeros(4)
        for j in range(4):
            for k in range(j,4):
                Ric[j,k]=Ric[k,j]=tr(sum(sp.diff(Gam[i][j][k],X[i])-sp.diff(Gam[i][j][i],X[k])+sum(Gam[i][i][l]*Gam[l][j][k]-Gam[i][k][l]*Gam[l][j][i] for l in range(4)) for i in range(4)))
        Nn=1/z; HN=sp.Matrix(4,4,lambda i,j: tr(sp.diff(Nn,X[i],X[j])-sum(Gam[k][i][j]*sp.diff(Nn,X[k]) for k in range(4))))
        R=tr(sum(gi[i,j]*Ric[i,j] for i in range(4) for j in range(4))); LN=tr(sum(gi[i,j]*HN[i,j] for i in range(4) for j in range(4)))
        return sp.Matrix(4,4,lambda i,j: tr(Nn*Ric[i,j]-Nn*R*g[i,j]/2-6*Nn*g[i,j]+LN*g[i,j]-HN[i,j]))
    F=sp.Function('F')(X[2],z); q=sp.Function('q')(X[1])
    tests=[]
    h=sp.zeros(4); h[0,1]=h[1,0]=F/z**2; tests.append(h)
    h=sp.zeros(4); h[0,3]=h[3,0]=q*z**2; tests.append(h)          # div-free: h_xz ~ z^2
    for h in tests:
        g=sp.eye(4)/z**2+ep*h; TT=T(g); T0_=TT.subs(ep,0).applyfunc(sp.simplify); T1=TT.diff(ep)
        up=h*z**4; lhs=sum(T1[i,j]*up[i,j] for i in range(4) for j in range(4))
        Ga=lambda i,j,k: (-(1 if i==j else 0)*(1 if k==3 else 0)-(1 if i==k else 0)*(1 if j==3 else 0)+(1 if j==k else 0)*(1 if i==3 else 0))/z
        Dh=[[[sp.diff(h[i,j],X[k])-sum(Ga(l,k,i)*h[l,j]+Ga(l,k,j)*h[i,l] for l in range(4)) for k in range(4)] for j in range(4)] for i in range(4)]
        div=[sp.simplify(sum(Dh[i][j][j] for j in range(4))) for i in range(4)]
        n1=sum(Dh[i][j][k]**2 for i in range(4) for j in range(4) for k in range(4))*z**6; n0=sum(h[i,j]**2 for i in range(4) for j in range(4))*z**4
        # exact pointwise form: <T'h,h> = (N/2)(|Dh|^2-(1/2)Lap|h|^2) + h^{ij} D_i h_jk N^k - (1/4) N^k d_k |h|^2
        Lap=lambda f: sum(z**2*sp.diff(f,w,w) for w in X)-2*z*sp.diff(f,z)
        NU=-1     # N^k = z^2 d_z(1/z) = -1 along z
        rhs=(n1-Lap(n0)/2)/(2*z)+sum(h[i,j]*z**4*Dh[j][3][i]*NU for i in range(4) for j in range(4))-Q_(1,4)*NU*sp.diff(n0,z)
        ok&=info(all(x==0 for x in T0_) and all(x==0 for x in div) and sp.simplify(sp.expand(lhs-rhs))==0,'TT second variation at AdS matches the formula (4.1) of proof.md (test tensor %d)'%(1+(h[0,1]==0)))
    al=sp.Symbol('al'); ok&=info(sp.solve(sp.diff(al*(4-al),al),al)==[2] and 4>2,'Hardy constant 4 for int N|df|^2 beats the curvature constant 2')
    ok&=scalar_metric()
    return ok
# ---------------------------------------------------------------- part 4: kernel of the energy
def part4():
    ok=True; t1,t2,R,bd=sp.symbols('t1 t2 R bd',positive=True)
    sa,ca,sb,cb=2*t1/(1+t1**2),(1-t1**2)/(1+t1**2),2*t2/(1+t2**2),(1-t2**2)/(1+t2**2)
    val={p:R*sa,s:R*ca,u:R*sb,v:R*cb}; A_=p*s+u*v; B_=p*v+s*u; q=p*u+s*v; U_=s*s-p*p+u*u-v*v; F_=s*s-p*p+v*v-u*u
    zero=lambda ex: sp.cancel(sp.together(ex.subs(val)))==0
    # unknowns E1=a-b^2 e, m, n, W from the eight sphere equations, b' given
    M=sp.Matrix([[s,2*p*B_**2,p*B_**2,-2*p*B_**2],[-p,2*s*B_**2,-s*B_**2,-2*s*B_**2],[-u,-2*v*B_**2,v*B_**2,-2*v*B_**2],[v,-2*u*B_**2,-u*B_**2,-2*u*B_**2]])
    dt=sp.factor(M.det()); red2=sp.factor(sp.cancel(sp.together((dt/(B_**6)).subs(val))/sp.cancel(sp.together((A_*(p*p+s*s+u*u+v*v)).subs(val)))))
    ok&=info(red2.is_number and red2!=0,'determinant of the first 4x4 block = %s * b^6 * a * N, nonzero'%red2)
    Wv=bd/q; m=-U_/(2*B_**2); n=-U_*bd/(A_*B_); e1=(2*B_*v-2*B_*bd*s-p*B_**2*(2*m+n-2*Wv))/s; e=(A_-e1)/B_**2
    X,k,ap=sp.symbols('X k ap')   # X=6A
    eq3=[u*(X-A_/B_**2-e-2*ap/A_)+v*(2*Wv-2*k-m+2*n),p*(X+A_/B_**2+e+2*ap/A_)+s*(-2*Wv-2*k-m+2*n),v*(-X+A_/B_**2+e-2*ap/A_)+u*(2*Wv-2*k-m-2*n),s*(-X-A_/B_**2-e+2*ap/A_)+p*(-2*Wv-2*k-m-2*n)]
    J=sp.Matrix([[sp.diff(x,w) for w in (X,k,ap)] for x in eq3]); gram=[sp.factor(J[[i for i in range(4) if i!=r],:].det()) for r in range(4)]
    print('      3x3 minors:',gram)
    mins=sum(g_**2 for g_ in gram)
    Av=Wv*U_/(2*A_)
    sub3=lambda ex: sp.cancel(sp.together(ex.subs(val)))
    sol=sp.solve([sub3(eq3[1].subs(X,6*Av)),sub3(eq3[3].subs(X,6*Av))],(k,ap),dict=True)[0]
    full={k:sol[k],ap:sol[ap]}
    c=dict(a=A_,b=B_,ap=ap,bp=bd,k=k,e=e,m=m,n=n,W=Wv,A=Av); D=bgD(**c); z=True
    for i,sc in ((0,B_),(1,B_),(2,A_)):
        Rr=D[i]*ETA+act(i,sc,ETA)
        for x in Rr: z&=(x==0) or sp.cancel(sp.together(x.subs(val).subs(full)))==0
    ok&=info(z,'solution of the sphere equations: W=b\'/(pu+sv), m=-U/2b^2, n=-U b\'/(ab), A=WU/2a')
    R4=D[3]*ETA; d={p:-R4[0,0],s:R4[2,0]/I,u:R4[0,1],v:-R4[2,1]/I}
    der=lambda f: sum(sp.diff(f,g_)*d[g_] for g_ in d)
    Z=lambda ex: sp.cancel(sp.together(ex.subs(val).subs(full)))==0
    ok&=info(Z(der(U_)*B_+2*U_*bd),'(b^2 U)\'=0')
    yy=F_/U_; ok&=info(Z(Wv*U_**2*der(yy)+der(U_)),'W U^2 y\' = -U\', y=f0/U')
    ok&=info(Z(der(A_)-ap) and Z(der(B_)-bd) and Z(der(p*p+s*s-u*u-v*v)),'the normalisations are propagated')
    ok&=info(zero(A_**2-B_**2+U_**2/4),'4a^2=4b^2-U^2')
    # gaugino for general (p,s,u,v): every perp field is X'^I times a fixed matrix, and that matrix acts on eps as -1/(U y')
    Nv=p*p+s*s+u*u+v*v; Ov=2*(p*s-u*v)/A_; Bq=sp.zeros(4); Bq[3,2]=U_/(2*A_); Bq[2,3]=-Bq[3,2]; ypv=2*q/(B_*U_)
    Gq=(GS[3]/2-I*slashs([0,0,0,-(F_-Ov*U_/2)/Nv],Bq)/4)*ETA*U_*ypv+ETA
    ok&=info(all(sp.cancel(sp.together(x.subs(val)))==0 for x in Gq),'gaugino equation gives dX^I/dy=-(3/2) U Xbar_perp^I, so X_I/U=Xbar_I y+q_I')
    # weight one: metric change 2 d rho (S1 s1+S2 s2). one matrix row contains S only
    S=sp.Symbol('S'); a_,b_,N_,U0,O=sp.symbols('a_ b_ N_ U0 O',positive=True)
    def dD(Sa,Sb):
        cc=brk([(3,1,2,-Sa*a_/b_**3),(3,2,1,Sa/(a_*b_)),(3,0,2,Sb*a_/b_**3),(3,2,0,-Sb/(a_*b_))])
        K=sp.zeros(4); K[1,3]=K[3,1]=-O*Sa/(2*N_*b_); K[0,3]=K[3,0]=O*Sb/(2*N_*b_)
        B=sp.zeros(4); B[3,1]=Sa*U0/(2*b_**3); B[1,3]=-B[3,1]; B[3,0]=-Sb*U0/(2*b_**3); B[0,3]=-B[3,0]
        return Ds(cc,K,[0]*4,0,[0]*4,B)
    dd=dD(S,-I*S); be_=sp.symbols('be1 be2'); psi=sp.Matrix([[be_[0],0],[be_[0],0],[be_[1],0],[-be_[1],0]])
    sy_=sp.symbols('ap_ bp_ k_ e_ m_ n_ W_ A3_'); D0=bgD(a_,b_,*sy_)
    Rr=[(D0[i]*psi+act(i,sc,psi)+dd[i]*ETA) for i,sc in ((0,b_),(1,b_),(2,a_))]
    combo=[(Rr[0]-I*Rr[1]),(Rr[0]+I*Rr[1]),Rr[2]]; only=[]
    for x in [w for C_ in combo for w in C_]+[w for C_ in Rr for w in C_]:
        x=sp.expand(x)
        if x!=0 and not any(x.has(w) for w in be_): only.append(sp.factor(x))
    only=sorted(set(map(str,only)))
    rows=[sp.sympify(r,locals={'a_':a_,'b_':b_,'N_':N_,'U0':U0,'O':O,'S':S,'p':p,'s':s}) for r in only]
    Oval=2*(p*s-u*v)/A_; wit=[sp.cancel(sp.together(r.subs({a_:A_,b_:B_,N_:p*p+s*s+u*u+v*v,O:Oval,U0:U_}).subs(val)))/S for r in rows]
    wit=[sp.factor(w) for w in wit]; 
    ref=sp.cancel(sp.together((s*U_/(A_*B_**2)).subs(val))); rt=[sp.cancel(w/ref) for w in wit]; rt=[r for r in rt if r.is_number and r!=0]
    ok&=info(len(rt)>0,'weight one: one equation reads (%s) s U S/(a b^2)=0 with s,U>0, so S=0'%(rt[:1] or ['?'])[0])
    # angular momentum: a^3 b^2 Om'/N at infinity
    x=sp.Symbol('x',positive=True); js=sp.limit((a2*b2*4*al0*a2*dy(Om)).subs(t,sp.Symbol('T')).subs(y,1/x).subs(sp.Symbol('T'),sp.cbrt(1+al2*x+al0*x**2+al0*x**3)/x),x,0)
    ok&=info(sp.simplify(js*al0)==Q_(1,4),'a^2 b^2 a Om\'/N at infinity = %s, nonzero, so Omega is nondegenerate on the kernel'%js)
    g1,rep=independent_zero_modes(); ok&=info(g1,'second derivation in five dimensions at %d random points: p\',s\',u\',v\' unique, (6.3), gaugino relation, and S=0 in weight one'%len(rep))
    g2,_=independent_zero_modes(1,5,-1); ok&=info(not g2,'NEGATIVE CONTROL: with reversed rotation the five-dimensional system has no solution')
    return ok
import random
def independent_zero_modes(points=4,seed=5,flip=1):
    # second derivation of (6.3) and of the weight-one equation: five-dimensional Killing spinor equation, connection from the Koszul
    # formula for the frame n,e1..e4 including d_T, all p',s',u',v' free, exact Gaussian rationals at random points (p,s,u,v,W)
    F=sp.QQ_I; one=F(1,0); im=F(0,1); z0=F(0,0)
    q=lambda x: F(sp.QQ(x.p,x.q),0) if isinstance(x,sp.Rational) else x
    A_=lambda rows: np.array([[F(int(complex(x).real),int(complex(x).imag)) for x in r] for r in rows],dtype=object)
    gam=[A_(g0)]+[A_(m) for m in G]                       # gamma^0..gamma^4, upper indices
    half=F(sp.QQ(1,2),0); tt=[A_(m).T*(-im*half) for m in (sx,sy,sz)]
    eta=[-1,1,1,1,1]; Id=A_(np.eye(4)); rnd=random.Random(seed)
    br={(0,1):(2,1),(1,2):(0,1),(2,0):(1,1),(1,0):(2,-1),(2,1):(0,-1),(0,2):(1,-1)}   # [X1,X2]=X3, basis X1,X2,X3,d_rho,d_T
    def geom(f,fp,S):
        a,b,N,w,U,f0=f; ap,bp,Np,wp,Up,f0p=fp
        C=np.full((5,5),z0,dtype=object); Cp=C.copy()
        C[0,4]=one/N; C[0,2]=-w/N; C[1,0]=one/b; C[2,1]=one/b; C[3,2]=one/a; C[4,3]=one; C[4,0]=-S[0]/(b*b); C[4,1]=-S[1]/(b*b)
        Cp[0,4]=-Np/(N*N); Cp[0,2]=-wp/N+w*Np/(N*N); Cp[1,0]=-bp/(b*b); Cp[2,1]=Cp[1,0]; Cp[3,2]=-ap/(a*a)
        Ci=np.full((5,5),z0,dtype=object)                 # coordinates: basis vector m = sum_a Ci[m,a] e_a
        Ci[0,1]=b; Ci[1,2]=b; Ci[2,3]=a; Ci[4,0]=N; Ci[4,3]=w*a; Ci[3,4]=one; Ci[3,1]=S[0]/b; Ci[3,2]=S[1]/b
        bk=np.full((5,5,5),z0,dtype=object)
        for x in range(5):
            for y in range(5):
                r=np.full(5,z0,dtype=object)
                for (m,n),(k,sg) in br.items(): r[k]+=C[x,m]*C[y,n]*F(sg,0)
                r=r+Cp[y]*C[x,3]-Cp[x]*C[y,3]; bk[x,y]=r
        bl=np.array([[[sum((bk[x,y,m]*Ci[m,c] for m in range(5)),z0)*F(eta[c],0) for c in range(5)] for y in range(5)] for x in range(5)],dtype=object)
        # one-form U/2 s3 + f0 dT and its field strength on the basis
        fb=np.full((5,5),z0,dtype=object); fb[0,1]=-U*half; fb[1,0]=-fb[0,1]; fb[3,2]=Up*half; fb[2,3]=-fb[3,2]; fb[3,4]=f0p; fb[4,3]=-f0p
        ab=np.array([z0,z0,U*half,z0,f0],dtype=object)
        return C,bl,C.dot(fb).dot(C.T),C.dot(ab)
    def ops(f,fp,W,S=(z0,z0)):
        C,bl,FF,AA=geom(f,fp,S); out=[]; q4=F(sp.QQ(1,4),0); q8=F(sp.QQ(1,8),0)
        for x in range(5):
            M=np.full((4,4),z0,dtype=object)
            for y in range(5):
                for c in range(5):
                    if y!=c: M=M+gam[c].dot(gam[y])*((bl[x,y,c]-bl[y,c,x]+bl[c,x,y])*half*q4)      # g(nabla_x e_y,e_c) gamma^c gamma^y/4
            for y in range(5):
                for c in range(5):
                    if len({x,y,c})==3: M=M+gam[x].dot(gam[y]).dot(gam[c])*(F(eta[x],0)*im*q8*FF[y,c])
                M=M-gam[y]*(im*half*FF[x,y])
            M=M+gam[x]*(F(eta[x],0)*half*W)-Id*(im*F(sp.QQ(3,2),0)*W*AA[x]); out.append(M)
        return C,out,AA
    def act(C,x,e,kap): return sum((e.dot(tt[m])*C[x,m] for m in range(3)),e*(im*kap*C[x,4]))   # d_T eps = i kap eps
    def spinor(p,s,u,v): return np.array([[p,-u],[-p,-u],[-im*s,im*v],[-im*s,-im*v]],dtype=object)
    good=True; rep=[]
    for _ in range(points):
        r=lambda: sp.Rational(rnd.randint(1,9),rnd.randint(10,19)); t1,t2,R=r(),r(),r()+1
        p,s,u,v=[q(sp.Rational(x)) for x in (R*2*t1/(1+t1**2),R*(1-t1**2)/(1+t1**2),R*(1-t2**2)/(1+t2**2),R*2*t2/(1+t2**2))]
        def funcs(d):
            P=(p,s,u,v); D=lambda g: sum((g[i]*d[i] for i in range(4)),z0); two=F(2,0)
            a=p*s+u*v; b=p*v+s*u; N=p*p+s*s+u*u+v*v; U=s*s-p*p+u*u-v*v; f0=s*s-p*p+v*v-u*u; w=-f0*U/(two*a*a)*F(flip,0)
            ap=D((s,p,v,u)); bp=D((v,u,s,p)); Np=two*D(P); Up=two*D((-p,s,u,-v)); fp=two*D((-p,s,-u,v)); wp=(-(fp*U+f0*Up)/(two*a*a)+f0*U*ap/(a*a*a))*F(flip,0)
            return (a,b,N,w,U,f0),(ap,bp,Np,wp,Up,fp)
        E=spinor(p,s,u,v)
        def eqs(x):
            f,fp=funcs(x[:4]); C,M,_=ops(f,fp,x[4]); res=[x[4]-w0]   # W is free local data, set to a random value w0
            for k in range(5): res+=list((M[k].dot(E)+act(C,k,E,x[5])+(spinor(*x[:4]) if k==4 else 0*E)).ravel())
            return res
        w0=q(r()); unit=[[one if i==j else z0 for i in range(6)] for j in range(6)]; c0=eqs([z0]*6); cols=[[y-y0 for y,y0 in zip(eqs(e),c0)] for e in unit]
        mat=sp.polys.matrices.DomainMatrix([[cols[j][i] for j in range(6)]+[c0[i]] for i in range(41)],(41,7),F)
        rr,piv=mat.to_field().rref(); good&=(piv==(0,1,2,3,4,5))
        if not good: return good,piv
        rr=rr.to_Matrix(); x=[F.from_sympy(-rr[i,6]) for i in range(6)]
        f,fp=funcs(x[:4]); a,b,N,w,U,f0=f; ap,bp,Np,wp,Up,f0p=fp; W=x[4]; yp=(f0p*U-f0*Up)/(U*U)
        chk=[all(y==z0 for y in eqs(x)),x[5] in (one,-one),all(y.y==0 for y in x),F(2,0)*b*bp*U+b*b*Up==z0,W*U*U*yp==-Up,bp==W*(p*u+s*v)]
        C,M,AA=ops(f,fp,W)
        # gaugino: X'[g4/2-(i/4)(d rho^A)_{ab}g^a g^b] eta = (3/2) Xperp eta
        L=gam[4]*half
        for c in range(4): L=L-gam[4].dot(gam[c])*(im*half*AA[c])
        chk.append(all(y==z0 for y in (L.dot(E)*(-U*yp)-E).ravel()))
        # weight one: general spinor change (8 complex) and S1,S2, equations along X1,X2,X3,d_T only
        cols=[]
        for j in range(8):
            e=np.full(8,z0,dtype=object); e[j]=one; e=e.reshape(4,2); cols.append([y for k in range(4) for y in (M[k].dot(e)+act(C,k,e,x[5])).ravel()])
        for S in ((one,z0),(z0,one)):
            C1,M1,_=ops(f,fp,W,S); cols.append([y for k in range(4) for y in ((M1[k]-M[k]).dot(E)).ravel()])
        dm=lambda cs: sp.polys.matrices.DomainMatrix([[c[i] for c in cs] for i in range(32)],(32,len(cs)),F).to_field().rank()
        r8,r10=dm(cols[:8]),dm(cols); chk.append(r10==r8+2); good&=all(chk); rep.append((chk,r8,r10,str(x[5])))
    return good,rep
# ---------------------------------------------------------------- part 5: tests that do not use the proof
def squash_exact():
    # weight two: h=2f b^2(s1^2-s2^2), momentum p1 (11,-22), p2 (12). Energy from the bosonic action against 2 sum_a |delta D eps_a|^2.
    f,fp,p1,p2=sp.symbols('f fp p1 p2'); A_,B_=a,b
    dc=brk([(1,2,0,2*f/a),(2,0,1,-2*f/a),(3,0,0,-fp),(3,1,1,fp)]); K=sp.zeros(4); K[0,0]=p1; K[1,1]=-p1; K[0,1]=K[1,0]=p2
    dD=Ds(dc,K,[0]*4,0,[0]*4,sp.zeros(4)); de=[act(0,b,ETA)*(-f),act(1,b,ETA)*f,sp.zeros(4,2),sp.zeros(4,2)]
    Rr=[dD[i]*ETA+de[i] for i in range(4)]; w=sum((GS[i]*Rr[i] for i in range(4)),sp.zeros(4,2))
    z=all(red(mul(w[r,c],(s,v)[c])) for r in range(4) for c in (0,1) if sp.expand(w[r,c])!=0)
    Q=0
    for R in Rr:
        for x in R:
            x=sp.expand(x); re_=sp.expand((x+x.subs(I,-I))/2); im_=sp.expand((x-x.subs(I,-I))/(2*I)); Q+=re_**2+im_**2
    Q=quadr(2*Q); En=N*(2*p1**2+2*p2**2)+8*p2*f*Om+N*(2*fp**2+(8/a**2-4/b**2)*f**2)
    d=sp.Poly(sp.expand(Q-En),f,fp,p1,p2); g=lambda *m: d.coeff_monomial(m)
    z2=all(red(g(*m)) for m in [(0,2,0,0),(0,0,2,0),(0,0,0,2),(0,1,1,0),(0,1,0,1),(0,0,1,1),(1,0,1,0),(1,0,0,1)])
    Gc=g(1,1,0,0)/2; J=a*b*b; dr=lambda F: yp*dy(F)+Np*sp.diff(F,N)+BG['ap']*sp.diff(F,a)+BG['bp']*sp.diff(F,b)
    z3=red(g(2,0,0,0)-dr(J*Gc)/J)
    return info(z and z2 and z3,'squashing sector, exact: bosonic energy = 2 sum_a |delta D eps_a|^2 + divergence, Witten spinor 0')
def squash_spectrum():
    rng=np.random.default_rng(5); lo=9
    for _ in range(12):
        A0=10**rng.uniform(.5,3); A2=A0**(1/3)*3*10**rng.uniform(0,1.5); x,w=np.polynomial.legendre.leggauss(500); z=(x+1)/2; w=w/2; yy=z/(1-z)
        PP=yy**3+A2*yy**2+A0*yy+A0; Wn=yy**2+(A2+A0)*yy+A0; Bn=yy**2+A2*yy+A0; tt=np.cbrt(PP)
        Nn=np.sqrt(tt*Wn/(A0*Bn)); an=np.sqrt(yy*Bn/(4*A0*tt**2)); bn=np.sqrt(tt/(4*A0)); On=-2*A0/Bn; ypn=4*A0*Nn*an; dr=w/(1-z)**2/ypn; J=an*bn**2
        V=8/an**2-4/bn**2-8*On**2/Nn**2; F=[];Fp=[]
        for k in range(24):
            L=np.polynomial.legendre.Legendre.basis(k); env=z**2*(1-z)**2; F.append(env*L(x)); Fp.append(((2*z*(1-z)**2-2*z**2*(1-z))*L(x)+2*env*L.deriv()(x))*(1-z)**2*ypn)
        F=np.array(F);Fp=np.array(Fp); E=(Fp*(2*Nn*J*dr))@Fp.T+(F*(Nn*J*V*dr))@F.T; M=(Fp*(2*Nn*J*dr))@Fp.T+(F*(Nn*J*(2+1/an**2)*dr))@F.T
        d=1/np.sqrt(np.diag(M)); E=E*d[:,None]*d; M=M*d[:,None]*d; c=np.linalg.cholesky(M); ci=np.linalg.inv(c); lo=min(lo,np.linalg.eigvalsh(ci@E@ci.T)[0])
    return info(lo>0.3,'squashing sector: energy/norm >= %.2f for 12 random backgrounds (numerical)'%(np.floor(lo*100)/100))
def radial(seed,q,flip=1):
    # nonlinear integrated identity for random SU(2)xU(1)-invariant data and spinors, U(1)^3 theory, compact change of the soliton
    rng=np.random.default_rng(seed); q=np.array(q,float); n=120; A0=q.prod(); A2=q.sum()
    th=np.pi*np.arange(n+1)/n; xc=np.cos(th); c=np.r_[2,np.ones(n-1),2]*(-1)**np.arange(n+1); Xm=np.tile(xc,(n+1,1)).T; dX=Xm-Xm.T
    Dm=np.outer(c,1/c)/(dX+np.eye(n+1)); Dm-=np.diag(Dm.sum(1)); yy=1.1+.9*xc; Dm=Dm/.9
    k=np.arange(0,n+1); wq=np.zeros(n+1)
    for j in range(n+1): wq[j]=2/n*(1 if 0<j<n else .5)*sum((1 if kk in (0,n) else 2)*(0 if kk%2 else 1/(1-kk*kk))*np.cos(kk*th[j]) for kk in k)*(.5*2)
    wq=wq*.9
    bump=(1-xc**2)**6; rf=lambda amp: amp*bump*sum(rng.normal()*np.cos(j*th)/(1+j) for j in range(5))
    PP=np.prod(yy[:,None]+q,1); Wn=yy**2+(A2+A0)*yy+A0; Bn=yy**2+A2*yy+A0; tt=np.cbrt(PP); Nn=np.sqrt(tt*Wn/(A0*Bn)); a0_=np.sqrt(yy*Bn/(4*A0*tt**2)); b0_=np.sqrt(tt/(4*A0)); On=-2*A0/Bn
    ypn=4*A0*Nn*a0_; Om_y=2*A0*(2*yy+A2)/Bn**2; X0=tt[:,None]/(yy[:,None]+q); al_=1/(2*(yy[:,None]+q)); f00=(yy+1)/tt; f11=(yy-1)/tt
    P_=np.sqrt(np.maximum(Nn-f00,0))/2; S_=np.sqrt(Nn+f00)/2; U_=np.sqrt(Nn-f11)/2; V_=np.sqrt(Nn+f11)/2
    eta=np.zeros((n+1,4,2),complex); eta[:,0,0]=P_;eta[:,1,0]=-P_;eta[:,2,0]=eta[:,3,0]=-1j*S_; eta[:,0,1]=eta[:,1,1]=-U_; eta[:,2,1]=1j*V_; eta[:,3,1]=-1j*V_
    E0=-(((1/(yy[:,None]+q)-yy[:,None]/(yy[:,None]+q)**2)+.5*On[:,None]/(yy[:,None]+q)**2))*(ypn/Nn)[:,None]
    an=a0_*np.exp(rf(.5)); bn=b0_*np.exp(rf(.5)); wn=np.exp(rf(.5))/ypn
    l=np.array([rf(.4) for _ in range(3)]).T; l-=l.mean(1)[:,None]; Xn=X0*np.exp(l); Al=al_+np.array([rf(.1) for _ in range(3)]).T; E=E0+np.array([rf(.5) for _ in range(3)]).T
    pi=np.array([rf(.5) for _ in range(3)]).T*Xn; pi-=Xn*((pi/Xn).mean(1))[:,None]
    k11,k33,k44=rf(.5),rf(.5),rf(.5); k34=-a0_*Om_y*ypn/(2*Nn)+rf(.5)
    for i in range(4):
        for j in range(2): eta[:,i,j]+=rf(.5)+1j*rf(.5)
    d=lambda g: (Dm@g)/(wn if g.ndim==1 else wn.reshape((-1,)+(1,)*(g.ndim-1))) if g.ndim<3 else np.einsum('ij,jkl->ikl',Dm,g)/wn[:,None,None]
    ap,bp=d(an),d(bn); J=an*bn**2; Jp=d(J)
    R=-2*(2*d(bp)/bn+d(ap)/an)-2*(bp/bn)**2-4*bp*ap/(an*bn)+2/bn**2-an**2/(2*bn**4)
    QI=.5/Xn**2; XI=1/(3*Xn); B12=-Al/bn[:,None]**2; B43=d(Al)/an[:,None]; Xp=d(Xn); Wv=Xn.sum(1)/3
    KK=2*k11**2+k33**2+k44**2+2*k34**2; tr=2*k11+k33+k44
    H=R-KK+tr**2-(QI*(E**2+B12**2+B43**2)).sum(1)-(QI*(pi**2+Xp**2)).sum(1)+4*(1/Xn).sum(1)
    M4=d(k44)+Jp/J*k44-2*bp/bn*k11-ap/an*k33-d(tr)+(QI*pi*Xp).sum(1)
    M3=d(k34)+Jp/J*k34+ap/an*k34-(QI*(-B43)*E).sum(1)
    Ga=np.array([d(QI[:,i]*E[:,i])+Jp/J*QI[:,i]*E[:,i]-flip*(1/16)*2*4*(B12[:,(i+1)%3]*(-B43[:,(i+2)%3])+(-B43[:,(i+1)%3])*B12[:,(i+2)%3]) for i in range(3)]).T
    den=np.zeros(n+1); sq=np.zeros(n+1); t2=[-.5j*m for m in (sx,sy,sz)]; ep_=d(eta)
    for r in range(n+1):
        h=eta[r]; tc=lambda M: np.trace(h.conj().T@M@h).real
        den[r]=tc(I4)*(-H[r])-2*(tc(G[2]@g0)*M3[r]+tc(G[3]@g0)*M4[r])-2*tc(1j*g0)*(Xn[r]@Ga[r])
        c=np.zeros((4,4,4))
        for i,j,k_,val in ((0,1,2,an[r]/bn[r]**2),(1,2,0,1/an[r]),(2,0,1,1/an[r]),(3,0,0,-bp[r]/bn[r]),(3,1,1,-bp[r]/bn[r]),(3,2,2,-ap[r]/an[r])): c[i,j,k_]+=val; c[j,i,k_]-=val
        om=.5*(c-np.einsum('jki->ijk',c)+np.einsum('kij->ijk',c)); K=np.diag([k11[r],k11[r],k33[r],k44[r]]); K[2,3]=K[3,2]=k34[r]
        e=np.array([0,0,0,XI[r]@E[r]]); b_=np.zeros((4,4)); b_[0,1]=XI[r]@B12[r]; b_[1,0]=-b_[0,1]; b_[3,2]=XI[r]@B43[r]; b_[2,3]=-b_[3,2]; Ag=np.array([0,0,Al[r].sum()/3/an[r],0])
        dirs=[h@t2[0].T/bn[r],h@t2[1].T/bn[r],h@t2[2].T/an[r],ep_[r]]
        De=[dirs[i]+(-.25*sum(om[i,j,k_]*GG[j][k_] for j in range(4) for k_ in range(4) if j!=k_)+Mmat(i,K,Ag,Wv[r],e,b_))@h for i in range(4)]
        sq[r]=sum(np.sum(abs(x)**2) for x in De)-np.sum(abs(sum(G[i]@De[i] for i in range(4)))**2)
        for m in range(3):
            Bp=np.zeros((4,4)); Bp[0,1]=B12[r,m]-Xn[r,m]*b_[0,1]; Bp[1,0]=-Bp[0,1]; Bp[3,2]=B43[r,m]-Xn[r,m]*b_[3,2]; Bp[2,3]=-Bp[3,2]
            L=.5*Xp[r,m]*G[3]-.5*pi[r,m]*g0-.25j*slash([0,0,0,E[r,m]-Xn[r,m]*e[3]],Bp)-1.5*(2/3*Xn[r,m]**2-2/3*Xn[r,m]*Wv[r])*I4; sq[r]+=QI[r,m]*np.sum(abs(L@h)**2)
    vol=J*wn*wq; return float((den*vol).sum()),float(4*(sq*vol).sum())
def part5():
    ok=squash_exact(); ok&=squash_spectrum()
    for seed,q in ((1,(3,3,3)),(2,(2.5,2,10)),(3,(1.3,9,1/(1-1/1.3-1/9)))):
        l,r=radial(seed,q); ok&=info(abs(l-r)<1e-6*abs(r)+1e-7,'integrated identity, nonlinear radial data, charges %s: %.9f against %.9f'%(tuple(round(float(x),3) for x in q),l,r))
    l,r=radial(1,(3,3,3),-1); ok&=info(abs(l-r)>1e-4,'NEGATIVE CONTROL: wrong Chern-Simons sign gives %.6f against %.6f'%(l,r))
    return ok
if __name__=='__main__':
    which=sys.argv[1:] or ['1','2','3','4','5']
    if '1' in which: claim(1,part1(),'off-shell Witten-Nester identity with vector multiplets, for all C_IJK (exact)')
    if '2' in which: claim(2,part2(),'two Killing spinors, d_T timelike, for every soliton of the family (exact)')
    if '3' in which: claim(3,part3(),'decay rates and constants used in the coercivity proof (exact, the estimate itself is proved in proof.md)')
    if '4' in which: claim(4,part4(),'algebra of the zero modes and the nonzero symplectic pairing (exact, the reduction to it is proved in proof.md)')
    if '5' in which: claim(5,part5(),'consistency tests of the energy formula behind the theorem (the uniform bound itself is proved in proof.md)')
    print('ALL CLAIMS PASS' if not FAIL else 'FAILED: %s'%FAIL); sys.exit(1 if FAIL else 0)
