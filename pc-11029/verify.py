#!/usr/bin/env python3
"""See README.md. Checks for: a vacuum spacetime with a spike that makes infinitely many transitions.
Exact parts: rational arithmetic and polynomial identities. Numerical part: Taylor integration in decimal arithmetic.
The numerical part illustrates the theorem on finitely many epochs. The statement for all epochs rests on proof.md."""
import math,random,time,sys
from fractions import Fraction as Q
from decimal import Decimal as Dc, getcontext
from sympy import ring, QQ
import sympy as sp
E=(1,1,-1)
# ---------------------------------------------------------------- seed
def cycle(u,labels,n):
    """list of (W vector) normalised sum W^2=2, m index"""
    d=1+u+u*u
    W=[Dc(0)]*3; W[labels[0]]=1+u; W[labels[1]]=u; W[labels[2]]=Dc(1)
    out=[]
    for _ in range(n):
        s=sum(w*w for w in W)/2; out.append([w*w/s for w in W])
        m=max(range(3),key=lambda i:W[i]); a,b=[W[i] for i in range(3) if i!=m]; W[m]=abs(a-b)
    return out
def taylor(V,z,h,tol,mx=600):
    """adaptive-order Taylor coefficients of V'=z(..), z'=(V_i-V_j-V_k)z ; the last terms at |h| are below tol (relative for z)"""
    a=[[v] for v in V]; b=[[x] for x in z]; hp=Dc(1); small=0; mz=[abs(x) for x in z]; BB=[[],[],[]]; S=[[],[],[]]; mul=Dc.__mul__
    for n in range(mx):
        for i in range(3):
            j,k=(i+1)%3,(i+2)%3; BB[i].append(a[i][n]-a[j][n]-a[k][n]); S[i].append(b[j][n]+b[k][n]-b[i][n])
        hp*=h; ok=True; new=[]
        for i in range(3):
            rb=b[i][::-1]; new.append((sum(map(mul,S[i],rb))/(n+1),sum(map(mul,BB[i],rb))/(n+1)))
        for i in range(3):
            a[i].append(new[i][0]); b[i].append(new[i][1])
            if abs(new[i][0]*hp)>tol or abs(new[i][1]*hp)>tol*mz[i]: ok=False
        small=small+1 if ok else 0
        if small>=3: return a,b
    raise RuntimeError('taylor order')
def horner(c,h):
    r=c[-1]
    for x in reversed(c[:-1]): r=r*h+x
    return r
def run(u,labels,nep,l0,prec=160,tol=None,q=None):
    getcontext().prec=prec; tol=tol or Dc(10)**(-prec+15)
    cyc=cycle(u,labels,nep+1)
    ms=[max(range(3),key=lambda i:c[i]) for c in cyc]
    # leading order wall dynamics from first crossing: heights H_i=-log(y_i/Lam)
    m=ms[0]; b=labels[1]; k=labels[2]
    H=[0.]*3; H[m]=H[b]=float(l0); H[k]=1.3*l0
    for n in range(nep-1):
        p=[1-float(x) for x in cyc[n]]; m=ms[n]; T=H[m]/(2*abs(p[m])); H=[H[i]+2*p[i]*T for i in range(3)]; H[m]=0.
        p=[1-float(x) for x in cyc[n+1]]; m2=ms[n+1]; T=H[m2]/(2*(p[m]-p[m2])); H=[H[i]+2*p[i]*T for i in range(3)]
    n=nep-1
    if q is not None:      # start earlier in the last epoch, when y_beta = 10^-q
        p=[1-float(x) for x in cyc[n]]; b0=ms[n-1]; dT=(H[b0]-q*math.log(10))/(2*p[b0])
        assert dT>0; H=[H[i]-2*p[i]*dT for i in range(3)]
    V=[x for x in cyc[n]]; y=[Dc(-h).exp() for h in H]; z=[E[i]*y[i] for i in range(3)]
    # constraint: solve V_m
    m=ms[n]; i,j=[q for q in range(3) if q!=m]
    F=sum(x*x for x in z)-2*(z[0]*z[1]+z[1]*z[2]+z[0]*z[2])
    V[m]=V[i]+V[j]+(4*V[i]*V[j]-F).sqrt()
    tr=[(V,z)]; ep=n; steps=0
    while ep>=0:
        L=sum(V)/2; ym=max(abs(x) for x in z)/L
        h=-Dc(repr(round(min(3.,0.25+0.12*max(0.,-float(ym.ln())-1)),3)))/L
        a,b=taylor(V,z,h,tol); steps+=1; ns=max(1,int(abs(h*L)/Dc('0.3')))
        for f in range(1,ns+1):
            hh=h*f/ns; V=[horner(c,hh) for c in a]; z=[horner(c,hh) for c in b]; tr.append((V,z))
        top=max(range(3),key=lambda i:abs(z[i]))
        if abs(z[top])/(sum(V)/2)>Dc('0.3') and top==(ms[ep-1] if ep>0 else labels[1]): ep-=1
        if steps>5000: raise RuntimeError('steps')
    return tr[::-1],cyc,ms
# ---------- truncated power series in 3 variables (tau,a,b), total degree <= 3
MON=[(i,j,k) for d in range(4) for i in range(d,-1,-1) for j in range(d-i,-1,-1) for k in [d-i-j]]
IDX={m:n for n,m in enumerate(MON)}; DEG=[sum(m) for m in MON]; NM=len(MON)
PAIRS=[[(p,q,IDX[tuple(x+y for x,y in zip(MON[p],MON[q]))]) for p in range(NM) for q in range(NM) if DEG[p]+DEG[q]<=n] for n in range(4)]
class J:
    __slots__=('c','n')
    def __init__(s,c,n=3): s.c=c; s.n=n
    def __add__(s,o):
        if not isinstance(o,J): c=list(s.c); c[0]=c[0]+o; return J(c,s.n)
        return J([x+y for x,y in zip(s.c,o.c)],min(s.n,o.n))
    __radd__=__add__
    def __neg__(s): return J([-x for x in s.c],s.n)
    def __sub__(s,o): return s+(-o)
    def __rsub__(s,o): return (-s)+o
    def __mul__(s,o):
        if not isinstance(o,J): return J([x*o for x in s.c],s.n)
        n=min(s.n,o.n); r=[0*s.c[0]]*NM; a=s.c; b=o.c
        for p,q,t in PAIRS[n]:
            if a[p] and b[q]: r[t]+=a[p]*b[q]
        return J(r,n)
    __rmul__=__mul__
    def inv(s):
        i0=1/s.c[0]; d=s*i0-1; r=1-d+d*d-d*d*d; return r*i0
    def d(s,v):
        r=[0*s.c[0]]*NM
        for t,m in enumerate(MON):
            if m[v]:
                m2=list(m); m2[v]-=1; r[IDX[tuple(m2)]]=s.c[t]*m[v]
        return J(r,s.n-1)
def const(x,z): return J([x]+[z]*(NM-1))
def var(v,one):
    z=0*one; c=[z]*NM; m=[0,0,0]; m[v]=1; c[IDX[tuple(m)]]=one; return J(c)
def bracket(u,v):  # [E_i,E_j]=e_k E_k
    return [E[k]*(u[(k+1)%3]*v[(k+2)%3]-u[(k+2)%3]*v[(k+1)%3]) for k in range(3)]
def expad(x,B,v):  # exp(-x ad_B) v up to third order
    r=list(v); t=list(v)
    for n in range(1,4):
        t=[c*x*Q(-1,n) if isinstance(x.c[1],(int,Q)) else c*x*(-1)*(1/(0*x.c[0]+n)) for c in bracket(B,t)]; r=[p+q for p,q in zip(r,t)]
    return r
def seedjets(V,z,one):
    zr=0*one; a=[[v] for v in V]; b=[[x] for x in z]
    for n in range(3):
        nv=[sum(b[i][p]*(b[(i+1)%3][n-p]+b[(i+2)%3][n-p]-b[i][n-p]) for p in range(n+1))/(n+1) for i in range(3)]
        nz=[sum(b[i][p]*(a[i][n-p]-a[(i+1)%3][n-p]-a[(i+2)%3][n-p]) for p in range(n+1))/(n+1) for i in range(3)]
        for i in range(3): a[i].append(nv[i]); b[i].append(nz[i])
    def mk(l):
        c=[zr]*NM
        for n in range(4): c[IDX[(n,0,0)]]=l[n]
        return J(c)
    return [mk(l) for l in a],[mk(l) for l in b]
def transformed(V,z,nu,one,C=0,ax=None,seed_only=False):
    """3-jets of the seed data and of the 4-metric g' at the group point where xi has components nu; coords (tau,a,b,psi)"""
    zr=0*one; Vj,zj=seedjets(V,z,one); y=[zj[i]*E[i] for i in range(3)]
    if ax is None: ax=max(range(3),key=lambda i:abs(nu[i])*0+abs(nu[i]))
    p,q=(ax+1)%3,(ax+2)%3
    a=var(1,one); b=var(2,one); un=lambda i:[const(one if i==l else zr,zr) for l in range(3)]
    A,B=un(p),un(q); nj=[const(n,zr) for n in nu]
    mua=expad(b,B,A); mub=B; nuj=expad(b,B,expad(a,A,nj))
    # Killing norm and twist potential
    lam=sum((nuj[i]*nuj[i]*y[i] for i in range(3)),const(zr,zr)); om=sum((nuj[i]*nuj[i]*Vj[i]*E[i] for i in range(3)),const(zr,zr))+C
    vol2=y[0]*y[1]*y[2]; col=[mua,mub]; li=lam.inv()
    gx=[sum((y[i]*nuj[i]*c[i] for i in range(3)),const(zr,zr)) for c in col]
    h=[[const(zr,zr) for _ in range(3)] for _ in range(3)]
    h[0][0]=-(lam*vol2)
    for r in range(2):
        for s in range(2): h[1+r][1+s]=lam*sum((y[i]*col[r][i]*col[s][i] for i in range(3)),const(zr,zr))-gx[r]*gx[s]
    M=[nuj,mua,mub]; Jd=sum((M[0][i]*(M[1][(i+1)%3]*M[2][(i+2)%3]-M[1][(i+2)%3]*M[2][(i+1)%3]) for i in range(3)),const(zr,zr))
    sqh=lam*vol2*Jd
    if seed_only: L2,W2=lam,om
    else: D=(lam*lam+om*om).inv(); L2=lam*D; W2=-(om*D)
    # inverse of h (block)
    det=h[1][1]*h[2][2]-h[1][2]*h[1][2]; di=det.inv(); hi=[[const(zr,zr)]*3 for _ in range(3)]
    hi[0][0]=h[0][0].inv(); hi[1][1]=h[2][2]*di; hi[2][2]=h[1][1]*di; hi[1][2]=hi[2][1]=-(h[1][2]*di)
    L2i=L2.inv(); pre=L2i*L2i*sqh
    gr=[W2.d(v) for v in range(3)]; up=[sum((hi[r][s]*gr[s] for s in range(3)),const(zr,zr)) for r in range(3)]
    F=[[const(zr,zr)]*3 for _ in range(3)]
    for (r,s,t) in ((0,1,2),(1,2,0),(2,0,1)): F[r][s]=pre*up[t]; F[s][r]=-F[r][s]
    closed=F[1][2].d(0)+F[2][0].d(1)+F[0][1].d(2)
    X=[var(v,one) for v in range(3)]; Aj=[]
    for s in range(3):
        tot=const(zr,zr)
        for r in range(3):
            f=J([c/(DEG[t]+2) if DEG[t]<=2 else zr for t,c in enumerate(F[r][s].c)],3); tot=tot+X[r]*f
        Aj.append(tot)
    g=[[None]*4 for _ in range(4)]
    for r in range(3):
        for s in range(3): g[r][s]=h[r][s]*L2i+L2*Aj[r]*Aj[s]
        g[r][3]=g[3][r]=L2*Aj[r]
    g[3][3]=L2
    sqg=sqh*L2i
    return dict(g=g,sqg=sqg,closed=closed,lam=lam,om=om,y=y,V=Vj,L2=L2)
def curvature(g,sqg):
    zr=0*g[3][3].c[0]; one=zr+1; Z=const(zr,zr); R4=range(4)
    G0=[[g[a][b].c[0] for b in R4] for a in R4]
    # numeric inverse by Gauss
    Mx=[row[:]+[one if i==j else zr for j in R4] for i,row in enumerate(G0)]
    for c in R4:
        pv=max(range(c,4),key=lambda r:abs(Mx[r][c])); Mx[c],Mx[pv]=Mx[pv],Mx[c]; f=Mx[c][c]; Mx[c]=[x/f for x in Mx[c]]
        for r in R4:
            if r!=c and Mx[r][c]: f=Mx[r][c]; Mx[r]=[x-f*y for x,y in zip(Mx[r],Mx[c])]
    I0=[row[4:] for row in Mx]
    D=[[J([zr]+g[a][b].c[1:]) for b in R4] for a in R4]
    XX=[[sum((D[c][b]*(-I0[a][c]) for c in R4),Z) for b in R4] for a in R4]
    T=[[const(I0[a][b],zr) for b in R4] for a in R4]; S=T
    for _ in range(3):
        T=[[sum((XX[a][c]*T[c][b] for c in R4),Z) for b in R4] for a in R4]; S=[[S[a][b]+T[a][b] for b in R4] for a in R4]
    gi=S; half=one/2
    d=lambda f,v: f.d(v) if v<3 else J([zr]*NM,f.n-1)
    dg=[[[d(g[a][b],v) for v in R4] for b in R4] for a in R4]
    low=[[[ (dg[a][b][c]+dg[a][c][b]-dg[b][c][a])*half for c in R4] for b in R4] for a in R4]
    Gm=[[[sum((gi[a][e]*low[e][b][c] for e in R4),Z) for c in R4] for b in R4] for a in R4]
    prs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]; Rm={}
    for a in R4:
        for b in R4:
            for (c,e) in prs:
                r=d(Gm[a][b][e],c)-d(Gm[a][b][c],e)
                for f in R4: r=r+Gm[a][c][f]*Gm[f][b][e]-Gm[a][e][f]*Gm[f][b][c]
                Rm[a,b,c,e]=r; Rm[a,b,e,c]=-r
    ric=[[sum((Rm[a,b,a,c] for a in R4 if a!=c),J([zr]*NM,1)) for c in R4] for b in R4]
    U={(x,p):sum((gi[x[1]][e]*Rm[x[0],e,p[0],p[1]] for e in R4),J([zr]*NM,1)) for x in prs for p in prs}
    K1=sum((U[x,p]*U[p,x] for x in prs for p in prs),J([zr]*NM,1))*4
    L={(p,x):g[p[0]][x[0]]*g[p[1]][x[1]]-g[p[0]][x[1]]*g[p[1]][x[0]] for p in prs for x in prs}
    RL={(p,x):sum((L[p,w]*U[w,x] for w in prs),J([zr]*NM,1)) for p in prs for x in prs}  # R_{p x}
    sg={}
    for i,p in enumerate(prs): 
        q=prs[5-i]; pm=p+q; s=1
        for u in range(4):
            for v in range(u): s*= (1 if pm[v]<pm[u] else -1)
        sg[p]=(q,s)
    # K2 = 1/2 eps^{abcd} R_{ab ef} R_{cd}^{ef}: R_{cd}^{ef}=U[(ef),(cd)]
    K2=J([zr]*NM,1)
    for p in prs:
        q,s=sg[p]
        for x in prs: K2=K2+RL[p,x]*U[x,q]*(4*s)
    K2=K2*sqg.inv()
    return dict(ric=ric,K1=K1,K2=K2,Gm=Gm,gi=gi)
def weingarten(g,cu):
    """N' * K^i_j of the slices tau=const at the base point, spatial index order (a,b,psi)"""
    N2=-1/cu['gi'][0][0].c[0]; Gm=cu['Gm']
    sp=(1,2,3); G=[[g[i][j].c[0] for j in sp] for i in sp]
    K=[[N2*Gm[0][i][j].c[0] for j in sp] for i in sp]
    return G,K
def solve3(G,K):
    n=3; M=[G[i][:]+K[i][:] for i in range(n)]
    for c in range(n):
        pv=max(range(c,n),key=lambda r:abs(M[r][c])); M[c],M[pv]=M[pv],M[c]; f=M[c][c]; M[c]=[x/f for x in M[c]]
        for r in range(n):
            if r!=c: f=M[r][c]; M[r]=[x-f*y for x,y in zip(M[r],M[c])]
    return [row[n:] for row in M]
def matmul(A,B): return [[sum(A[i][k]*B[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
def traces(S):
    S2=matmul(S,S); S3=matmul(S2,S); t=lambda A:A[0][0]+A[1][1]+A[2][2]; return t(S),t(S2),t(S3)
def sformula2(V,z,nu):
    """closed formula: symmetric matrix S' in terms of S=diag(b'), n, rho ; returned as traces using unnormalised vectors (rational)"""
    y=[abs(x) for x in z]; B=[(V[i]-V[(i+1)%3]-V[(i+2)%3])/2 for i in range(3)]
    lam=sum(nu[i]**2*y[i] for i in range(3)); om=sum(E[i]*nu[i]**2*V[i] for i in range(3)); F=lam**2+om**2
    c=(om**2-lam**2)/F; s=2*om*lam/F
    n2=[nu[i]**2*y[i]/lam for i in range(3)]; w=sum(n2[i]*(z[(i+1)%3]+z[(i+2)%3]-z[i]) for i in range(3))
    Snn=sum(n2[i]*B[i] for i in range(3)); M=(1-c)*Snn+s*w/2
    # non-orthonormal basis e_i with metric y_i: matrices act on components; n^i=nu_i/sqrt(lam), n_i=nu_i y_i/sqrt(lam)
    # Y_k = eps-rotated gradient of lam: vector Yv^i  (derived below), X^i=(B_i-Snn) nu_i/sqrt(lam)
    X=[(B[i]-Snn)*nu[i] for i in range(3)]          # times 1/sqrt(lam)
    gl=[2*nu[(k+1)%3]*nu[(k+2)%3]*(z[(k+1)%3]-z[(k+2)%3]) for k in range(3)]   # e_k(lam)
    # Y=(abc/2lam) n x grad(lam) in orthonormal frame:  E_i comp = (abc/2lam)(n_j gl_k/a_k - n_k gl_j/a_j), n_j=nu_j a_j/sqrt(lam)
    # coordinate comp (divide by a_i) times sqrt(lam): (1/2lam)( nu_j y_j gl_k - nu_k y_k gl_j )
    Y=[(nu[(i+1)%3]*y[(i+1)%3]*gl[(i+2)%3]-nu[(i+2)%3]*y[(i+2)%3]*gl[(i+1)%3])/(2*lam) for i in range(3)]
    out=[]
    for sgn in (1,-1):
        Cv=[c*X[i]+sgn*s*Y[i] for i in range(3)]
        nn=[[nu[i]*nu[j]*y[j]/lam for j in range(3)] for i in range(3)]; P=[[(1 if i==j else 0)-nn[i][j] for j in range(3)] for i in range(3)]
        Sd=[[B[i] if i==j else 0*B[0] for j in range(3)] for i in range(3)]
        PSP=matmul(P,matmul(Sd,P))
        Sp=[[nn[i][j]*(Snn-M)+PSP[i][j]+M*P[i][j]+(nu[i]*Cv[j]*y[j]+Cv[i]*nu[j]*y[j])/lam for j in range(3)] for i in range(3)]
        out.append(Sp)
    return out
# ---------------------------------------------------------------- explicit spike metric
def spike_metric_jets():
    R,r,m,N,w,s,z=ring('r,m,N,w,s,z',QQ)
    k=1-r-m
    def tr(f,n): return R.from_dict({e:c for e,c in f.items() if e[4]+e[5]<=n}) if f else R(0)
    def mul(a,b,n=3): return tr(a*b,n)
    def ex(c): # exp(-2 c s) 3-jet
        t=-2*c*s; return 1+t+t**2/2+t**3/6
    def inv(f): # f=1+nilpotent
        d=f-1; return 1-d+mul(d,d)-mul(d,mul(d,d))
    E1,E2,E3,E0=ex(r),ex(m),ex(k),ex(R(1))
    lam=N*E1+(1-N)*E2; lam=lam
    om=w*z
    F=tr(lam**2+om**2,3)
    L4=N*(1-2*r*s+2*r**2*s**2-QQ(4,3)*r**3*s**3+QQ(2,3)*r**4*s**4)+(1-N)*(1-2*m*s+2*m**2*s**2-QQ(4,3)*m**3*s**3+QQ(2,3)*m**4*s**4)
    Ls=mul(L4.diff(s),inv(lam))
    # (E1E2-1)/(2(r+m)) = -s + (r+m)s^2 - 2/3 (r+m)^2 s^3
    q=r+m
    A=tr(w*z**2*Ls,3)+w*(-s+q*s**2-QQ(2,3)*q**2*s**3)
    lp=mul(lam,inv(F))
    g=[[R(0)]*4 for _ in range(4)]
    g[0][0]=-mul(F,E0); g[1][1]=mul(F,E3); g[2][2]=lp; g[2][3]=g[3][2]=mul(lp,A); g[3][3]=mul(lp,mul(A,A))+mul(mul(F,mul(E1,E2)),inv(lam))
    eta=[-1,1,1,1]; I4=range(4)
    D=[[g[a][b]-(eta[a] if a==b else 0) for b in I4] for a in I4]
    def mm(X,Y,n): return [[tr(sum((X[a][c]*Y[c][b] for c in I4),R(0)),n) for b in I4] for a in I4]
    X=[[-eta[a]*D[a][b] for b in I4] for a in I4]
    P=[[R(int(a==b)) for b in I4] for a in I4]; S=[row[:] for row in P]
    for _ in range(3):
        P=mm(P,X,3); S=[[S[a][b]+P[a][b] for b in I4] for a in I4]
    Gi=[[S[a][b]*eta[b] for b in I4] for a in I4]
    v=(s,z)
    def d(f,i): return f.diff(v[i]) if i<2 else R(0)
    low=[[[ (d(g[a][b],c)+d(g[a][c],b)-d(g[b][c],a))/2 for c in I4] for b in I4] for a in I4]
    Gam=[[[tr(sum((Gi[a][e]*low[e][b][c] for e in I4),R(0)),2) for c in I4] for b in I4] for a in I4]
    prs=[(0,1),(0,2),(0,3),(1,2),(1,3),(2,3)]
    def riem(a,b,c,e): return tr(d(Gam[a][b][e],c)-d(Gam[a][b][c],e)+sum((Gam[a][c][f]*Gam[f][b][e]-Gam[a][e][f]*Gam[f][b][c] for f in I4),R(0)),1)
    Rm={(a,b,p):riem(a,b,*p) for a in I4 for b in I4 for p in prs}
    def rr(a,b,c,e): return R(0) if c==e else (Rm[a,b,(c,e)] if c<e else -Rm[a,b,(e,c)])
    # order lex r>m>N>w: LT of second is not w^2; reduce w by hand
    def redw(f):
        out=R(0); w2=4*N*(1-N)*(r-m)**2
        for e,c in f.items():
            e=list(e); n=e[3]//2; e[3]%=2
            out+=R.from_dict({tuple(e):c})*w2**n
        return out.rem([r*r+r*m+m*m-r-m])
    ric=[redw(tr(sum((rr(a,b,a,c) for a in I4),R(0)),1)) for b in I4 for c in I4]
    RIC_OK=all(x==0 for x in ric)
    up=lambda a,b,p: tr(sum((Gi[b][e]*Rm[a,e,p] for e in I4),R(0)),1)      # R^{ab}_p
    U={(x,p):up(x[0],x[1],p) for x in prs for p in prs}
    K1=redw(tr(4*sum((U[x,p]*U[p,x] for x in prs for p in prs),R(0)),1))
    def lowp(p,x): return tr(g[p[0]][x[0]]*g[p[1]][x[1]]-g[p[0]][x[1]]*g[p[1]][x[0]],1)
    RL={(p,q_):tr(sum((lowp(p,x)*U[x,q_] for x in prs),R(0)),1) for p in prs for q_ in prs}
    # K2 = 1/2 eps^{abcd}R_{ab ef}R_{cd}^{ef}; eps^{..}=[abcd]/sqrt|g|, factor irrelevant at first order since K2(0)=0
    K2=R(0)
    for p in prs:
        for q_ in prs:
            e=sp.LeviCivita(*p,*q_)
            if e: K2+=4*int(e)*tr(sum((RL[p,x]*U[x,q_] for x in prs),R(0)),1)  # R_{ab ef}R^{ef}_{cd}
    K2=redw(tr(K2,1))
    return RIC_OK,K1.as_expr(),K2.as_expr()
# ---------------------------------------------------------------- helpers for the numerical run
def eig(Sp):
    """eigenvalues of S'/tr S' (all real, S' is symmetric for the slice metric), from its power traces"""
    t1,t2,t3=traces(Sp); a2=float(t2/t1**2); a3=float(t3/t1**3)
    e2=(1-a2)/2; e3=(1-3*a2+2*a3)/6
    p=e2-1/3.; q=-2/27.+e2/3-e3; r=math.sqrt(max(-p/3,0)); arg=max(-1,min(1,(3*q/(2*p*r)) if r>1e-12 else 0))
    return sorted(1/3.+2*r*math.cos(math.acos(arg)/3-2*math.pi*k/3) for k in range(3))
def light(V,z,nu):
    L=sum(V)/2; V=[v/L for v in V]; z=[x/L for x in z]; y=[abs(x) for x in z]
    lam=sum(nu[i]**2*y[i] for i in range(3)); om=sum(E[i]*nu[i]**2*V[i] for i in range(3))
    return eig(sformula2(V,z,nu)[0]),abs(om)/lam,[nu[i]**2*y[i]/lam for i in range(3)]
HPF=3.5   # working digits of the direct computation: HPF times the largest exponent of y, plus 80
def heavy(V,z,nu):
    """direct computation from the 3-jet of the 4-metric: spectrum, |Ricci|, scale-free invariants, gradient quantity G"""
    old=getcontext().prec; getcontext().prec=max(old,int(-HPF*min(float(abs(x).ln()) for x in z)/math.log(10))+80)
    try:
        # the constraint is imposed again in the higher precision (largest V from the other two)
        m=max(range(3),key=lambda i:V[i]); i,j=(m+1)%3,(m+2)%3; F=sum(x*x for x in z)-2*(z[0]*z[1]+z[1]*z[2]+z[0]*z[2])
        V=list(V); s=(4*V[i]*V[j]-F).sqrt(); V[m]=min((V[i]+V[j]+s,V[i]+V[j]-s),key=lambda x:abs(x-V[m]))
        L=sum(V)/2; V=[v/L for v in V]; z=[x/L for x in z]
        T=transformed(V,z,nu,Dc(1)); cu=curvature(T['g'],T['sqg']); G,K=weingarten(T['g'],cu); W=solve3(G,K); trS=W[0][0]+W[1][1]+W[2][2]
        N2=-1/cu['gi'][0][0].c[0]; H2=trS**2/N2; Gi=solve3(G,[[Dc(int(i==j)) for j in range(3)] for i in range(3)])
        d=[cu['K2'].d(1).c[0],cu['K2'].d(2).c[0],Dc(0)]; g2=sum(Gi[i][j]*d[i]*d[j] for i in range(3) for j in range(3))
        ric=max(abs(cu['ric'][a][b].c[0]) for a in range(4) for b in range(4))/H2
        return eig(W),float(ric),float(cu['K1'].c[0]/H2**2),float(cu['K2'].c[0]/H2**2),float((g2/H2**5).sqrt()),float(abs(trS))
    finally: getcontext().prec=old
def dist(a,b): return max(abs(x-y) for x,y in zip(sorted(a),sorted(b)))
RESULT={}
def claim(n,ok,text):
    RESULT[n]=ok; print('CLAIM %d: %s  %s'%(n,'PASS' if ok else 'FAIL',text),flush=True)
def info(*a): print('   ',*a,flush=True)

def random_state(rng,exact=True):
    rq=lambda lo,hi: Q(rng.randint(int(lo*12),int(hi*12)),12)
    y=[rq(.3,2) for _ in range(3)]; z=[E[i]*y[i] for i in range(3)]; B2,B3=-rq(.2,2),-rq(.2,2)
    F=sum(x*x for x in z)-2*(z[0]*z[1]+z[1]*z[2]+z[0]*z[2]); B1=(F/4-B2*B3)/(B2+B3); B=[B1,B2,B3]
    return [-(B[(i+1)%3]+B[(i+2)%3]) for i in range(3)],z,[rq(-2,2) or Q(1) for _ in range(3)]

def exact_part():
    import sympy as sp
    ok1=True; z=sp.symbols('z1:4'); V=sp.symbols('V1:4'); al=[(0,1,2),(1,2,0),(2,0,1)]
    ex=lambda f: sp.expand(f)==0
    F=sum(x*x for x in z)-2*(z[0]*z[1]+z[1]*z[2]+z[0]*z[2]); G=2*(V[0]*V[1]+V[1]*V[2]+V[0]*V[2])-sum(x*x for x in V)
    B=[(V[i]-V[j]-V[k])/2 for i,j,k in al]; dB=[((z[j]-z[k])**2-z[i]**2)/2 for i,j,k in al]
    dV=[z[i]*(z[j]+z[k]-z[i]) for i,j,k in al]
    # reduced system
    for i,j,k in al:
        ok1&=ex(-(dB[j]+dB[k])-dV[i]) and ex(B[j]+B[k]+V[i]) and ex(4*V[i]*V[j]-G-(V[k]-V[i]-V[j])**2)
        Y=V[i]-V[j]-V[k]; ok1&=ex(G-(4*V[j]*V[k]-Y**2)) and ex(dV[i]-dV[j]-dV[k]-(-z[i]**2+(z[j]-z[k])**2))
    ok1&=ex(4*(B[0]*B[1]+B[1]*B[2]+B[0]*B[2])-G) and ex(sum(dV)+F)
    D=lambda f: sum(sp.diff(f,V[i])*dV[i]+sp.diff(f,z[i])*2*B[i]*z[i] for i in range(3))
    ok1&=ex(D(G-F)-0) or ex(sp.simplify(D(G-F)))      # constraint propagates
    info('reduced system, sign lemma, constraint propagation: exact identities',ok1)
    # Kasner algebra in the variable u
    u=sp.symbols('u',positive=True); d=1+u+u*u; p1,p2,p3=-u/d,(1+u)/d,u*(1+u)/d
    kas=lambda q,a: [((-q[a]) if i==a else q[i]+2*q[a])/(1+2*q[a]) for i in range(3)]
    z0=lambda f: sp.simplify(f)==0
    ok3=z0((1-p1)*d-(1+u)**2) and z0((1-p2)*d-u**2) and z0((1-p3)*d-1)
    # one bounce on the axis with p1: w_i=sqrt(1-p_i) of the others keep their ratio, w_1 -> |w_2-w_3|
    q=kas([p1,p2,p3],0); ok3&=z0((1-q[1])/(1-q[2])-u**2) and z0((1-q[0])/(1-q[2])-(u-1)**2)
    # centre exponents before the crossing: (-r,p_i+2r)/(1+2r) is the previous Kasner state
    ok3&=all(z0(kas(q,0)[i]-[p1,p2,p3][i]) for i in range(3))
    # ideal bounce: lam^2+om^2 is linear in V, exponents at the centre do not move; bound for tr S'
    x,Vp,Vm,a,b,V0=sp.symbols('x Vp Vm a b V0',positive=True)   # x=V, Vp=V^+, Vm=V^-
    y2=(Vm-x)*(x-Vp)
    ok3&=ex(y2+(x-Vp)**2-(x-Vp)*(Vm-Vp)) and ex(y2+(x-Vm)**2-(Vm-x)*(Vm-Vp))
    Mb=sp.simplify(-y2*sp.diff(sp.log(y2+(x-Vp)**2),x)/2); Ma=sp.simplify(-y2*sp.diff(sp.log(y2+(x-Vm)**2),x)/2)
    ok3&=z0((x-a-b)/2-Mb-(Vm-a-b)/2) and z0((a-x-b)/2+Mb-(a-Vm-b)/2) and z0((x-a-b)/2-Ma-(Vp-a-b)/2) and z0((a-x-b)/2+Ma-(a-Vp-b)/2)
    g=Vm+Vp-2*x; ok3&=ex(g**2+4*y2-(Vm-Vp)**2)
    # exponents during the crossing: trace and determinant of the 2x2 block, Kasner relation
    r,pm,qq=sp.symbols('r pm qq'); X2=(r-qq)*(qq-pm); Tm=sp.Matrix([[-qq,0],[0,r+pm+qq]])
    det=-qq*(r+pm+qq)-X2; pk=1-r-pm
    tr2=(r+pm)**2-2*det+(pk+2*qq)**2-(1+2*qq)**2; ok3&=ex(sp.expand(tr2)-sp.expand(r**2+pm**2+pk**2-1))
    ok3&=z0(sp.diff((pk+2*qq)/(1+2*qq),qq)-2*(1-pk)/(1+2*qq)**2)
    phi=(1+sp.sqrt(5))/2; sb=lambda f: sp.nsimplify(sp.simplify(f.subs(u,phi)))
    ok3&=z0(sb(p2)-sp.Rational(1,2)) and z0(sb(-p2/p1)-phi) and z0(sb(-p3/p1)-phi**2)
    info('Kasner algebra, bounce at the centre, crossing exponents, golden cycle: exact identities',ok3)
    # explicit spike metric
    ric0,K1,K2=spike_metric_jets(); r_,m_,N_,w_,s_,z_=sp.symbols('r m N w s z')
    c1=sp.diff(K1,s_); c2=sp.cancel(sp.diff(K2,z_)/w_)
    ok4=ric0 and K2.subs(z_,0)==0 and sp.diff(K1,z_)==0
    ok4&=ex(c2.subs(N_,0)+32*m_**2*(3*m_+1)*(7*m_+2)) and ex(c1.subs(N_,0)-64*m_**2*(3*m_+1)*(2*m_+1)**2)
    ok4&=sp.solve(sp.together(7*p1+2),u)==[sp.Rational(1,2),2]
    Qs=N_**2*(108*m_**4+108*m_**3*r_-36*m_**3-108*m_**2*r_-72*m_**2-36*m_*r_+36*m_+36*r_)+N_*(-129*m_**4-87*m_**3*r_+57*m_**3+87*m_**2*r_)+21*m_**4+13*m_**3+2*m_**2
    ok4&=ex(K2+32*w_*z_*Qs)      # Lemma 6.3
    info('explicit spike metric: Ricci one-jet zero at the centre, K2_z(N=0) and K1_s(N=0) as stated',ok4)
    P=sp.lambdify((r_,m_,N_),c2,'math'); K10=sp.lambdify((r_,m_,N_),K1.subs({s_:0,z_:0}),'math')
    return ok1,ok3,ok4,P,K10

def vacuum_part():
    rng=random.Random(11); ok=True; neg=True
    zero=lambda j,n: all(j.c[t]==0 for t in range(NM) if DEG[t]<=n)
    for trial in range(4):
        V,z,nu=random_state(rng); T=transformed(V,z,nu,Q(1)); cu=curvature(T['g'],T['sqg'])
        a=zero(T['closed'],1) and all(zero(cu['ric'][i][j],1) for i in range(4) for j in range(4))
        G,K=weingarten(T['g'],cu); W=traces(solve3(G,K)); b=W==traces(sformula2(V,z,nu)[0]); ok&=a and b
        Vb=[V[0]+Q(1,7),V[1],V[2]]; T=transformed(Vb,z,nu,Q(1)); cu=curvature(T['g'],T['sqg'])
        c=any(cu['ric'][i][j].c[0]!=0 for i in range(4) for j in range(4)); neg&=c
        info('random rational state %d: Ricci one-jet of the image is zero and dF=0: %s, slice formula exact: %s, broken constraint detected: %s'%(trial,a,b,c))
    return ok,neg

def star_check(tr,cyc,ms):
    """estimate (*): |V/Lam - v^(n)| <= C (ymax/Lam)^2 ; returns rows with epoch index and the statistics"""
    n=0; rows=[]; st={}; cres=Dc(0)
    for V,z in tr:
        L=sum(V)/2; y=[abs(x)/L for x in z]; top=max(range(3),key=lambda i:y[i]); ym=y[top]
        if n+1<len(cyc) and top==ms[n] and ym>=Dc('0.3'): n+=1
        rows.append((n,V,z,ym))
        G=2*(V[0]*V[1]+V[1]*V[2]+V[0]*V[2])-sum(x*x for x in V); F=sum(x*x for x in z)-2*(z[0]*z[1]+z[1]*z[2]+z[0]*z[2]); cres=max(cres,abs(G-F)/L**2)
        if ym<Dc('0.05'):
            s=st.setdefault(n,[0.,ym]); s[0]=max(s[0],float(max(abs(V[i]/L-cyc[n][i]) for i in range(3))/ym**2)); s[1]=min(s[1],ym)
    return rows,st,float(cres)
def visit(e,rows,cyc,ms,x0,x1,REL,P,tol=1e-3,heavy_on=True):
    """one returning epoch e at the fixed centre x0 and the fixed neighbour x1"""
    pr=lambda n:[1-float(x) for x in cyc[n]]; b,mm=ms[e-1],ms[e]; r,pm=pr(e)[b],pr(e)[mm]
    idx=lambda n:[i for i,q in enumerate(rows) if q[0]==n]
    quiet=lambda n: min(idx(n),key=lambda i:rows[i][3])
    o=dict(epoch=e,depth=float(min(rows[i][3] for i in idx(e)).log10()),before=0.,after=0.,nbr=0.,rho=0.,Gn=0.,ric=0.,Gc=[],pts=0)
    for i in range(quiet(e-1),quiet(e+1)+1):
        nq,V,z,ym=rows[i]; ec,rc,n2=light(V,z,x0)
        if nq==e and ym<Dc('0.01'):
            o['rho']=max(o['rho'],float(rc/ym))
            if ym<REL/1000: o['nbr']=max(o['nbr'],dist(light(V,z,x1)[0],pr(e))); o['pts']+=1
        if nq==e and n2[b]<1-tol and n2[mm]<1-tol:
            if not heavy_on: continue
            h=heavy(V,z,x0); hn=heavy(V,z,x1); o['ric']=max(o['ric'],h[1],hn[1]); o['Gn']=max(o['Gn'],hn[4])
            NN=float(n2[b]); q_=NN*r+(1-NN)*pm; w=2*math.sqrt(NN*(1-NN))*(r-pm)
            o['Gc'].append((h[4],w*abs(P(r,pm,NN))/(1+2*q_)**5))
        elif nq<e or (nq==e and n2[b]>=1-tol): o['before']=max(o['before'],dist(ec,pr(e-1)))
        else: o['after']=max(o['after'],dist(ec,pr(e+1)))
    return o
def centre(v,REL):
    """squares of nu at a point of S (signs + + -) and at a neighbour"""
    N=[Dc(1),Dc(1),(v[0]+v[1])/v[2]]; return [x.sqrt() for x in N],[N[0].sqrt(),N[1].sqrt(),(N[2]*(1+REL)).sqrt()]
# ---------------------------------------------------------------- main program
L0,PREC,QS=3.0,175,80          # height at the start, decimal digits, y_beta=10^-QS at the start of the backward run
REL=Dc('1e-3')                 # relative distance of the neighbour: nu_3^2 is changed by the factor 1+REL
def main():
    t0=time.time(); ok1,ok3,ok4,P,K10=exact_part(); ok2,neg2=vacuum_part()
    getcontext().prec=PREC
    tr,cyc,ms=run(1+Dc(2).sqrt(),(0,1,2),7,L0,PREC,None,QS)
    rows,st,cres=star_check(tr,cyc,ms); info('seed near the cycle 1+sqrt2, sqrt2: %d states, constraint residual %.1e'%(len(tr),cres))
    for n in sorted(st): info('epoch %d (u=%s): max |V/Lam-v|/(ymax/Lam)^2 = %.3f, smallest ymax/Lam = 10^%.1f'%(n,'sqrt2' if n%2 else '1+sqrt2',st[n][0],float(st[n][1].log10())))
    num1=len(st)>=6 and max(s[0] for s in st.values())<2 and st[5][1]<Dc('1e-76') and cres<1e-150
    claim(1,ok1 and num1,'reduced seed equations exact, bound (3.1) seen with constant below 2 in epochs %d to %d, ymax/Lam below 1e-76 in epoch 5 (numerical). All epochs: proof.md, Theorem 1'%(min(st),max(st)))
    claim(2,ok2 and neg2,'image metric Ricci-flat to first order at 4 random rational states, formula (4.6) exact, broken constraint is rejected')
    num3=num4=True; res=[]
    for cls,eps in ((1,(5,)),(3,(3,))):
        x0,x1=centre(cyc[cls],REL)
        for e in eps:
            o=visit(e,rows,cyc,ms,x0,x1,REL,P); g=o['Gc']; err=max(abs(a-b) for a,b in g); top=max(a for a,b in g); res.append((e,o,err,top))
            info('epoch %d, depth 10^%.1f: centre-p(n-1) up to the crossing %.1e, centre-p(n+1) after it %.1e, neighbour-p(n) %.1e (%d states)'%(e,o['depth'],o['before'],o['after'],o['nbr'],o['pts']))
            info('   |omega|/lambda <= %.2f ymax/Lam, G centre max %.3f, |G-G_*| <= %.1e, G neighbour <= %.1e, |Ricci|/H^2 <= %.1e'%(o['rho'],top,err,o['Gn'],o['ric']))
            num3&=o['before']<5e-3 and o['after']<5e-3 and o['nbr']<1e-5 and o['pts']>50 and o['rho']<5
            num4&=err<1e-9 and top>100 and o['Gn']<1e-15 and o['ric']<1e-100
    # negative controls: a point that is not on S, and a potential shifted by a constant, do not give a centre
    y0,_=centre(cyc[1],REL); bad=visit(3,rows,cyc,ms,y0,y0,REL,P,heavy_on=False)
    info('negative control, a point of S_1 followed in epoch 3 (not in its class): distance from p(n-1) up to the crossing %.2f'%bad['before'])
    x0,_=centre(cyc[3],REL); V,z=[(q[1],q[2]) for q in rows if q[0]==3][len([1 for q in rows if q[0]==3])//2]; L=sum(V)/2
    lam=sum(x0[i]**2*abs(z[i]) for i in range(3))/L; om=sum(E[i]*x0[i]**2*V[i] for i in range(3))/L; shifted=float((abs(om+Dc('1e-3'))/lam).log10())
    info('negative control, omega shifted by 0.001 Lam: log10 |omega|/lambda = %.1f instead of %.1f'%(shifted,float((abs(om)/lam).log10())))
    claim(3,ok3 and num3 and bad['before']>.05 and shifted>5,'exponent identities exact, transitions of the centre and epochs of the neighbour seen in epochs 3 and 5 (numerical). Infinitely many: proof.md, Theorem 3')
    claim(4,ok4 and num4,'invariants of the spike metric (6.1) exact, G at the centre equals G_* to 1e-9 in epochs 3 and 5 (numerical). Limit and inhomogeneity: proof.md, Theorem 4')
    # singularity: size of ell=N'/Lam and K1 at the centre just after the bounces 2..6
    x0,_=centre(cyc[3],REL); last=None; good=True; out=[]
    lvol=[]
    for n,V,z,ym in rows: lvol.append((n,sum(abs(x).ln() for x in z)/2,sum(V)/2))
    for n in range(2,7):
        idx=[i for i,q in enumerate(rows) if q[0]==n and q[3]<Dc('0.01')]
        if not idx: continue
        nq,V,z,ym=rows[idx[0]]; L=sum(V)/2; lam=sum(x0[i]**2*abs(z[i]) for i in range(3)); om=sum(E[i]*x0[i]**2*V[i] for i in range(3))
        lell=float((lvol[idx[0]][1]+(lam**2+om**2).ln()/2-L.ln())/Dc(10).ln()); h=heavy(V,z,x0); lK=-4*lell+math.log10(h[2]*h[5]**4) if h[2]>0 else float('nan')
        out.append((n,lell,lK)); good&=h[2]>0.1 and (last is None or lK>last); last=lK
    info('centre just after bounce n, log10 of N\'/Lam and of the Kretschmann scalar K1:',', '.join('n=%d: %.1f, %.1f'%o for o in out))
    claim(5,good and len(out)>=4 and last>100,'Kretschmann scalar of the image grows at the centre after bounces 2 to 6 (numerical). Blow-up on all timelines and spacelike boundary: proof.md, Theorem 5')
    info('total time %.0f s'%(time.time()-t0)); bad=[n for n in RESULT if not RESULT[n]]; sys.exit(1 if bad or len(RESULT)!=5 else 0)
if __name__=='__main__': main()
