# Checks for "periods 1 and 2 determine a generic endomorphism of P^N". Run: python3 -I verify.py
# Ranks are computed modulo the prime p. A rank modulo p is a lower bound for the rank in characteristic 0.
import sys, random
from itertools import product, combinations
from math import comb, factorial
import sympy as sp
p=2147483647
def exps(deg,m=3): return [e for e in product(range(deg+1),repeat=m) if sum(e)==deg]
def rref(A):
    A=[[x%p for x in r] for r in A]; piv=[]; r=0
    if not A: return A,piv
    for c in range(len(A[0])):
        k=next((i for i in range(r,len(A)) if A[i][c]),None)
        if k is None: continue
        A[r],A[k]=A[k],A[r]; iv=pow(A[r][c],-1,p); A[r]=[x*iv%p for x in A[r]]
        for i in range(len(A)):
            if i!=r and A[i][c]:
                f=A[i][c]; A[i]=[(x-f*y)%p for x,y in zip(A[i],A[r])]
        piv.append(c); r+=1
        if r==len(A): break
    return A[:r],piv
def rank(A): return len(rref(A)[1])
def kernel(A,n):
    R,piv=rref(A); free=[c for c in range(n) if c not in piv]; out=[]
    for f in free:
        v=[0]*n; v[f]=1
        for i,c in enumerate(piv): v[c]=-R[i][f]%p
        out.append(v)
    return out
class Alg:
    """F_p[T]/(chi), chi monic of degree s given by its low coefficients"""
    def __init__(s,low): 
        s.n=len(low); s.low=[x%p for x in low]
        s.pw=[]; v=[0]*s.n; v[0]=1
        for k in range(2*s.n): s.pw.append(v); v=s.shift(v)
        s.tr=[sum(s.mul([0]*j+[1]+[0]*(s.n-1-j),s.pw[k])[j] for j in range(s.n))%p for k in range(s.n)]
    def shift(s,v):
        t=v[-1]; w=[0]+v[:-1]; return [(a-t*b)%p for a,b in zip(w,s.low)]
    def mul(s,a,b):
        c=[0]*(2*s.n-1)
        for i,x in enumerate(a):
            if x:
                for j,y in enumerate(b): c[i+j]+=x*y
        out=[x%p for x in c[:s.n]]
        for k in range(s.n,2*s.n-1):
            x=c[k]%p
            if x:
                w=s.pw[k]; out=[(o+x*y)%p for o,y in zip(out,w)]
        return out
    def one(s,c=1): return [c%p]+[0]*(s.n-1)
    def inv(s,a):
        cols=[]; v=a
        for k in range(s.n): cols.append(v); v=s.shift(v)
        M=[[cols[j][i] for j in range(s.n)]+[1 if i==0 else 0] for i in range(s.n)]
        R,piv=rref(M)
        if piv!=list(range(s.n)): raise ZeroDivisionError
        return [R[i][s.n] for i in range(s.n)]
    def trace(s,a): return sum(x*y for x,y in zip(a,s.tr))%p
def add(a,b,c=1): return [(x+c*y)%p for x,y in zip(a,b)]
def fixed_algebra(F,d):
    """F: 3 dicts exponent->coeff. returns algebra and coordinates x=(1,T,g(T)) of the fixed points"""
    s=d*d+d+1; k=2*d+1
    def quot(k):
        mons=exps(k); ix={e:i for i,e in enumerate(mons)}; rows=[]
        for i,j in ((0,1),(0,2),(1,2)):
            for mu in exps(k-d-1):
                v=[0]*len(mons)
                for e,c in F[i].items():
                    f=list(a+b for a,b in zip(e,mu)); f[j]+=1; v[ix[tuple(f)]]+=c
                for e,c in F[j].items():
                    f=list(a+b for a,b in zip(e,mu)); f[i]+=1; v[ix[tuple(f)]]-=c
                rows.append(v)
        R,piv=rref(rows); nb=[i for i in range(len(mons)) if i not in piv]
        red={}
        for a,c in enumerate(piv): red[c]=[-R[a][b]%p for b in nb]
        for a,b in enumerate(nb): red[b]=[1 if t==a else 0 for t in range(len(nb))]
        return mons,ix,nb,red
    m1,ix1,nb1,red1=quot(k); m2,ix2,nb2,red2=quot(k+1)
    assert len(nb1)==s and len(nb2)==s
    def mult(j):  # matrix Q_k -> Q_{k+1}, columns = images
        cols=[]
        for b in nb1:
            e=list(m1[b]); e[j]+=1; cols.append(red2[ix2[tuple(e)]])
        return [[cols[c][i] for c in range(s)] for i in range(s)]
    X=[mult(j) for j in range(3)]
    # solve X0 * M = X1, X0 * N = X2
    R,piv=rref([X[0][i]+X[1][i]+X[2][i] for i in range(s)]); assert piv==list(range(s))
    M=[r[s:2*s] for r in R]; Nn=[r[2*s:] for r in R]
    mv=lambda A,v:[sum(a*b for a,b in zip(r,v))%p for r in A]
    rnd=random.Random(1); v=[rnd.randrange(p) for _ in range(s)]; kr=[v]
    for _ in range(s): kr.append(mv(M,kr[-1]))
    w=mv(Nn,v)
    R,piv=rref([[kr[c][i] for c in range(s)]+[kr[s][i],w[i]] for i in range(s)]); assert piv==list(range(s))
    alg=Alg([-R[i][s] for i in range(s)]); T=[0,1]+[0]*(s-2); g=[R[i][s+1] for i in range(s)]
    # chi squarefree: chi'(T) invertible
    low=alg.low+[1]; der=[(i*low[i])%p for i in range(1,s+1)]; alg.inv(der)
    return alg,[alg.one(),T,g]
class Data:
    def __init__(D,F,d,L=None,alg=None,x=None,base=None):
        D.d=d; r=D.r=d-1
        if alg is None: alg,x=fixed_algebra(F,d)
        D.alg=alg; D.x=x; mul=alg.mul
        pw=[[alg.one()] for _ in range(3)]
        for j in range(3):
            for _ in range(d): pw[j].append(mul(pw[j][-1],x[j]))
        D.mon=lambda e: mul(mul(pw[0][e[0]],pw[1][e[1]]),pw[2][e[2]])
        D.Ed=exps(d); D.Er=exps(r); D.md={}
        def mon(e):
            if min(e)<0: return None
            if e not in D.md: D.md[e]=D.mon(e)
            return D.md[e]
        D.m=mon
        if L is not None:
            F=[dict(f) for f in F]
            for i in range(3):
                for e,c in zip(D.Er,L):
                    f=list(e); f[i]+=1; F[i][tuple(f)]=(F[i].get(tuple(f),0)+c)%p
        D.F=F; zero=[0]*alg.n
        def ev(f):
            o=zero
            for e,c in f.items():
                if c: o=add(o,mon(e),c)
            return o
        def dd(f,j):
            g={}
            for e,c in f.items():
                if e[j]:
                    h=list(e); h[j]-=1; g[tuple(h)]=c*e[j]%p
            return g
        lam=ev(F[0])
        for i in range(3): assert ev(F[i])==mul(lam,x[i])
        D.lam=lam; M=[[ev(dd(F[i],j)) for j in range(3)] for i in range(3)]
        for i in range(3): M[i][i]=add(M[i][i],lam,-1)
        H2=[[[ev(dd(dd(F[i],j),k)) for k in range(3)] for j in range(3)] for i in range(3)]
        A=[[M[i][j] if j else [-c%p for c in x[i]] for j in range(3)] for i in range(3)]
        cof=lambda i,j: add(mul(A[(i+1)%3][(j+1)%3],A[(i+2)%3][(j+2)%3]),mul(A[(i+1)%3][(j+2)%3],A[(i+2)%3][(j+1)%3]),-1)
        det=zero
        for j in range(3): det=add(det,mul(A[0][j],cof(0,j)))
        di=alg.inv(det); Ai=[[mul(di,cof(j,i)) for j in range(3)] for i in range(3)]
        t1=add(add(add(M[0][0],M[1][1]),M[2][2]),lam,-r); l2=mul(lam,lam); t2=zero
        for i in range(3):
            for j in range(3): t2=add(t2,mul(M[i][j],M[j][i]))
        t2=add(t2,l2,-r*r); D.t1=t1;D.t2=t2
        D.rowsC=[[],[]]; D.rowD=[]; D.kap=[]; ih=pow(2,-1,p)
        D.detB=[c*ih%p for c in add(mul(t1,t1),t2,-1)]  # times lam^-2
        t1i=alg.inv(t1); D.li=alg.inv(lam)
        # contractions: trace of (D2F.v) and of M*(D2F.v) for v=e_k
        c1=[zero]*3;c2=[zero]*3
        for k in range(3):
            for i in range(3):
                c1[k]=add(c1[k],H2[i][i][k])
                for j in range(3): c2[k]=add(c2[k],mul(M[j][i],H2[i][j][k]))
        trM=add(add(M[0][0],M[1][1]),M[2][2])
        # response of (lamdot, x1dot, x2dot) to H=e_i*(unit): -(A^-1)[:,i]
        u1=[];u2=[]
        for i in range(3):
            ld=[-c%p for c in Ai[0][i]]; xd=[None]+[[-c%p for c in Ai[k][i]] for k in (1,2)]
            a=zero;b=zero
            for k in (1,2): a=add(a,mul(c1[k],xd[k])); b=add(b,mul(c2[k],xd[k]))
            a=add(a,ld,-3-r); b=add(b,mul(trM,ld),-1); b=[2*c%p for c in b]; b=add(b,mul(lam,ld),-2*r*r)
            u1.append((a,b,ld))
        for i in range(3):
            for e in D.Ed:
                h=mon(e); dh=[]
                for j in range(3):
                    f=list(e); f[j]-=1; dh.append([e[j]*c%p for c in mon(tuple(f))] if e[j] else zero)
                a,b,ld=u1[i]; td1=add(dh[i],mul(a,h)); z=zero
                for j in range(3): z=add(z,mul(M[j][i],dh[j]))
                td2=add([2*c%p for c in z],mul(b,h)); ldh=mul(ld,h)
                D.rowsC[0].append(add(mul(td1,lam),mul(t1,ldh),-1)); D.rowsC[1].append(add(mul(td2,lam),mul(t2,ldh),-2))
                D.rowD.append(add(mul(td2,t1),mul(t2,td1),-2)); D.kap.append(add(mul(td1,t1i),mul(ldh,D.li),-1))
    def eq(D,cols): return [[c[i] for c in cols] for i in range(D.alg.n)]
    def rankC(D): return rank(D.eq(D.rowsC[0])+D.eq(D.rowsC[1]))
    def kerD(D): return kernel(D.eq(D.rowD),3*len(D.Ed))
    def A0(D):
        """L in S_r with L|X in the radical of q on kappa(ker dD); also rank of q"""
        mul=D.alg.mul; K=D.kerD(); n=D.alg.n
        W=[[sum(c*D.kap[j][i] for j,c in enumerate(v) if c)%p for i in range(n)] for v in K]
        W,_=rref(W); wt=mul(mul(D.lam,D.lam),D.alg.inv(D.detB)); WW=[mul(w,wt) for w in W]
        q=[[D.alg.trace(mul(a,b)) for b in W] for a in WW]
        ev=[mul(D.m(e),D.li) for e in D.Er]
        eqs=[[D.alg.trace(mul(a,v)) for v in ev] for a in WW]
        iso=all(D.alg.trace(mul(mul(a,wt),b))==0 for a in ev for b in ev)
        return kernel(eqs,len(D.Er)),len(W),rank(q),iso
def randF(d,seed):
    rnd=random.Random(seed); return [{e:rnd.randrange(p) for e in exps(d)} for _ in range(3)]

# ------------------------------------------------------------------ Claim 1/2: classes at F_0
def det_inv(A):
    n=len(A); R,piv=rref([list(A[i])+[1 if i==j else 0 for j in range(n)] for i in range(n)])
    if piv!=list(range(n)): raise ZeroDivisionError
    return [r[n:] for r in R]
def matmul(A,B): return [[sum(x*y for x,y in zip(r,c))%p for c in zip(*B)] for r in A]
class Torus:
    """F_0 = (x_i A_i(x^r)): first order data, one character class at a time, exact mod p"""
    def __init__(s,N,r,seed):
        rnd=random.Random(seed); m=N+1; s.N,s.r,s.m=N,r,m
        s.A=[[rnd.randrange(1,p) for _ in range(m)] for _ in range(m)]; s.S={}
        for n in range(1,m+1):
            for S in combinations(range(m),n):
                AS=[[s.A[i][j] for j in S] for i in S]; inv=det_inv(AS); u=[sum(r0)%p for r0 in inv]
                N0=[[r*AS[a][b]*u[b]%p for b in range(n)] for a in range(n)]
                P=[[int(a==b) for b in range(n)] for a in range(n)]; pw=[P]
                for _ in range(n): pw.append(matmul(pw[-1],N0))
                s.S[S]=(AS,inv,u,pw,{l:sum(s.A[l][j]*u[b] for b,j in enumerate(S))%p for l in range(m) if l not in S})
    def kernels(s,mons):
        """mons: list of (b,i) for x^b e_i, all in one class. returns dim ker dC, dim ker dD, basis of ker dC"""
        r,m=s.r,s.m; ex=[[b[j]-(j==i) for j in range(m)] for b,i in mons]; ref=ex[0]; rows=[]; nS=0; out=[]
        supp=[j for j in range(m) if ref[j]%r]
        for S,(AS,inv,u,pw,phi) in s.S.items():
            if not set(supp)<=set(S): continue
            n=len(S); cols=[]
            for (b,i),q in zip(mons,ex):
                if any(b[j] for j in range(m) if j not in S and j!=i) or (i not in S and b[i]!=1): val=0
                else:
                    val=1
                    for a,j in enumerate(S):
                        z=q[j]-ref[j]; assert z%r==0; val=val*pow(u[a],z//r,p)%p
                col=[]
                cS=[val if i==j else 0 for j in S]; ud=[-sum(x*y for x,y in zip(ro,cS))%p for ro in inv]
                Nd=[[(r*AS[a][c]*ud[c]+cS[a]*q[S[c]])%p for c in range(n)] for a in range(n)]
                for k in range(1,n): col.append(sum(pw[k-1][a][c]*Nd[c][a] for a in range(n) for c in range(n))%p)
                for l in phi: col.append(((val if i==l else 0)+sum(s.A[l][j]*ud[c] for c,j in enumerate(S)))%p)
                cols.append(col)
            sc=[(sum(pw[k][a][a] for a in range(n))-pow(r,k,p))%p for k in range(1,n)]+[(phi[l]-1)%p for l in phi]
            out.append((cols,sc)); nS+=1
        C=[];D=[]
        for z,(cols,sc) in enumerate(out):
            for e in range(len(sc)):
                ro=[c[e] for c in cols]; C.append(ro); D.append(ro+[(-sc[e])%p if y==z else 0 for y in range(nS)])
        kc=kernel(C,len(mons)); kd=kernel(D,len(mons)+nS); return len(kc),len(kd),kc
    def classes(s):
        cl={}
        for b in exps(s.r+1,s.m):
            for i in range(s.m):
                cl.setdefault(tuple((b[j]-(j==i))%s.r for j in range(s.m)),[]).append((b,i))
        return cl
def torus_check(N,r,seed=7):
    """total kernels against the formulas; returns data"""
    T=Torus(N,r,seed); kC=kD=0; full=0
    for q,mons in T.classes().items():
        c,d_,_=T.kernels(mons); kC+=c; kD+=d_
        if min(q)>=1 and sum(q)==r: full+=1; assert (c,d_)==(1,2)
    m=N+1; hr=comb(r+N,N); nf=comb(r-1,N); assert full==nf
    e=nf if N>=3 else nf+9
    return kC==m*m+nf and kD==m*m+hr+e, kC, kD, hr-e
def lefschetz_check(N,r,seed=7):
    """N>=3: s -> Sum s_q x^q delta_{v_q} l^r in degree 2r of C[x]/(x_j^r) is injective, v_q from the true kernel"""
    T=Torus(N,r,seed); m=N+1; inv=T.S[tuple(range(m))][1]; u=T.S[tuple(range(m))][2]; rows={}; Q=[q for q in exps(r,m) if min(q)>=1]
    for a,q in enumerate(Q):
        mons=[(tuple(q[j]+(j==i) for j in range(m)),i) for i in range(m)]
        kc=T.kernels(mons)[2]; assert len(kc)==1
        v=[sum(x*y for x,y in zip(inv[j],kc[0]))*pow(u[j],-1,p)%p for j in range(m)]
        assert sum((r-x)*y for x,y in zip(q,v))%p==0
        for b in exps(r,m):
            P=tuple(x+y for x,y in zip(q,b))
            if max(P)<r:
                f=factorial(r)
                for z in b: f//=factorial(z)
                f=f*sum(x*y for x,y in zip(v,b))%p
                for j in range(m): f=f*pow(u[j],0,p)%p
                if f: rows.setdefault(P,[0]*len(Q))[a]=f
    return rank(list(rows.values())) if Q else 0,len(Q)
def type1_polynomials():
    """classes e_1-e_0 for N=2,3 with r symbolic: a minor of the right size is a polynomial in r without integer root >=2"""
    R=sp.symbols('r'); res=[]
    for m,D,ker in ((3,0,1),(3,1,3),(4,1,2)):
        A=sp.Matrix(m,m,lambda a,b: [[7,2,3,1],[4,9,1,2],[2,5,8,3],[1,3,2,11]][a][b]); i,k=0,1; eqs=[]; nS=0; lst=[]
        for n in range(2,m+1):
            for S in combinations(range(m),n):
                if i in S and k in S: lst.append(S)
        nu=2*m-1; tot=nu+(len(lst) if D else 0)
        for z,S in enumerate(lst):
            n=len(S); AS=A.extract(list(S),list(S)); inv=AS.inv(); u=inv*sp.ones(n,1)
            N0=sp.Matrix(n,n,lambda a,b: R*AS[a,b]*u[b]); cols=[]
            for w in range(nu):   # w<m: x_k x_w^r e_i, else x_i^{r-1} x_k x_l e_l
                l=i if w<m else [x for x in range(m) if x!=i][w-m]; j=w if w<m else i
                val=u[S.index(j)] if j in S else 0
                cS=sp.Matrix([val if a==l else 0 for a in S]); ud=-inv*cS
                e=lambda b:(1 if S[b]==k else 0)-(1 if S[b]==i else 0)+(R if S[b]==j else 0)
                Nd=sp.Matrix(n,n,lambda a,b: R*AS[a,b]*ud[b]+cS[a]*e(b)); P=sp.eye(n); col=[]
                for kk in range(1,n): col.append(sp.expand((P*Nd).trace())); P=P*N0
                for o in range(m):
                    if o not in S: col.append((val if o==l else 0)+sum(A[o,S[b]]*ud[b] for b in range(n)))
                cols.append(col)
            P=N0; sc=[]
            for kk in range(1,n): sc.append(sp.expand(P.trace()-R**kk)); P=P*N0
            for o in range(m):
                if o not in S: sc.append(sum(A[o,S[b]]*u[b] for b in range(n))-1)
            for t in range(len(sc)): eqs.append([c[t] for c in cols]+([-sc[t] if y==z else 0 for y in range(len(lst))] if D else []))
        M=sp.Matrix(eqs); M5=M.subs(R,5); rk=tot-ker; assert M5.rank()==rk
        pr=M5.T.rref()[1]; pc=M5.extract(list(pr),list(range(tot))).rref()[1]
        # determinant of the minor by interpolation at integers (degree bound: sum of row degrees)
        sub=M.extract(list(pr),list(pc)); deg=sum(max([sp.degree(x,R) if x!=0 and sp.sympify(x).has(R) else 0 for x in sub.row(a)]) for a in range(rk))
        pts=[(t,sub.subs(R,t).det()) for t in range(1,deg+2)]
        pol=sp.Poly(sp.interpolate(pts,R),R); num=sp.Poly(sp.together(pol.as_expr()).as_numer_denom()[0],R)
        roots=[z for z in num.ground_roots() if z>=2 and z==int(z)]   # all rational roots, exact
        res.append((m-1,'D' if D else 'C',rk,num.degree(),not roots and not num.is_zero))
    return res

# ------------------------------------------------------------------ Claim 1: plane, r>=5, explicit perturbation
def plane_matrix(r,t,eps):
    L0={}
    def addm(e,c): L0[e]=L0.get(e,0)+c
    for i in range(r+1): addm((i,r-i,0),comb(r,i))
    for j in range(2,(r+1)//2): addm((1,2*j-1,r-2*j),pow(t,j*j,p))
    addm((0,2,r-2),pow(t,3*r*r,p)); addm((1,0,r-1),pow(t,7*r*r,p))
    Q=[(i,r-i-j,j) for j in range(1,r-1) for i in range(1,r-j)]; rows={}
    for a,q in enumerate(Q):
        c=[r-z for z in q]; j=q[2]
        v=[j*c[2]+eps*q[0]*c[2],j*c[2]-eps*c[0]*c[2],-j*(c[0]+c[1])+eps*c[0]*j]
        assert sum(x*y for x,y in zip(v,c))==0
        for b,co in L0.items():
            P=tuple(x+y for x,y in zip(q,b)); big=[z for z in P if z==r]
            ok=(max(P)<r and sum(z==r-1 for z in P)<2) or (max(P)==r and len(big)==1 and min(P)>=2)
            if ok:
                ro=rows.setdefault(P,[0]*len(Q)); ro[a]=(ro[a]+co*sum(x*y for x,y in zip(v,b)))%p
    return rank(list(rows.values())),len(Q)

# ------------------------------------------------------------------ Claim 3: intersection numbers on S_F
def intersection_check(N,d):
    a,b,x,y=sp.symbols('a b x y'); m=N+1; eta=a+b; D=x+y-eta
    hs=lambda i: sum(a**j*b**(i-j) for j in range(i+1)); top=lambda l: sum(hs(i)*l**(N-1-i) for i in range(N))
    Z=sp.expand(top(d*x)*top(d*y-D))
    def I(f):
        f=sp.expand(f*Z)
        for v in (x,y):
            P=sp.Poly(f,v); f=sp.expand(sum(c*sum(a**j*b**(k-1-j) for j in range(k)) for (k,),c in P.terms() if k>0))
        return -sp.Rational(1,2)*sp.Poly(sp.expand(f*(a-b)**2),a,b).coeff_monomial(a**(m-1)*b**(m-1))
    s=(d**(N+1)-1)//(d-1); dh=(d**N-1)//(d-1); E1=(d+1)*x-eta; E2=(d+1)*y-eta; K=((N-1)*(d-1)-2)*(x+y)+2*eta
    good=[I(x*E1)==0, I(y*E1)==s*dh, I(eta*E1)==s*(dh-N), I(D*E1)==s*N, I(E1*E1)==-s*(dh-N), I(E1*E2)==s*(s-1)+s*N,
          I((K+E1)*E1)==s*(2*(0)+((N-1)*(d-1)-2)*dh+(dh-N)), I((d*x+y-eta)*(d*y+x-eta))==sum(d**(2*j) for j in range(N+1))-s+s*N]
    K2=I((K-D)**2)/2; R2=2*N-dh
    return all(good),K2,R2

# ------------------------------------------------------------------ Claim 4: the pair (2,3)
def veronese_rank():
    rnd=random.Random(4); E2=exps(2); rows=[]
    for _ in range(9):
        x=[rnd.randrange(p) for _ in range(3)]; ev=[x[e.index(2)]**2%p if 2 in e else x[[j for j in range(3) if e[j]][0]]*x[[j for j in range(3) if e[j]][1]]%p for e in E2]
        tang=[]
        for j in range(3):
            t=[]
            for e in E2:
                if e[j]==0: t.append(0)
                else:
                    f=list(e); f[j]-=1; t.append(e[j]*x[f.index(1)]%p)
            tang.append(t)
        for w in kernel(tang,6): rows.append([w[i]*ev[j]%p for i in range(6) for j in range(6)])
    return rank(rows)
def parallel_kernel(D):
    """dim {G in V x S_d : G(x_i) parallel to x_i for all i}"""
    z=[0]*D.alg.n; cols=[]
    for i in range(3):
        for e in D.Ed:
            h=D.m(e); c=[]
            for a,b in ((0,1),(0,2)):   # G_a x_b - G_b x_a, x_0=1
                if i==a: c+=D.alg.mul(h,D.x[b])
                elif i==b: c+=[-t%p for t in D.alg.mul(h,D.x[a])]
                else: c+=z
            cols.append(c)
    return len(cols)-rank([[c[t] for c in cols] for t in range(2*D.alg.n)])
def small_shift_span(D,F,A):
    rnd=random.Random(3); B=list(A); dims=[]
    for _ in range(3):
        c=[rnd.randrange(p) for _ in A]; L=[sum(x*a[i] for x,a in zip(c,A))%p for i in range(len(D.Er))]
        A2,w,q,_=Data(F,D.d,L=L,alg=D.alg,x=D.x).A0(); dims.append((len(A2),w,q)); B+=A2
    return rank(B),dims

# ------------------------------------------------------------------ Claim 1: single steps of Proposition 2.1 and of Section 3.4 (II)
def class_check(N,r,seed=11):
    """every character class against Proposition 2.1. Returns number of classes of each kind and the list of failures"""
    T=Torus(N,r,seed); m=N+1; cnt={}; bad=[]
    for q,mons in T.classes().items():
        t=sum(q); c,d,_=T.kernels(mons)
        if t==0: kind,ok='a',(c,d)==(m,2*m)
        elif t==2*r:
            ex=N==2 and sorted(q)==sorted((2,r-1,r-1)); kind,ok=('d*' if ex else 'd'),c==0 and (d<=1 if ex else d==0)
        elif max(q)==r-1: kind,ok='e',c==1 and (d==2 if N>=3 else d<=3)
        elif min(q)>=1: kind,ok='b',(c,d)==(1,2)
        else: kind,ok='c',(c,d)==(0,1)
        cnt[kind]=cnt.get(kind,0)+1
        if not ok: bad.append((q,c,d))
    return cnt,bad
def form_check(r,j,use_U1=True):
    """3.4 (II): dim K_j, x_0-degrees of a basis, and the matrix of B. Returns True if it is as stated and nondegenerate"""
    g=r-j-2; top=r-2; C=[comb(r,i) for i in range(r+1)]
    # s = sum s_a x0^a x1^(g-a), l^r s in R: degree 2r-j-2, exponents <= r-2
    rows=[[C[a0-a]%p if 0<=a0-a<=r else 0 for a in range(g+1)] for a0 in range(r-j,r-1)]
    if j==2: rows2=[[C[r-1-a] for a in range(g+1)]]          # the single equation P_2
    def basis(M):
        K=kernel(M,g+1); K=[k[::-1] for k in K]; R=rref(K)[0]; return [k[::-1] for k in R if any(k)][::-1]
    K=basis(rows); Kl=basis(rows2) if j==2 else K; n=r-2*j
    deg=lambda s:max(a for a in range(g+1) if s[a])
    if [deg(s) for s in K]!=list(range(j-1,j-1+n)) or [deg(s) for s in Kl]!=list(range(j-1,j-1+n)): return False
    def scal(a):                                             # <v_q,b> for b=(1,2j-1,r-2j), q=(a+1,r-j-a-1,j)
        q=(a+1,r-j-a-1,j); c=[r-z for z in q]; b=(1,2*j-1,r-2*j)
        w=[j*c[2],j*c[2],-j*(c[0]+c[1])] if 3*j!=r else ([q[0]*c[2],-c[0]*c[2],c[0]*j] if use_U1 else [j*c[2],j*c[2],-j*(c[0]+c[1])])
        return sum(x*y for x,y in zip(w,b))
    B=[[sum(scal(a)*s[a]*t[r-3-a] for a in range(g+1) if 0<=r-3-a<=g)%p for t in K] for s in Kl]
    anti=all(B[a][b]==0 for a in range(n) for b in range(n) if a+b<n-1) and all(B[a][n-1-a] for a in range(n))
    return anti and rank(B)==n
def special_kernel(pv,r,expo,use_T):
    """The steps (c), (d) of Prop. 2.1 at the matrix W_mu itself. S=supp(pv)+base, base = last index, x_j^r = 1 on S.
    expo: dict i -> exponent vector q^(i) of the monomial t_i. Unknowns c_i and the factors. Returns the kernel dimension"""
    n=len(pv); rnd=random.Random(5); mu=[rnd.randrange(2,p) for _ in range(n-1)]; o=n-1
    W=[[0]*n for _ in range(n)]; W[o][o]=1
    for i in range(n-1): W[i][i]=mu[i]; W[i][o]=(1-mu[i])%p
    def block(S,y):                                          # inside traces and outside values at support S, y_j = x_j^r
        k=len(S); AS=[[W[a][b] for b in S] for a in S]; inv=det_inv(AS); N0=[[r*AS[a][b]*y[S[b]]%p for b in range(k)] for a in range(k)]
        pw=[[[int(a==b) for b in range(k)] for a in range(k)]]
        for _ in range(k): pw.append(matmul(pw[-1],N0))
        cols=[]
        for i in sorted(expo):
            q=expo[i]; val=1
            for j in S:                                      # t_i relative to x^pv: the exponents differ by multiples of r
                z=q[j]-pv[j]; assert z%r==0; val=val*pow(y[j],z//r,p)%p
            if any(q[j] for j in range(n) if j not in S): val=0
            cS=[val if i==j else 0 for j in S]; ud=[-sum(x*y_ for x,y_ in zip(ro,cS))%p for ro in inv]
            Nd=[[(r*AS[a][b]*ud[b]+cS[a]*q[S[b]])%p for b in range(k)] for a in range(k)]
            cols.append([sum(pw[e-1][a][b]*Nd[b][a] for a in range(k) for b in range(k))%p for e in range(1,k)]+
                        [((val if i==l else 0)+sum(W[l][j]*ud[b] for b,j in enumerate(S)))%p for l in range(n) if l not in S])
        sc=[(sum(pw[e][a][a] for a in range(k))-pow(r,e,p))%p for e in range(1,k)]+[(sum(W[l][j]*y[j] for j in S)-1)%p for l in range(n) if l not in S]
        return cols,sc
    full=list(range(n)); c1,s1=block(full,[1]*n); I=len(expo); rows=[[c[e] for c in c1]+[-s1[e]%p,0] for e in range(n-1)]
    if use_T:
        T=full[:-1]; y=[pow(z,-1,p) for z in mu]+[0]; c2,s2=block(T,y)
        for e in (0,len(s2)-1): rows.append([c[e] for c in c2]+[0,-s2[e]%p])      # the trace and the outside value at the base
    else: rows.append([0]*I+[0,1])
    return len(kernel(rows,I+2))
def special_checks():
    ok=True; cnt=0
    for r in range(3,8):                                     # (c): every q with |supp| = 2..5
        for k in range(2,6):
            for q in exps(r,k):
                if min(q)<1 or max(q)>r-2: continue
                pv=list(q)+[0]; ok&=special_kernel(pv,r,{i:pv for i in range(k+1)},True)==1; cnt+=1
    for r in range(3,8):                                     # (d): base outside I, |I| <= |S|-2
        for k in range(3,6):
            for q in exps(2*r,k):
                if min(q)<1 or max(q)>r-1: continue
                I=[i for i in range(k) if q[i]==r-1]
                if not I: continue
                if len(I)<=k-2:                              # S = supp p, put an index outside I last
                    o=[i for i in range(k) if i not in I][0]; pv=[q[i] for i in range(k) if i!=o]+[q[o]]
                elif len(I)<=k-1: pv=list(q)+[0]             # S = supp p and one more index
                else: continue
                J=[i for i in range(len(pv)) if pv[i]==r-1]; ok&=special_kernel(pv,r,{i:[pv[j]-(r if j==i else 0) for j in range(len(pv))] for i in J},False)==0; cnt+=1
    pv=[2,2,2,0]; E={i:[pv[j]-(3 if j==i else 0) for j in range(4)] for i in range(3)}
    return ok and special_kernel(pv,3,E,True)==0, cnt+1, special_kernel(pv,3,E,False)

def main():
    # Claim 5 (the theorem) is a written proof in proof.md and is not tested here.
    ok={}
    say=lambda *a: print(*a,flush=True)
    # certificates for the plane
    plane={}
    for d in (3,4,5,6,7):
        F=randF(d,10+d); D=Data(F,d); K=D.kerD(); hr=len(D.Er); plane[d]=(D,F,K,hr)
        say('  plane d=%d: rank dC_1 = %d, dim M = %d, dim ker dD - 9 = %d, h_r = %d, alpha = %d'%(d,D.rankC(),3*len(D.Ed)-9,len(K)-9,hr,2*hr-len(K)+9))
    poly=type1_polynomials(); say('  classes e_k-e_i, minors as polynomials in r (N, data, size, degree, no integer root >= 2):',poly)
    tab=[(N,r)+torus_check(N,r) for N,r in ((2,4),(2,5),(2,6),(2,7),(3,3),(3,4),(3,5),(4,4),(4,5))]
    say('  kernel table at F_0 (N, r, agrees, ker dC, ker dD, alpha):',tab)
    cls=[(N,r)+class_check(N,r) for N,r in ((2,4),(2,5),(2,6),(2,8),(3,3),(3,4),(3,5),(4,3),(4,4),(4,5),(5,3),(5,4))]
    say('  Proposition 2.1 class by class at F_0 (N, r, number of classes, number of failures):',[(N,r,sum(c.values()),len(b)) for N,r,c,b in cls])
    spc=special_checks(); say('  steps (c), (d) of Proposition 2.1 at the special matrices: %d cases, all as stated: %s'%(spc[1],spc[0]))
    frm=all(form_check(r,j) for r in range(5,31) for j in range(2,(r+1)//2))
    say('  Section 3.4 (II), 5 <= r <= 30, all j: degrees of K_j and antitriangular form as stated: %s'%frm)
    lef=[(N,r)+lefschetz_check(N,r) for N,r in ((3,4),(3,5),(3,6),(4,5),(4,6))]; say('  N>=3 second order map (N, r, rank, size):',lef)
    pm=[(r,)+plane_matrix(r,1234567,98765)+plane_matrix(r,7654321,0) for r in range(5,13)]; say('  plane second order map (r, rank, size, rank, size):',pm)
    ok[1]=all(D.rankC()==3*len(D.Ed)-9 for D,F,K,hr in plane.values()) and all(x[4] for x in poly) and all(x[2] for x in tab) and all(x[2]==x[3] for x in lef) and all(x[1]==x[2]==x[3]==x[4] for x in pm) and all(not x[3] for x in cls) and spc[0] and frm
    say('CLAIM 1: '+('PASS' if ok[1] else 'FAIL')+' (exact certificates for N=2, 3 <= d <= 7, the polynomial minors, and sample checks of Propositions 2.1 and 3.1. The general case of Claim 1 rests on the written proof)')
    al={d:2*hr-len(K)+9 for d,(D,F,K,hr) in plane.items()}
    ok[2]=al=={3:3,4:4,5:6,6:9,7:13} and all(x[5]>=2 for x in tab if (x[0],x[1])!=(2,4)) and all(3*r-9>=2 for r in range(5,100))
    say('CLAIM 2: '+('PASS' if ok[2] else 'FAIL')+' (alpha = %s for N=2, and the table above. The general case of Claim 2 rests on the written proof)'%al)
    inter=[(N,d)+intersection_check(N,d) for N,d in ((2,3),(2,4),(2,5),(2,6),(3,4),(3,5),(4,5))]
    say('  intersection numbers (N, d, agree, K^2 of the quotient surface, R_i^2):',inter)
    ok[3]=all(x[2] for x in inter) and all(x[3]>0 and x[4]<0 for x in inter if x[:2]!=(2,3)) and inter[0][3:]==(-4,0)
    say('CLAIM 3: '+('PASS' if ok[3] else 'FAIL')+' (numerical consequences of the class formulas of Section 5. Claim 3 itself rests on the written proof)')
    D,F,K,hr=plane[3]; A,w,q,iso=D.A0(); sp_,dims=small_shift_span(D,F,A); vr=veronese_rank(); pk=parallel_kernel(D)
    say('  (2,3): dim W = %d, rank q = %d, dim A_0 = %d, S_2 isotropic = %s, shifts %s, span = %d, Veronese rank = %d, parallel kernel = %d'%(w,q,len(A),iso,dims,sp_,vr,pk))
    ok[4]=(w,q,len(A),iso,sp_,vr,pk)==(9,6,3,True,6,27,7)
    say('CLAIM 4: '+('PASS' if ok[4] else 'FAIL')+' (exact certificates used in Section 9 for (N,d)=(2,3). The argument around them rests on the written proof)')
    # negative controls
    T=Torus(2,3,7); bad1=sum(T.kernels(m)[0] for m in T.classes().values())          # r=3: extra kernel, must exceed 9
    bad2=class_check(2,3)[1]; bad3=[form_check(r,r//3,False) for r in (6,9,12)]; bad4=spc[2]
    neg=bool(bad2) and not any(bad3) and bad4>0 and bad1>9 and intersection_check(2,3)[1]<0 and not torus_check(2,3)[0]
    say('  negative controls: kernel of dC at F_0 for N=2, r=3 is %d > 9, K^2 = %s < 0 for (2,3), table formula rejected at r=3: %s'%(bad1,intersection_check(2,3)[1],not torus_check(2,3)[0]))
    say('  more negative controls: Proposition 2.1 fails for (N,r)=(2,3) in the class %s, the form of 3.4 (II) without U_1 is degenerate for j=r/3: %s, step (d) for p=(2,2,2,0) without the equations at T leaves dimension %d'%(bad2[0][0],not any(bad3),bad4))
    say('NEGATIVE CONTROLS: '+('PASS' if neg else 'FAIL')+' (all wrong inputs were rejected)')
    good=all(ok.values()) and neg; say('ALL '+('PASS' if good else 'FAIL'))
    sys.exit(0 if good else 1)
if __name__=='__main__': main()
