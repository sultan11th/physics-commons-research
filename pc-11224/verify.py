#!/usr/bin/env python3
"""Checks for: correction exponent of stirred Navier-Stokes flow at leading order in large dimension.
Run: python3 -I verify.py   (claim 4 needs mpmath, claims 5 and 6 need numpy and scipy, under one minute on one core)
Exact parts use integers modulo the prime 2^61-1 at random momenta, or fractions. The proofs are in proof.md.
A PASS line refers only to what the line says was tested."""
import sys, random, time
from fractions import Fraction as F
from itertools import product, permutations
ok_all=True
def claim(n,ok,text):
    global ok_all; ok_all&=bool(ok); print('CLAIM %d: %s  %s'%(n,'PASS' if ok else 'FAIL',text),flush=True)
def control(ok,text):
    global ok_all; ok_all&=bool(ok); print('CONTROL: %s  %s'%('PASS (wrong input rejected)' if ok else 'FAIL',text),flush=True)
# ---------- diagrams with pressure projectors at orthogonal momenta, exact modulo P ----------
P=(1<<61)-1
inv=lambda a: pow(a%P,P-2,P)
def trees(L):               # ordered binary trees, leaf=None, node=(advector,carried)
    if L==1: return [None]
    return [(a,b) for i in range(1,L) for a in trees(i) for b in trees(L-i)]
def pairings(l):
    if not l: yield []; return
    a=l[0]
    for i in range(1,len(l)):
        for r in pairings(l[1:i]+l[i+1:]): yield [(a,l[i])]+r
def flat(t):
    nodes=[]                # (left,right), refs: ('n',i) or ('l',i); children before parents
    c=[0]
    def rec(t):
        if t is None: c[0]+=1; return ('l',c[0]-1)
        a=rec(t[0]); b=rec(t[1]); nodes.append((a,b)); return ('n',len(nodes)-1)
    rec(t); return nodes
def timefac(nodes,par,mom,leafpar,pairs,x):
    N=len(nodes); full=(1<<N)-1
    child=[0]*N
    for i in range(N):
        if par[i] is not None: child[par[i]]|=1<<i
    en=[sum(c*c*x[j] for j,c in enumerate(m) if j) for m in mom]
    f={0:1}
    for size in range(N):
        g={}
        for S,val in f.items():
            for v in range(N):
                if S>>v&1 or (child[v]&~S): continue
                T=S|1<<v
                g[T]=(g.get(T,0)+val)%P
        for S in g:
            if S!=full:
                E=sum(en[i] for i in range(N) if S>>i&1 and not S>>par[i]&1)
                for j,(a,b) in enumerate(pairs):
                    if (S>>leafpar[a]&1)!=(S>>leafpar[b]&1): E+=x[j+1]
                g[S]=g[S]*inv(E)%P
        f=g
    return f[full]
# series in theta mod theta^3, p=theta*phat. vector = [coef list for phat,k1..kn,e0], each a triple
def tm(a,b): return (a[0]*b[0]%P,(a[0]*b[1]+a[1]*b[0])%P,(a[0]*b[2]+a[1]*b[1]+a[2]*b[0])%P)
Z=(0,0,0)
def amp(nodes,mom,lm,lv,x,n,proj):
    G=[1]+x[1:]+[1]
    dim=n+2
    def dotK(K,V):          # K integer form, component 0 carries theta
        s0=s1=s2=0
        for j in range(1,n+1):
            if K[j]:
                c=K[j]*x[j]; v=V[j]; s0+=c*v[0]; s1+=c*v[1]; s2+=c*v[2]
        if K[0]:
            v=V[0]; s1+=K[0]*v[0]; s2+=K[0]*v[1]
        return (s0%P,s1%P,s2%P)
    val=[]
    for i,(a,b) in enumerate(nodes):
        ka,va=(mom[a[1]],val[a[1]]) if a[0]=='n' else (lm[a[1]],lv[a[1]])
        kb,vb=(mom[b[1]],val[b[1]]) if b[0]=='n' else (lm[b[1]],lv[b[1]])
        s=dotK(kb,va)
        if s==Z: return Z
        V=[tm(s,c) for c in vb]
        if proj and i<len(nodes)-1:
            K=mom[i]; t=dotK(K,V)
            if t!=Z:
                k2=sum(K[j]*K[j]*x[j] for j in range(1,n+1))%P; iv=inv(k2)
                q=(iv,0,(-K[0]*K[0]*iv*iv)%P) ; t=tm(t,q)
                for j in range(1,n+1):
                    if K[j]: V[j]=tuple((V[j][r]-K[j]*t[r])%P for r in range(3))
                if K[0]: V[0]=(V[0][0],(V[0][1]-K[0]*t[0])%P,(V[0][2]-K[0]*t[1])%P)
        val.append(V)
    return val[-1][n+1]
def closure(n,x,cross=True):
    # coefficient of w1..wn in D'(inf)/2, D''=2 tau sum w_j exp(-x_j D). functions: {subset: {(rate,power):coef}}
    full=(1<<n)-1
    D={0:{(0,1):2}}
    def mul(f,g):
        h={}
        for (a,i),c in f.items():
            for (b,j),d in g.items():
                k=((a+b)%P,i+j); h[k]=(h.get(k,0)+c*d)%P
        return h
    def integ(f):           # int_0^tau
        h={}
        def add(k,c): h[k]=(h.get(k,0)+c)%P
        for (a,i),c in f.items():
            if a==0: add((0,i+1),c*inv(i+1))
            else:
                # int t^i e^{-at} = i!/a^{i+1} - e^{-at} sum_k i!/k! t^k / a^{i-k+1}
                fac=1; co=inv(a)
                for k in range(i,-1,-1):
                    add((a,k),-c*co); 
                    if k: co=co*k%P*inv(a)%P
                add((0,0),c*co)
        return h
    out=None
    subs=sorted(range(1,full+1),key=lambda s:bin(s).count('1'))
    for S in subs:
        rhs={}
        for j in range(n):
            if not S>>j&1: continue
            R=S^(1<<j)
            # exp(-x_j sum_{T} D_T) restricted to subset R
            ex={0:{(0,0):1}}
            elems=[i for i in range(n) if R>>i&1]
            def E(R):
                if R in ex: return ex[R]
                low=R&-R; rest=R^low; h={}
                T=rest
                while True:
                    A=T|low
                    for k,c in mul(D[A],E(R^A)).items(): h[k]=(h.get(k,0)-x[j+1]*c)%P
                    if T==0: break
                    T=(T-1)&rest
                ex[R]=h; return h
            for (a,i),c in E(R).items():
                k=((a+2*x[j+1])%P,i+1); rhs[k]=(rhs.get(k,0)+2*c)%P
        if cross: D1=integ(rhs)
        else:                   # wrong closure D' = 2+2 int W, for the negative control
            I=integ({(a,i-1):c*inv(2)%P for (a,i),c in rhs.items()}); wi=I.pop((0,0))
            D1=integ({k:-2*c%P for k,c in I.items()})
        D[S]=integ(D1)
        if S==full:
            assert all(c==0 for (a,i),c in D1.items() if a==0 and i>0)
            out=D1[(0,0)]*inv(2)%P
    return out
def run(n,seed=1,part=0,parts=1):
    rnd=random.Random(seed); x=[0]+[rnd.randrange(1,P) for _ in range(n)]
    tot=sig=0; sumT=sumF=0; bad=0
    # labelled chords: sum over labellings = symmetrise. evaluate every labelling of the chords
    for it,t in enumerate(trees(2*n+1)):
        if it%parts!=part: continue
        nodes=flat(t); N=2*n
        par=[None]*N; leafpar=[None]*(2*n+1)
        for i,ab in enumerate(nodes):
            for r in ab:
                if r[0]=='n': par[r[1]]=i
                else: leafpar[r[1]]=i
        for ext in range(2*n+1):
            for prs in pairings([l for l in range(2*n+1) if l!=ext]):
                lm=[None]*(2*n+1); lm[ext]=[1]+[0]*n
                for j,(a,b) in enumerate(prs):
                    lm[a]=[0]*(n+1); lm[a][j+1]=1; lm[b]=[0]*(n+1); lm[b][j+1]=-1
                mom=[]; ok=True
                for i,(a,b) in enumerate(nodes):
                    ka=mom[a[1]] if a[0]=='n' else lm[a[1]]; kb=mom[b[1]] if b[0]=='n' else lm[b[1]]
                    K=[u+v for u,v in zip(ka,kb)]
                    if i<N-1 and not any(K[1:]): ok=False; break
                    mom.append(K)
                if not ok: continue
                tot+=1; hit=False
                aT=[]; aF=[]
                perms=list(permutations(range(1,n+1)))
                for pi in perms:
                    xx=[0]+[x[q] for q in pi]; sT=sF=0
                    for am in product(range(n+1),repeat=n):
                        if any(am[j]==j+1 for j in range(n)): continue
                        lv=[None]*(2*n+1); e=[Z]*(n+2); e[n+1]=(1,0,0); lv[ext]=e; w=1
                        for j,(a,b) in enumerate(prs):
                            v=[Z]*(n+2); v[am[j]]=(1,0,0); lv[a]=lv[b]=v
                            if am[j]: w=w*inv(xx[am[j]])%P
                        T=amp(nodes,mom,lm,lv,xx,n,False); 
                        F=amp(nodes,mom,lm,lv,xx,n,True) if (pi==perms[0]) else T
                        if F!=T: bad+=1
                        if T[0] or T[1] or F[0] or F[1]: bad+=1
                        if T[2]: hit=True
                        sT+=w*T[2]; sF+=w*F[2]
                    if sT%P or sF%P:
                        tf=timefac(nodes,par,mom,leafpar,prs,xx)
                        sumT=(sumT+sT*tf)%P; sumF=(sumF+sF*tf)%P
                    elif not hit: break
                sig+=hit
    norm=1
    for j in range(1,n+1): norm=norm*inv(2*x[j])%P
    sg=1 if n%2 else -1
    res=[sg*s*norm%P for s in (sumT,sumF)]
    return tot,sig,bad,res,closure(n,x)

# ---------- power counting ----------
def orders(child,N):
    def rec(S,seq):
        if len(seq)==N: yield seq; return
        for v in range(N):
            if not S>>v&1 and not child[v]&~S: yield from rec(S|1<<v,seq+[v])
    yield from rec(0,[])
def check(n,part=0,parts=1):
    cnt=viol=badblocks=0
    for it,t in enumerate(trees(2*n+1)):
        if it%parts!=part: continue
        nodes=flat(t); N=2*n; par=[None]*N; lp=[None]*(2*n+1); child=[0]*N
        for i,ab in enumerate(nodes):
            for r in ab:
                if r[0]=='n': par[r[1]]=i; child[i]|=1<<r[1]
                else: lp[r[1]]=i
        for ext in range(2*n+1):
            for prs in pairings([l for l in range(2*n+1) if l!=ext]):
                lm=[None]*(2*n+1); lm[ext]=[0]*n
                for j,(a,b) in enumerate(prs):
                    u=[0]*n; u[j]=1; lm[a]=u; lm[b]=[-q for q in u]
                mom=[]; ok=True
                for i,(a,b) in enumerate(nodes):
                    ka=mom[a[1]] if a[0]=='n' else lm[a[1]]; kb=mom[b[1]] if b[0]=='n' else lm[b[1]]
                    K=[u+v for u,v in zip(ka,kb)]
                    if i<N-1 and not any(K): ok=False; break
                    mom.append(K)
                if not ok: continue
                ords=list(orders(child,N))
                for pi in permutations(range(1,n+1)):      # pi[j] = size rank of chord j
                    idx=[max([pi[j] for j in range(n) if K[j]],default=0) for K in mom]
                    # lines: (a,b,index) response i->par, chords
                    lines=[(i,par[i],idx[i]) for i in range(N-1)]+[(lp[a],lp[b],pi[j]) for j,(a,b) in enumerate(prs)]
                    for seq in ords:
                        pos={v:q for q,v in enumerate(seq)}
                        cnt+=1
                        L=[(min(pos[a],pos[b]),max(pos[a],pos[b]),k) for a,b,k in lines]
                        s=[max(k for a,b,k in L if a<=j<b) for j in range(N-1)]
                        for i in range(1,n+1):
                            heavy=[l for l in L if l[2]>=i]
                            j=0
                            while j<N-1:
                                if s[j]<i: j+=1; continue
                                e=j
                                while e<N-1 and s[e]>=i: e+=1
                                verts=range(j,e+1); comp={v:v for v in verts}
                                def fd(v):
                                    while comp[v]!=v: v=comp[v]
                                    return v
                                cc={}; H=[l for l in heavy if j<=l[0] and l[1]<=e]
                                for a,b,k in H: comp[fd(a)]=fd(b)
                                touched={v for l in H for v in l[:2]}
                                roots={fd(v) for v in touched}
                                chords=sum(1 for q in range(n) if pi[q]>=i and j<=pos[lp[prs[q][0]]]<=e)
                                out=sum(1 for v in verts if idx[seq[v]]>=i)
                                inn=0
                                for v in touched:
                                    for r in nodes[seq[v]]:
                                        kk=idx[r[1]] if r[0]=='n' else max([pi[q] for q in range(n) if lm[r[1]][q]],default=0)
                                        inn+=kk<i
                                y=len(verts)-len(touched)
                                deg=out-2*(e-j)
                                if deg!=2-2*y-2*chords-inn: viol+=1
                                bad=len(roots)==1 and inn==1 and y==0
                                badblocks+=bad
                                if deg>-2*chords+(1 if bad else 0): viol+=1
                                j=e
    return cnt,badblocks,viol

# ---------- two loops at finite d: directional averages A_d of Lemma 1, floating point ----------
def two_loop_diagrams():
    out=[]
    for t in trees(5):
        nodes=[]; c=[0]
        def rec(t):
            if t is None: c[0]+=1; return ('l',c[0]-1)
            a=rec(t[0]); b=rec(t[1]); nodes.append((a,b)); return ('n',len(nodes)-1)
        rec(t)
        for ext in range(5):
            q=[l for l in range(5) if l!=ext]
            for prs in (((q[0],q[1]),(q[2],q[3])),((q[0],q[2]),(q[1],q[3])),((q[0],q[3]),(q[1],q[2]))):
                lm=[None]*5; lm[ext]=(1,0,0)
                for j,(a,b) in enumerate(prs):
                    u=[0,0,0]; u[j+1]=1; lm[a]=tuple(u); lm[b]=tuple(-z for z in u)
                mom=[]; ok=True
                for i,(a,b) in enumerate(nodes):
                    g=lambda r: mom[r[1]] if r[0]=='n' else lm[r[1]]
                    K=tuple(x+y for x,y in zip(g(a),g(b)))
                    if i<3 and not any(K[1:]): ok=False; break
                    mom.append(K)
                if ok: out.append((list(nodes),ext,prs,lm,mom))
    return out
def orders2(nodes):
    ch=[{r[1] for r in ab if r[0]=='n'} for ab in nodes]
    def rec(s):
        if len(s)==4: yield s; return
        for v in range(4):
            if v not in s and ch[v]<=set(s): yield from rec(s+[v])
    return list(rec([]))
def finite_d_values(r1,r2,d,p=1e-4,nc=48):
    # A_d for every (diagram, time order), d=None means the value at orthogonal momenta
    import numpy as np
    from scipy.special import roots_gegenbauer, roots_jacobi
    if d is None: c=np.zeros(1); s=np.zeros(1); al=np.zeros(1); w=np.ones(1)
    else:
        x,wx=roots_gegenbauer(nc,(d-2)/2); z,wz=roots_jacobi(4,(d-4)/2,0)     # s=|p in plane|^2 has density (1-s)^((d-4)/2)
        A=2*np.pi*np.arange(8)/8+.1
        c,s,al=[q.ravel() for q in np.meshgrid(x,(1+z)/2,A,indexing='ij')]
        w=(wx[:,None,None]/wx.sum()*wz[None,:,None]/wz.sum()*np.ones(8)/8).ravel()
    B=len(c); O=np.zeros(B)
    k=[p*np.stack([np.sqrt(s)*np.cos(al),np.sqrt(s)*np.sin(al),np.sqrt(1-s),O],1),
       r1*np.stack([O+1,O,O,O],1), r2*np.stack([c,np.sqrt(1-c*c),O,O],1)]
    I4=np.eye(4); pr=lambda K: I4-K[:,:,None]*K[:,None,:]/(K*K).sum(1)[:,None,None]
    P=[pr(q) for q in k]                       # (B,4,4), column = projected basis vector
    # axes: B, pol1, pol2, e0, component
    lp1=np.broadcast_to(P[1][:,:,None,None,:],(B,4,4,4,4)); lp2=np.broadcast_to(P[2][:,None,:,None,:],(B,4,4,4,4)); lp0=np.broadcast_to(P[0][:,None,None,:,:],(B,4,4,4,4))
    form=lambda m: m[0]*k[0]+m[1]*k[1]+m[2]*k[2]
    res=[]
    for nodes,ext,prs,lm,mom in two_loop_diagrams():
        lv=[None]*5; lv[ext]=lp0
        for j,(a,b) in enumerate(prs): lv[a]=lv[b]=(lp1,lp2)[j]
        V=[]; Ks=[form(m) for m in mom]
        for i,(a,b) in enumerate(nodes):
            va=V[a[1]] if a[0]=='n' else lv[a[1]]; vb=V[b[1]] if b[0]=='n' else lv[b[1]]
            f=np.einsum('bxyzc,bc->bxyz',va,Ks[i])         # divergence form
            U=f[...,None]*vb
            q=np.einsum('bxyzc,bc->bxyz',U,Ks[i])/(Ks[i]**2).sum(1)[:,None,None,None]
            V.append(U-q[...,None]*Ks[i][:,None,None,None,:])
        t=np.einsum('bxyzz->bz',V[-1])
        N=t[:,3] if d is None else ((d-3)*t[:,3]+t[:,:3].sum(1))/(d-1)
        par={r[1]:i for i,ab in enumerate(nodes) for r in ab if r[0]=='n'}; lpn={r[1]:i for i,ab in enumerate(nodes) for r in ab if r[0]=='l'}
        E=[(q*q).sum(1) for q in Ks]
        for o in orders2(nodes):
            pos={v:q for q,v in enumerate(o)}; D=np.ones(B)
            for j in range(3):
                e=np.zeros(B)
                for v in range(3):
                    if pos[v]<=j<pos[par[v]]: e=e+E[v]
                for m,(a,b) in enumerate(prs):
                    x,y=sorted((pos[lpn[a]],pos[lpn[b]]))
                    if x<=j<y: e=e+(r1,r2)[m]**2
                D=D*e
            res.append((w*N/D).sum()/p**2)
    return np.array(res)

# ---------- exact series of omega from the invariant curve ----------
M=10            # orders 0..9 in h and in e
def z(): return [[F(0)]*M for _ in range(M)]
def fmul(a,b):
    c=z()
    for i in range(M):
        for j in range(M):
            if a[i][j]:
                for k in range(M-i):
                    for l in range(M-j):
                        if b[k][l]: c[i+k][j+l]+=a[i][j]*b[k][l]
    return c
R=z(); R[0][0]=F(1)
for n in range(1,M):
    # order n: R' h (2+(e-2)R-h) = R(1+h-R)
    e2=z(); e2[0][0]=F(-2); e2[0][1]=F(1)
    A=fmul(e2,R); A[0][0]+=2; A[1][0]-=1
    dR=[[i*c for c in r] for i,r in enumerate(R)]
    L=fmul(dR,A)
    B=[[-c for c in r] for r in R]; B[0][0]+=1; B[1][0]+=1
    Q=fmul(R,B)
    res=[Q[n][j]-L[n][j] for j in range(M)]   # = r_n (1+n e)
    r=[F(0)]*M
    for j in range(M): r[j]=res[j]-(n*r[j-1] if j else 0)
    R[n]=r
e2=z(); e2[0][0]=F(-2); e2[0][1]=F(1)
G=fmul(e2,R); G[0][0]+=2; G[1][0]-=1      # B/h
# beta_h=-2 h G/R
iR=z(); iR[0][0]=F(1)
X=[[-c for c in r] for r in R]; X[0][0]+=1
t=z(); t[0][0]=F(1)
for k in range(1,2*M): t=fmul(t,X); iR=[[a+b for a,b in zip(p,q)] for p,q in zip(iR,t)]
b=fmul(G,iR); b=[[-2*c for c in r] for r in b]   # beta/h
def smul(a,c): 
    o=[F(0)]*M
    for i in range(M):
        for j in range(M-i): o[i+j]+=a[i]*c[j]
    return o
def ev(T,h):
    o=[F(0)]*M; pw=[F(1)]+[F(0)]*(M-1)
    for i in range(M):
        o=[x+y for x,y in zip(o,smul(T[i],pw))]; pw=smul(pw,h)
    return o

# ---------- direct flow with the sharp cutoff ----------
def lng(s_ln,e):
    import numpy as np
    from math import gamma, log
    from scipy.special import gammaincc
    from scipy.integrate import solve_ivp
    # variables L=ln tau, y=ln D, q=ln D'.  2 phi = u G(2-e) Q(2-e,D) D^(e-2)
    lu=s_ln; A=np.exp(lu)*gamma(2-e)
    def f(L,z):
        y,q=z
        return [np.exp(L+q-y), A*np.exp(2*L-q+(e-2)*y)*gammaincc(2-e,np.exp(min(y,700)))]
    L0=(-45-lu)/e                       # start where the perturbation is exp(-45)
    r=solve_ivp(f,[L0,12],[L0+log(2),log(2)],method='DOP853',rtol=1e-13,atol=1e-13)
    assert r.success
    return lu-3*(r.y[1,-1]-log(2))      # ln of u0/nu_T^3

def omega_series():
    h=[F(0)]*M
    for it in range(M):
        v=ev(b,h); h=[x-y/b[1][0] for x,y in zip(h,v)]
    return ev([[i*c for c in r] for i,r in enumerate(b)],h)
def quad_series():
    # root w(0)=0 of 3w^2-2(3+e)w+4e(3-e)=0, solved order by order
    w=[F(0)]*M
    for n in range(1,M):
        s=3*sum(w[i]*w[n-i] for i in range(1,n))-2*w[n-1]+(12 if n==1 else -4 if n==2 else 0)
        w[n]=F(s)/6
    return w
def ratio_series(num,den):
    c=[]
    for n in range(M): c.append((F(num[n] if n<len(num) else 0)-sum(F(den[k])*c[n-k] for k in range(1,min(n,len(den)-1)+1)))/den[0])
    return c
def conj_series():
    c=ratio_series([0,0,6,-10],[9,-30,22]); c[1]+=2; return c

# ---------- renormalised anomalous dimension in the scheme p=0, Omega=0, sharp cutoff m=mu ----------
def gammas_hp(N):
    # Taylor integration in y=ln(m^2 D) with fixed point numbers, ring: powers of eta up to N, powers of eps up to 1
    # returns gamma_1..gamma_{N-1}, each as [value at eps=0, first derivative]
    import mpmath as mp
    mp.mp.dps=50
    J=2; BITS=150; ONE=1<<BITS
    def ad(a,b): return [x+y for x,y in zip(a,b)]
    IDX=[(i,j) for i in range(N+1) for j in range(J)]
    PR=[[(IDX.index((i1,j1)),IDX.index((i-i1,j-j1))) for i1 in range(i+1) for j1 in range(j+1)] for i,j in IDX]
    def mul(a,b): return [sum(a[p]*b[q] for p,q in pr if a[p] and b[q])>>BITS for pr in PR]
    def sc(a,c): return [x*c>>BITS for x in a]
    def el(d): 
        o=[0]*len(IDX)
        for k,v in d.items(): o[IDX.index(k)]=int(mp.nint(mp.mpf(v)*ONE))
        return o
    one=el({(0,0):1}); eps=el({(0,1):1}); zero=[0]*len(IDX)
    def inv(a): # a=1+nilp
        x=[p-q for p,q in zip(one,a)]; o=one; t=one
        for _ in range(N+J+1): t=mul(t,x); o=ad(o,t)
        return o
    def sub(a,b): return [x-y for x,y in zip(a,b)]
    # invariant curve
    eta=el({(1,0):1})
    R=[one]
    for n in range(1,N+1):
        # coefficients in h are eps jets (elements with eta^0)
        e2=el({(0,0):-2,(0,1):1})
        A=[mul(e2,r) for r in R]+[zero]*(N+2-len(R)); A[0]=ad(A[0],sc(one,2*ONE)); A[1]=sub(A[1],one)
        B=[[-x for x in r] for r in R]+[zero]*(N+2-len(R)); B[0]=ad(B[0],one); B[1]=ad(B[1],one)
        s=zero
        for i in range(len(R)):
            s=ad(s,mul(R[i],B[n-i])); s=sub(s,sc(mul(R[i],A[n-i]),i*ONE))
        R.append(mul(s,inv(el({(0,0):1,(0,1):n}))))
    e2=el({(0,0):-2,(0,1):1})
    def comp(f,g):
        o=zero; p=one
        for c in f: o=ad(o,mul(c,p)); p=mul(p,g)
        return o
    def beta_t(g): r=comp(R,g); return mul(mul(g,sub(ad(mul(e2,r),sc(one,2*ONE)),g)),inv(r))
    K=52; H=mp.mpf(1)/4
    def evalp(c,h):
        o=zero; hh=int(mp.nint(h*ONE))
        for a in reversed(c): o=ad([x*hh>>BITS for x in o],a)
        return o
    # generic Taylor for eta backwards: eta=sum over e_n; use closed recursion through series division
    def cm(a,b,k): # k-th coefficient of the product
        o=[0]*len(IDX)
        for i in range(k+1): o=ad(o,mul(a[i],b[k-i]))
        return o
    bt=[]  # beta_t as series coefficients
    # extract coefficients: evaluate on eta
    v=beta_t(eta)
    for i in range(N+1): bt.append([v[IDX.index((i,j))] if ii==0 else 0 for ii,j in IDX])
    def step_eta(g,h):
        PWS=[[],[]]; y=[g]
        for k in range(K):
            # powers y^i up to order k
            s=mul(bt[1],y[k]); q=y
            for i in range(2,N+1):
                if i>=len(PWS): PWS.append([])
                PWS[i].append(cm(PWS[i-1] if i>2 else y,y,k)); s=ad(s,mul(bt[i],PWS[i][k]))
            y.append([x//(k+1) for x in s])
        return evalp(y,h)
    g=eta; L=-36; n=int(-L/H)
    for _ in range(n): g=step_eta(g,-H)
    h0,r0=g,comp(R,g)
    # chi jets: chi=Gamma(2-e,x)/Gamma(2-e); psi=x^(2-e)e^-x/Gamma(2-e)
    def jet(f): return el({(0,0):f(mp.mpf(0)),(0,1):mp.diff(f,0)})
    def march(h,r,y0,y1,acc):
        y=mp.mpf(y0); I=zero; m=int((y1-y0)/H)
        for _ in range(m):
            x=mp.exp(y)
            chi=jet(lambda e:mp.gammainc(2-e,x)/mp.gamma(2-e)); psi=jet(lambda e:x**(2-e)*mp.exp(-x)/mp.gamma(2-e))
            X=[el({(0,0):x/mp.factorial(k)}) for k in range(K+1)]
            h_=[h];r_=[r];c_=[chi];p_=[psi];ir=[inv(r)];u_=[];q_=[]
            for k in range(K):
                if k: # 1/r coefficient
                    s=zero
                    for i in range(1,k+1): s=ad(s,mul(r_[i],ir[k-i]))
                    ir.append([-z for z in mul(ir[0],s)])
                u_.append(cm(c_,h_,k)); q=cm(u_,ir,k); q_.append(q)
                T=[2*a-b for a,b in zip(ir[k],q)]
                if k==0: T=ad(T,e2)
                if k==0: TT=[T]
                else: TT.append(T)
                dh=cm(h_,TT,k)
                # d rho/dy = (rho'/rho)*rho with dln rho/dy=1/rho+q-1 -> drho/dy = 1+u-rho
                dr=sub(u_[k],r_[k]); dr=ad(dr,one) if k==0 else dr
                dp=sub(mul(p_[k],sub(sc(one,2*ONE),eps)),cm(X,p_,k)); dc=[-z for z in p_[k]]
                for S,d in ((h_,dh),(r_,dr),(p_,dp),(c_,dc)): S.append([z//(k+1) for z in d])
            if acc: I=ad(I,evalp([zero]+[[z//(k+1) for z in q_[k]] for k in range(K)],H))
            h=evalp(h_,H); r=evalp(r_,H); y+=H
        return h,r,I
    h1,r1,_=march(h0,r0,L,0,False)
    _,_,I=march(h1,r1,0,5,True)
    E3=[-3*z for z in I]; ex=one; t=one
    for k in range(1,N+J+2): t=[z//k for z in mul(t,E3)]; ex=ad(ex,t)
    Phi=mul(mul(h1,inv(mul(r1,r1))),mul(ex,jet(lambda e:8/mp.gamma(2-e))))
    def co(a,i): return [a[IDX.index((i,j))] if ii==0 else 0 for ii,j in IDX]
    P=[co(Phi,i) for i in range(N+1)]; B=v
    dP=zero
    for i in range(1,N+1): dP=ad(dP,mul(sc(P[i],i*ONE),comp([zero]*(i-1)+[one],eta)))
    lhs=[-2*z for z in mul(dP,B)]
    ga=[z//3 for z in ad(lhs,[2*z for z in mul(eps,Phi)])]
    out=[]; pw=mul(Phi,Phi)
    def iv8(a): # inverse of eps jet
        a0=mp.mpf(a[IDX.index((0,0))])/ONE; a1=mp.mpf(a[IDX.index((0,1))])/ONE
        return el({(0,0):1/a0,(0,1):-a1/a0**2})
    for k in range(2,N+1):
        c=mul(co(ga,k),iv8(co(pw,k))); out.append(c); ga=sub(ga,mul(c,pw)); pw=mul(pw,Phi)
    G=[[mp.mpf(c[IDX.index((0,j))])/ONE for j in range(J)] for c in out]
    return G

if __name__=='__main__':
    t0=time.time()
    # claim 1
    res=[run(n) for n in (1,2,3)]
    good=all(r[2]==0 and r[3][0]%P==r[4]==r[3][1]%P for r in res)
    claim(1,good and [r[1] for r in res]==[1,6,83],'all %s diagrams with 1, 2, 3 loops at random orthogonal momenta modulo 2^61-1: pressure terms cancel diagram by diagram, the sum equals the closed equation, significant diagrams %s'%([r[0] for r in res],[r[1] for r in res]))
    bad=closure(2,[0,3,7],cross=False); good2=closure(2,[0,3,7])
    rnd=random.Random(1); xx=[0]+[rnd.randrange(1,P) for _ in range(2)]
    control(closure(2,xx,cross=False)!=res[1][3][1]%P and closure(2,xx)==res[1][3][1]%P,'closure without the W(max(a,b)) term does not match the two-loop diagrams')
    # claim 2
    w=omega_series(); q=quad_series()
    claim(2,w==q,'omega from the exact beta function equals the root of 3w^2-2(3+e)w+4e(3-e)=0 through order e^%d: %s'%(M-1,' '.join(map(str,w[1:]))))
    # claim 3
    c=conj_series(); f=[(w[n+2]*3**(n+1))/2 for n in range(M-2)]; g=[(c[n+2]*3**(n+1))/2 for n in range(M-2)]
    rec=[F(1)]
    for n in range(1,M-2): rec.append(5*rec[n-1]+3*sum(rec[i]*rec[n-2-i] for i in range(n-1)))
    claim(3,w[1:6]==[2,F(2,3),F(10,9),F(56,27),F(340,81)]==c[1:6] and w[6]==F(2186,243) and c[6]==F(2168,243) and f==rec,'orders 1 to 5 agree with the published series and with the conjecture, order 6 is 2186/243 against 2168/243. Integers %s against %s'%(' '.join(map(str,f)),' '.join(map(str,g))))
    control(c!=w and c[:6]==w[:6],'the conjectured fraction fails the same test at order 6')
    # claim 4
    import mpmath as mp
    G=gammas_hp(5); L2,L3=mp.log(2),mp.log(3)
    a3=-mp.pi**2/2+8-45*L3+24*L2-18*L2**2-9*mp.polylog(2,mp.mpf(1)/4)
    pub=[(0,0,mp.mpf(1)/4),(0,1,0),(1,0,mp.mpf(1)/32),(1,1,-L2/16),(2,0,(7+6*L2)/512),(2,1,a3/512)]
    dev=max(abs(G[k][j]-v) for k,j,v in pub); g4=G[3][0]
    claim(4,dev<mp.mpf(10)**-20 and abs(g4-mp.mpf('0.02581007'))<2e-8,'high precision, not interval arithmetic: the closed equation gives the published gamma_nu in its scheme. One to three loops including order e: largest difference %s. Four loops: %s, published 0.02581007'%(mp.nstr(dev,2),mp.nstr(g4,12)))
    control(abs(G[2][1]-(a3+mp.mpf(1)/1000)/512)>mp.mpf(10)**-20,'a shift of the published three-loop constant by 0.001 is detected')
    # claim 5
    R=[check(n) for n in (1,2,3)]
    top=rate=0.
    for r1,r2 in ((1.,1.),(1.,30.),(30.,1.)):
        lim=finite_d_values(r1,r2,None); top=max(top,abs(lim).max()*(r1*r2)**2)
        for d in (14,200):
            q=finite_d_values(r1,r2,d); top=max(top,abs(q).max()*(r1*r2)**2); rate=max(rate,d*abs(q-lim).max()*(r1*r2)**2)
    claim(5,all(r[2]==0 for r in R) and len(lim)==216 and top<0.126 and rate<0.51,'exact: combinatorial part of Lemma 1 (identity (3) and the degree bound) holds in all %d cases (diagram, time order, size order) with 1, 2, 3 loops. Floating point: for all %d two-loop cases (diagram, time order), d = 14 and 200, three momentum pairs, |A_d| r1^2 r2^2 < 0.126 and d |A_d-A_inf| r1^2 r2^2 < 0.51'%(sum(r[0] for r in R),len(lim)))
    # claim 6
    import numpy as np
    from math import sqrt
    txt=[]; good=True
    for e,X in ((0.3,np.arange(12,21,2.)),(0.34,np.arange(12,21,2.))):
        wf=1+e/3-sqrt(9-30*e+13*e*e)/3; cf=2*e+(6*e**2-10*e**3)/(9-30*e+22*e*e)
        Gs=np.exp([lng(2*e*x,e) for x in X]); dG=np.abs(np.diff(Gs)); sl=-np.diff(np.log(dG))/2
        noise=2e-12*Gs[-1]/dG[-1]       # integration error of G over the last difference
        ait=sl[-1]-(sl[-1]-sl[-2])**2/(sl[-1]-2*sl[-2]+sl[-3])      # limit of a geometric approach, uses the slopes only
        good&=bool(np.all(np.diff(sl)>0)) and noise<2e-4 and abs(ait-wf)<2e-4 and abs(ait-cf)>2e-3
        txt.append('e=%.2f slopes %s, extrapolated %.4f, formula %.4f, conjecture %.4f, noise estimate %.0e'%(e,' '.join('%.4f'%z for z in sl),ait,wf,cf,noise))
    claim(6,good,'floating point illustration: slopes at increasing scale, and their Aitken limit, against the exponent of the formula. '+'. '.join(txt))
    print('time %.0f s'%(time.time()-t0)); print('ALL PASS' if ok_all else 'SOMETHING FAILED'); sys.exit(0 if ok_all else 1)
