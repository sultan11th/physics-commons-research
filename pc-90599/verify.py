"""Checks the certificate that Heisenberg chains and rings are fully separable for 0<=beta<=beta_1.
Run: python3 -I verify.py   (needs numpy, exact integers and fractions except in claim 5).  Notation: proof.md."""
import numpy as np
from fractions import Fraction as F
from math import comb, factorial, lcm, isqrt
import json, os, sys, time
PR=[2147483647,2147483629,2147483587,2147483579,2147483563,2147483549]
# letters: 0=I 1=X 2=Z 3=Y, the product of two letters is xor.  REAL phase 0, +i -> 1, -i -> -1
def _phase():
    M={0:np.eye(2,dtype=complex),1:np.array([[0,1],[1,0]],complex),2:np.diag([1,-1]).astype(complex),3:np.array([[0,-1j],[1j,0]])}
    t=np.zeros((4,4),int)
    for a in range(4):
        for u in range(4):
            q=np.trace(M[a]@M[u]@M[a^u])/2
            t[a,u]=int(round(q.imag)); assert abs(q-(1 if t[a,u]==0 else 1j*t[a,u]))<1e-12
    return t
PH=_phase()
def letters(n):
    N=4**(n-1); idx=np.arange(N); L=[(idx>>(2*(n-2-i)))&3 for i in range(n-1)]
    x=np.zeros(N,int)
    for l in L: x=x^l
    return idx,L+[x]
def powers(n,K,ps):
    """integer Pauli coefficients of X^k, X=sum sigma_i.sigma_{i+1} on n sites, k=0..K, modulo each prime"""
    N=4**(n-1); out=np.zeros((len(ps),K+1,N),np.int64); out[:,0,0]=1
    if n==1: return out
    idx,L=letters(n); ops=[]
    for i in range(n-1):
        for a in (1,2,3):
            src=idx^(a<<(2*(n-2-i)))
            if i+1<n-1: src=src^(a<<(2*(n-3-i)))
            p=PH[a][L[i]^a]; q=PH[a][L[i+1]^a]          # phases of sigma^a acting on the source letters
            s=np.where((p==0)&(q==0),1,-p*q)            # i*i=-1, mixed phases are imaginary and cancel
            ops.append((src,s))
    P=np.array(ps)[:,None]
    for k in range(K):
        y=np.zeros((len(ps),N),np.int64)
        for src,s in ops: y+=out[:,k][:,src]*s
        out[:,k+1]=y%P
    return out
def smul(a,b,N): # truncated product of coefficient lists
    c=[F(0)]*(N+1)
    for i,x in enumerate(a[:N+1]):
        if x:
            for j,y in enumerate(b[:N+1-i]): c[i+j]+=x*y
    return c
def spow(a,m,N):
    r=[F(1)]+[F(0)]*N
    for _ in range(m): r=smul(r,a,N)
    return r
def expup(x,N=40): # upper bound of exp(x), 0<=x<=1
    s=sum(x**k/factorial(k) for k in range(N+1)); return s+2*x**(N+1)/factorial(N+1)
def Aup(b): return (3*(sum((-b/4)**k/F(factorial(k)) for k in range(41)))+expup(3*b/4))/4
def Bup(b): return (expup(3*b/4)-sum((-b/4)**k/F(factorial(k)) for k in range(40)))/4   # |B|, 40 terms end on a negative term

AX={0:1,1:3,2:2}                                          # axis x,y,z -> letter code
def eps(i,j,k): return (i-j)*(j-k)*(k-i)//2
def base_words(m,flip=1):
    """open base string with m active bonds: compressed word -> {(p,e): integer}; p primed bonds, e factors eta.
    site entries: (0,i)->s_i, (i,0)->s_i, (i,j)->eta d_ij, (i,j')->(e_i x e_j).s, (i',j)->(e_j x e_i).s, (i',j')->0"""
    st={((i,0),AX[i],0,0):1 for i in range(3)}            # (right label, word so far, p, e)
    for _ in range(m-1):
        ns={}
        def add(k,v): ns[k]=ns.get(k,0)+v
        for ((i,pr),w,p,e),v in st.items():
            for j in range(3):
                if not pr:
                    if i==j: add(((j,0),w*4,p,e+1),v)
                    else:
                        k=3-i-j; add(((j,1),w*4+AX[k],p+1,e),v*eps(i,j,k))
                elif i!=j:
                    k=3-i-j; add(((j,0),w*4+AX[k],p,e),v*eps(j,i,k))
        st=ns
    out={}
    for ((i,pr),w,p,e),v in st.items():
        if not pr and v: out.setdefault(w,{}); out[w][p,e]=out[w].get((p,e),0)+v*flip**p   # last letter s_i is implied
    return out
def rbounds(b1,kap,z2,MM,extra=10,log=None):
    """returns {m: r_m}, 2<=m<=MM"""
    Kmax=MM+extra; res={}
    cz=[F(0)]+[F(3,4)**k/factorial(k) for k in range(1,Kmax+1)]
    ca=[F(0)]+[(3*F(-1,4)**k+F(3,4)**k)/4/factorial(k) for k in range(1,Kmax+1)]
    cB=[F(0)]+[(F(3,4)**k-F(-1,4)**k)/4/factorial(k) for k in range(1,Kmax+1)]
    assert min(ca)>=0 and min(cB)>=0
    maj=[x+y for x,y in zip(cz,ca)]
    top=max(int(factorial(k)*4**k*spow(maj,MM,Kmax)[k]) for k in range(Kmax+1)); 
    for m in range(1,MM): # intermediate m too
        q=spow(maj,m,Kmax); top=max(top,max(int(factorial(k)*4**k*q[k]) for k in range(Kmax+1)))
    ps=[];Q=1
    for p in PR:
        if Q>4*top+4: break
        ps.append(p);Q*=p
    assert Q>4*top+4
    P=np.array(ps)[:,None]
    a=[(3+(-3)**k)//4 for k in range(Kmax+1)]
    E=[];FF=[];D=[None]
    for l in range(MM+1):
        e=powers(l+1,Kmax,ps); E.append(e)
        if l<MM:
            f=np.zeros_like(e)
            for k in range(Kmax+1):
                for q in range(k+1):
                    if a[q]: f[:,k]=(f[:,k]+np.array([comb(k,q)*a[q]%p for p in ps])[:,None]*e[:,k-q])%P
            FF.append(f)
        if l==0: continue
        d=e.copy(); 
        # last bond unused: A E_{l-1} x 1
        N1=4**(l-1); i1,L1=letters(l) if l>1 else (np.array([0]),[np.array([0])])
        d[:,:,i1*4+L1[-1]]-=FF[l-1]
        for j in range(1,l):
            nl=l-j; il,LL=letters(nl) if nl>1 else (np.array([0]),[np.array([0])])
            left=(il*4+LL[-1])*4**j                      # full left word, then the free letters of the right run
            f=FF[l-1-j]; dj=D[j]; tgt=(left[:,None]+np.arange(4**j)[None,:])
            acc=np.zeros((len(ps),Kmax+1,len(il),4**j),np.int64)
            for k in range(j,Kmax+1):
                for q in range(j,k+1):
                    c=np.array([comb(k,q)%p for p in ps])[:,None]
                    acc[:,k]=(acc[:,k]+((c*f[:,k-q])%P)[:,:,None]*dj[:,q][:,None,:])%P[:,:,None]
            d[:,:,tgt.ravel()]-=acc.reshape(len(ps),Kmax+1,-1)
        d%=P[:,:,None]; D.append(d); assert not d[:,:l].any()     # D_l starts at order l
        if l<2: continue
        m=l;K=m+extra;_tc={}
        R=d[:,m:K+1].reshape(-1,d.shape[2]).T            # rows: words, columns: Taylor orders m..K modulo each prime
        base=base_words(m); keys=sorted({k for v in base.values() for k in v})
        NC=np.zeros((R.shape[0],len(keys)),np.int64)
        for w,v in base.items():
            for k,x in v.items(): NC[w,keys.index(k)]=x
        last=letters(m+1)[1][-1]
        nk=K+1-m; full=np.hstack([R,NC,(last==0).astype(np.int64)[:,None]])
        nz=np.flatnonzero(full[:,:-1].any(1)); full=np.ascontiguousarray(full[nz])
        uq,first,ct=np.unique(full.view([('',np.int64)]*full.shape[1]).ravel(),return_index=True,return_counts=True)
        rows=uq.view(np.int64).reshape(-1,full.shape[1]); ct=[int(x) for x in ct]
        co=np.zeros((len(rows),nk),object)
        for t,p in enumerate(ps):
            w=Q//p; co=co+rows[:,t*nk:(t+1)*nk].astype(object)*(w*pow(w,-1,p))
        co%=Q; co=np.where(co>Q//2,co-Q,co)
        # polynomials A^m*D_m part and base part on a common monomial basis, then Bernstein coefficients on [0,b1]
        cols=[[F(0)]*(k-m)+[F(-1,4)**k/factorial(k)]+[F(0)]*(K-k) for k in range(m,K+1)]
        BmB=spow([-x for x in cB],m,K)
        for p,e in keys:                                  # base word weight: B^m * (-z2)^p * (1-kap*beta)^e
            s=smul(BmB,spow([F(1),-kap],e,K),K); cols.append([-(-z2)**p*x for x in s[m:]]); assert not any(s[:m])
        BM=[[F(comb(j,k),comb(K,k))*b1**k if k<=j else F(0) for k in range(m,K+1)] for j in range(m,K+1)]
        G=[[sum(BM[j][k]*c[k] for k in range(j+1)) for c in cols] for j in range(nk)]
        Z=1
        for r in G:
            for x in r: Z=lcm(Z,x.denominator)
        GI=np.array([[int(x*Z) for x in r] for r in G],object)
        be=np.hstack([co,rows[:,len(ps)*nk:-1].astype(object)]).dot(GI.T)
        sup=[max(abs(x) for x in r) for r in be]          # |polynomial| <= sup/Z on [0,b1]
        lastI=rows[:,-1]
        # truncation: majorant series beyond order K
        t1=(expup(3*b1/4)-1+Aup(b1)-1)**m-sum(x*b1**k for k,x in enumerate(spow(maj,m,K)))
        t2=F(0)
        for v in base.values():
            for (p,e),x in v.items():
                if (p,e) not in _tc: 
                    s2=smul(spow(cB,m,K),spow([F(1),kap],e,K),K)
                    _tc[p,e]=abs(z2)**p*(Bup(b1)**m*(1+kap*b1)**e-sum(y*b1**k for k,y in enumerate(s2)))
                t2+=abs(x)*_tc[p,e]
        assert t1>=0 and t2>=0
        if m==2:                                          # Delta_2 = id + x12 (M12+M23) + x13 M13
            idx={int(w):k for k,w in enumerate(nz)}; 
            def row(l1,l2):
                w=l1*4+l2; f=full[idx[w]]
                return next(k for k in range(len(rows)) if (rows[k]==f).all())
            for x in (1,2,3): assert row(x,x)==row(1,1) and row(x,0)==row(1,0) and row(0,x)==row(0,1)
            k0,k12,k23,k13=row(0,0),row(1,1),row(0,1),row(1,0)
            assert (be[k12]==be[k23]).all() and min(be[k12])>=0 and sum(ct)==10
            res[2]=(F(int(sup[k0]+3*sup[k12]+3*max(abs(x) for x in be[k13]-be[k12])),Z)+t1+t2,F(0))
        else:
            pI=F(sum(c*int(x) for c,x,f in zip(ct,sup,lastI) if f),Z); pS=F(sum(c*int(x) for c,x,f in zip(ct,sup,lastI) if not f),Z)
            res[m]=(pI+t1+t2,pS)
        if log: log(f"  m={m}: {len(ct)} word classes, r_I <= {float(res[m][0]):.4e}, r_S <= {float(res[m][1]):.4e}, truncation <= {float(t1+t2):.1e}")
    return res
RD=10**12
def _scale(x): return F(2)**(60-(abs(x.numerator).bit_length()-x.denominator.bit_length()))
def up(x):                                                # round up, relative error below 2^-58
    if x==0: return F(0)
    q=_scale(x); y=x*q; return F(-((-y.numerator)//y.denominator))/q
def dn(x): return -up(-x)
def sqrt_up(x):                                           # rational upper bound of sqrt(x)
    n=x.numerator*RD*RD; d=x.denominator; r=F(isqrt(n//d)+1,RD); assert r*r>=x; return r
KAPPA=F(22732396,10**7)                                   # > 1+4/pi, because pi > 3.14159265
assert 1+4/F(314159265,10**8)<KAPPA
NMAX=60
def tails(b1,z2,r,MM):
    """r_m for MM<m<=NMAX, a geometric bound beyond, and ring remainders (all for the A-scaled operators)"""
    A=Aup(b1);B=up(Bup(b1));x=3*b1/4;y=up(expup(x)-1-x+A-1);g=up(KAPPA*b1/4)
    v=(up(x),y);rI=dict((m,up(a[0])) for m,a in r.items());rS=dict((m,up(a[1])) for m,a in r.items())
    n=(F(3),F(0));Bm=B;hist={}                            # n: 1-norm counts of base strings ending unprimed / primed
    for m in range(1,NMAX+1):
        hist[m]=v
        if m>MM: rI[m]=up(v[0]+v[1]+Bm*n[0]);rS[m]=F(0)
        v=(up(v[0]*g+v[1]*x),up((v[0]+v[1])*y));n=(up(n[0]+2*n[1]),up(2*z2*n[0]));Bm=up(Bm*B)
    # growth rates: mu for the transfer matrix ((g,y),(x,y)), nu for the base strings
    mu=next(F(k,1000) for k in range(1,1000) if (F(k,1000)-g)*(F(k,1000)-y)>=x*y and F(k,1000)>max(g,y))
    nu=B*next(F(k,1000) for k in range(1000,3000) if F(k,1000)*(F(k,1000)-1)>=4*z2)
    # right vector u=(1,w)^T with T u <= mu u gives (row vector).T^j.(1,1)^T <= mu^j * C
    w=x/(mu-y); assert g+y*w<=mu and x+y*w<=mu*w
    vN=hist[NMAX]; Cv=(vN[0]+vN[1]*w)/min(1,w)
    w2=2*z2/(nu/B); assert 1+2*w2<=nu/B
    ln=(F(3),F(0))
    # base strings: count_{m} <= 3*(nu/B)^(m-1)/1, unprimed component at most the weighted sum
    tail=lambda m:Cv*mu**(m-NMAX)+3*B*nu**(m-1)           # bound for r_m, m>=NMAX
    ring={}
    M=(F(1),F(0),F(0),F(1)); T=(g,y,x,y)
    def mul(a,b): return (a[0]*b[0]+a[1]*b[2],a[0]*b[1]+a[1]*b[3],a[2]*b[0]+a[3]*b[2],a[2]*b[1]+a[3]*b[3])
    P={q:(F(1),F(0),F(0),F(1)) for q in (2,-1)}
    for L in range(1,NMAX+1):
        M=tuple(up(t) for t in mul(M,T)); P={q:mul(P[q],(F(1),z2*q,F(q),F(0))) for q in P}
        ring[L]=up(M[0]+M[3]+9*KAPPA**(L-2)*(b1/4)**L+B**L*sum(k*(P[q][0]+P[q][3]) for q,k in ((2,1),(-1,2))))
    ringtail=lambda L:2*mu**L+9/KAPPA**2*g**L+6*nu**L
    return dict(rI=rI,rS=rS,mu=mu,nu=nu,tail=tail,ring=ring,ringtail=ringtail,Cv=Cv,B=B)
def geo(C,z,m0,lin=False):                                # sum_{m>=m0} C z^m  or  sum (m+1) C z^m
    assert z<1
    return C*z**m0/(1-z) if not lin else C*z**m0*((m0+1)/(1-z)+z/(1-z)**2)
def ledger(c,q2,q3,s,rho1,t):
    """lower bounds rho_n (E_n[.;0] >= rho_n E_{n-1}[.;0] x I) and the suprema of the shift sums"""
    rI,rS=t['rI'],t['rS'];rho=[None,rho1];sI={};sS={}
    for n in range(2,NMAX+1):
        a=b=F(0);p=F(1)
        for m in range(1,n):
            p=dn(p*rho[n-m])
            if m>1: a+=up(rI[m]/p);b+=up(rS[m]/p)
        strength=q2 if n==2 else q3 if n==3 else s
        rho.append(dn(1-3*c/strength-a-b)); sI[n],sS[n]=a,b
        if rho[-1]<=0: return None
    # n>NMAX: windows that stay in n0..; earlier rho_j are corrected by the factor corr
    n0=8; cut=NMAX-n0
    for delta in (F(1,10**5),F(1,10**4),F(1,1000),F(1,300),F(1,100)):
        rinf=min(rho[n0:])-delta; corr=F(1)
        for j in range(1,n0): corr*=max(F(1),rinf/rho[j])
        if t['mu']>=rinf or t['nu']>=rinf: continue
        SI=sum(rI[m]/rinf**m*(1 if m<=cut else corr) for m in range(2,NMAX+1))
        SS=sum(rS[m]/rinf**m*(1 if m<=cut else corr) for m in range(2,NMAX+1))
        SI+=corr*(geo(t['Cv']/t['mu']**NMAX,t['mu']/rinf,NMAX+1)+geo(3*t['B']/t['nu'],t['nu']/rinf,NMAX+1))
        if 1-3*c/s-SI-SS>=rinf: break
    else: return None
    return dict(rho=rho,rinf=rinf,sI=sI,sS=sS,supI=max(max(sI.values()),SI),supS=max(max(sS.values()),SS))
def start_ok(q,gr,eta):
    """|b+b'+b'xg+bxg'| <= 1+eta b.b' for b,b' of length q and g,g' of length gr (all angles)"""
    for e in (eta,F(1)):
        a2=e*e*q**4+4*q*q*gr*gr; a1=2*e*q*q-2*q*q; a0=1-2*q*q-4*q*q*gr*gr   # a2 C^2+a1 C+a0 >= 0 on [-1,1]
        C=max(F(-1),min(F(1),-a1/(2*a2)))
        if a2*C*C+a1*C+a0<0 or 1-q*q<0: return False
    return True
def rat_angle(p): d=1+p*p; return (1-p*p)/d,2*p/d         # cos, sin
def split(RI,RS):
    """for b along z the last letters x,y (two thirds of R_S by symmetry) take the tilted shift, the letter z takes the flat one"""
    return RI+RS/3,2*RS/3
def step_targets(c,eta_e,z2,src,dst,nu,RS):
    (q,gq),(s,g)=src,dst
    amp=[up(c/q*sqrt_up(1+(g+t*z2*s*q/gq)**2)) for t in (1,-1)]
    return [s*(1-nu*RS)]+amp+[-c/q/2]*2+[-c*eta_e*s/q/2]*2
def atom_cols(sign,pa,ps):
    ca,sa=rat_angle(pa);cp,sp=rat_angle(ps)
    z=F(0);o=lambda v:[v,z] if sign==0 else [z,v]
    return [ca]+o(sa*cp)+o(ca*sp)+o(sp)
def check_step(c,eta,z2,src,dst,nu,RI,RS,cert):
    """exact check of a decomposition certificate for the boundary step src -> dst; returns the slack"""
    RI,RS=split(RI,RS); om=sqrt_up(1+nu*nu*dst[0]**2); room=1-RI-om*RS; worst=None
    if s_bad(dst[0]*(1-nu*RS),room): return None
    for eta_e,atoms in zip((eta,F(1)),cert):
        tg=step_targets(c,eta_e,z2,src,dst,nu,RS);S=[F(0)]*7;mass=F(0)
        for sign,pa,ps,v in atoms:
            v=F(v); assert v>=0; col=atom_cols(sign,F(pa),F(ps)); mass+=v
            for i in range(7): S[i]+=v*col[i]
        if not all(S[i]==tg[i] for i in (0,3,4,5,6)) or not all(S[i]>=tg[i] for i in (1,2)): return None
        if mass>room: return None
        worst=room-mass if worst is None else min(worst,room-mass)
    return worst
def s_bad(w,room): return w<0 or w>room
def ring_check(c,z2,q,gr,L0,t):
    """returns the smallest slack of the ring inequality over all L>=4"""
    x=3*c/q;tt=c*c*z2/(q*gr);M0=sqrt_up(2*x*x+36*tt*tt);p=3*c*c/(q*q)
    if not (p<=x and sqrt_up(2*(x-p)**2+36*tt*tt)<=M0-p): return None
    rho=[None,F(1)]+L0['rho'][2:];rI,rS=t['rI'],t['rS'];worst=None
    for L in range(4,NMAX+1):
        a=F(0);pr=F(1)
        for m in range(1,L):
            pr=dn(pr*rho[L-m])
            if m>1: a+=up((m+1)*(rI[m]+rS[m])/pr)
        sl=1-M0-a-t['ring'][L]/pr; worst=sl if worst is None else min(worst,sl)
    r=min(L0['rinf'],min(rho[1:]))                        # L>NMAX
    a=sum((m+1)*(rI[m]+rS[m])/r**m for m in range(2,NMAX+1))+geo(t['Cv']/t['mu']**NMAX,t['mu']/r,NMAX+1,True)+geo(3*t['B']/t['nu'],t['nu']/r,NMAX+1,True)
    L=NMAX+1; assert max(t['mu'],t['nu'])<r
    return min(worst,1-M0-a-t['ringtail'](L)/r**(L-1))
def criterion(b1,kap,z2,r,MM,cert,log=print):
    P={k:F(v) for k,v in cert['params'].items()}
    ex=expup(b1); c=up((ex-1)/(ex+3)); eta=1-kap*b1; t=tails(b1,z2,r,MM)
    q,gr,s2,g2,s,g=(P[k] for k in ('q','gr','s2','g2','s','g')); out={}
    L1=ledger(c,q,s2,s,1-q,t); L0=ledger(c,s,s,s,F(1),t)
    if not L0 or not L1: log("  recursion for rho_n breaks down");return None
    if not (gr<=g2 and gr<=g and q<=s2 and q<=s): return None
    out['start']=start_ok(q,gr,eta)
    out['step n=2']=check_step(c,eta,z2,(q,gr),(s2,g2),F(0),F(0),F(0),cert['step2'])
    RI,RS=P['RI'],P['RS']                                 # declared bounds for the shift sums
    if L1['sI'][3]>P['RI3'] or L1['sS'][3]>P['RS3'] or max(L0['supI'],L1['supI'])>RI or max(L0['supS'],L1['supS'])>RS:
        log("  declared shift sums are too small");return None
    log(f"  shift sums, computed supremum / declared: R_I {float(max(L0['supI'],L1['supI'])):.6f} / {float(RI)}, R_S {float(max(L0['supS'],L1['supS'])):.6f} / {float(RS)}, at n=3 R_I {float(L1['sI'][3]):.6f} / {float(P['RI3'])}, R_S {float(L1['sS'][3]):.6f} / {float(P['RS3'])}")
    out['step n=3']=check_step(c,eta,z2,(s2,g2),(s,g),P['nu3'],P['RI3'],P['RS3'],cert['step3'])
    out['steady step']=check_step(c,eta,z2,(s,g),(s,g),P['nu'],RI,RS,cert['steady'])
    out['ring']=ring_check(c,z2,q,gr,L0,t)
    log(f"  c<={float(c):.6f} eta>={float(eta):.4f} mu={float(t['mu'])} rho_inf(open)={float(L0['rinf']):.4f} rho_inf(left field)={float(L1['rinf']):.4f} R_I={float(RI):.4f} R_S={float(RS):.4f}")
    for k,v in out.items(): log(f"  {k}: "+("FAIL" if v is None or v is False else "ok" if v is True else f"slack {float(v):.5f}"))
    return out if all(v is True or (v is not None and v is not False and v>=0) for v in out.values()) else None
# ---------------------------------------------------------------- floating-point consistency checks (not part of the proof)
def dense(beta,n,ring=False):
    P=[np.array([[0,1],[1,0]],complex),np.array([[0,-1j],[1j,0]]),np.diag([1,-1]).astype(complex)]
    H=np.zeros((2**n,2**n),complex)
    for i in range(n if ring else n-1):
        for p in P:
            o=np.eye(1)
            for j in range(n): o=np.kron(o,p if j in (i,(i+1)%n) else np.eye(2))
            H+=o/4
    w,U=np.linalg.eigh(H); return (U*np.exp(-beta*w))@U.conj().T
PAU=np.array([[[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]]],complex)
def coeffs(M,n):
    X=M.reshape([2]*(2*n)).transpose([k for i in range(n) for k in (i,n+i)]).reshape([4]*n)
    T=PAU.conj().reshape(4,4)/2
    for i in range(n): X=np.moveaxis(np.tensordot(T,X,axes=(1,i)),0,i)
    return X.real
def oper(X):
    n=X.ndim; Y=X.astype(complex)
    for i in range(n): Y=np.moveaxis(np.tensordot(PAU.reshape(4,4).T,Y,axes=(1,i)),0,i)
    return Y.reshape([2]*(2*n)).transpose([2*i for i in range(n)]+[2*i+1 for i in range(n)]).reshape(2**n,2**n)
def min_ppt(M,n):
    T=M.reshape([2]*(2*n)); best=1e9
    for S in range(2**(n-1)):
        ax=list(range(2*n))
        for i in range(n):
            if S>>i&1: ax[i],ax[n+i]=ax[n+i],ax[i]
        best=min(best,np.linalg.eigvalsh(T.transpose(ax).reshape(2**n,2**n))[0])
    return best
def site_tensor(eta):
    T=np.zeros((7,4,7));T[0,0,0]=1
    for i in range(3):
        T[0,1+i,1+i]=T[1+i,1+i,0]=1;T[1+i,0,1+i]=eta
        for j in range(3):
            for k in range(3): T[1+i,1+k,4+j]+=eps(i,j,k);T[4+i,1+k,1+j]+=eps(j,i,k)
    return T
def ring_identity(beta,kap,z2,L):
    """Lemma 2 rebuilt by brute force: every bond subset, every run labelled string or remainder. Returns three residuals."""
    x=np.exp(beta);A=np.exp(-beta/4)*(3+x)/4;c=(x-1)/(x+3);T=site_tensor(1-kap*beta);W=np.r_[0,[-c]*3,[z2*c]*3];W1=W.copy();W1[0]=1
    X=[np.array(1.)]+[coeffs(dense(beta,n),n)/A**(n-1) for n in range(1,L+1)]
    one=np.array([1.,0,0,0]); full=2**L-1
    def runs(U):                                         # maximal cyclic runs of used bonds, bond i joins sites i and i+1
        return [(i,next(k for k in range(1,L) if not U>>((i+k)%L)&1)) for i in range(L) if U>>i&1 and not U>>((i-1)%L)&1]
    def place(parts):                                    # tensor product of (start site, operator), identity elsewhere
        op=np.array(1.);sites=[]
        for st,o in parts: op=np.multiply.outer(op,o);sites+=[(st+k)%L for k in range(o.ndim)]
        for s in range(L):
            if s not in sites: op=np.multiply.outer(op,one);sites.append(s)
        return np.moveaxis(op,list(range(L)),sites)
    def DX(V): return place([(i,X[m+1]) for i,m in runs(V)])
    # D of a run by the inclusion-exclusion definition on the ring, B of a run by direct contraction
    D={};B={}
    for m in range(1,L):
        U=2**m-1; d=sum((-1)**bin(U^V).count('1')*DX(V) for V in range(U+1)); D[m]=d[(slice(None),)*(m+1)+(0,)*(L-m-1)]
        v=T[0]
        for _ in range(m): v=np.tensordot(v*W,T,axes=(-1,0))
        B[m]=v[...,0]
    Xring=coeffs(dense(beta,L,True),L)/A**L
    Do=Xring+sum((-1)**(L-bin(V).count('1'))*DX(V) for V in range(full))
    v=T
    for _ in range(L-1): v=np.tensordot(v*W,T,axes=(-1,0))
    Bo=np.trace(v*W,axis1=0,axis2=L+1)
    C=Bo.copy();rods=0*C                                 # brute-force C_L and rod sum
    for U in range(full):
        rr=runs(U)
        for lab in range(2**len(rr)):
            op=place([(i,(D[m]-B[m]) if lab>>k&1 else B[m]) for k,(i,m) in enumerate(rr)])
            if any(lab>>k&1 and (L-1-i)%L<=m for k,(i,m) in enumerate(rr)): rods=rods+op
            else: C=C+op
    # the same two objects from the boundary operators and from (2.3)
    De={m:D[m]-B[m] for m in D}; CE=0*C
    for i in range(7):
        left=np.eye(7)[i]; Y=[None,np.tensordot(left,T,axes=(0,0))]
        for n in range(2,L):
            y=np.tensordot(Y[n-1]*W1,T,axes=(-1,0))
            for m in range(2,n): y[...,0]+=np.multiply.outer(Y[n-m-1][...,0],De[m]) if n-m-1>0 else left[0]*De[m]
            Y.append(y)
        for j in range(7): CE+=W1[i]*W1[j]*np.multiply.outer(Y[L-1][...,j],T[j,:,i])
    RE=0*C
    for m in range(2,L):
        for st in range(L-1-m,L): RE+=place([(st,De[m])]+([((st+m+1)%L,X[L-m-1])] if L-m-1 else []))
    return abs(C-CE).max(),abs(rods-RE).max(),abs(Xring-CE-RE-(Do-Bo)).max()
def moment_checks(b1,kap,z2,cert):
    """builds the measures V of (5.2) from the atoms with the orientation fixed in the proof, and those of (6.1); returns residuals"""
    P={k:float(F(v)) for k,v in cert['params'].items()}; x=np.exp(float(b1));c=float(up((expup(b1)-1)/(expup(b1)+3)));z=float(z2);S=PAU
    ez=np.array([0,0,1.]);worst=0.
    for key,(q,gq),(s,g),nu,RS in (('step2',(P['q'],P['gr']),(P['s2'],P['g2']),0.,0.),('step3',(P['s2'],P['g2']),(P['s'],P['g']),P['nu3'],P['RS3']),('steady',(P['s'],P['g']),(P['s'],P['g']),P['nu'],P['RS'])):
        RSb=2*RS/3
        for eta,atoms in zip((1-float(kap*b1),1.),cert[key]):
            for chi0 in (1,-1):
                amp={0:0.,1:0.};lst=[]
                for sg,pa,ps,v in atoms:
                    ca,sa=map(float,rat_angle(F(pa)));cp,sp=map(float,rat_angle(F(ps))); lst.append((sg,ca,sa,cp,sp,float(F(v)))); amp[sg]+=float(F(v))*sa*cp
                M0=np.zeros((2,2),complex);M1=np.zeros((3,2,2),complex);M2=M1.copy()
                for sg,ca,sa,cp,sp,v in lst:
                    chi=(1-2*sg)*chi0                    # chi_0=-1: exchange the labels chi and reflect delta
                    th=chi0*g+chi*z*s*q/gq; need=c/q*np.sqrt(1+th*th); kapa=np.arccos(min(1.,need/amp[sg]))
                    for d in (np.arctan(th)+kapa,np.arctan(th)-kapa):
                        for k in range(8):
                            u=np.array([np.cos(k*np.pi/4),np.sin(k*np.pi/4),0]);a=cp*u+sp*ez
                            w=-sa*(np.cos(d)*u+np.sin(d)*np.cross(u,ez))+ca*ez
                            V=v/16*(S[0]+np.tensordot(w,S[1:],axes=1)); M0+=V
                            M1+=q*a[:,None,None]*V;M2+=gq*chi*a[:,None,None]*V
                mass=sum(l[5] for l in lst); T0=mass*S[0]+s*(1-nu*RSb)*S[3]; E3=np.eye(3)
                T1=np.array([-c*(S[1+i]+eta*s*(i==2)*S[0]+chi0*g*np.tensordot(np.cross(E3[i],ez),S[1:],axes=1)) for i in range(3)])
                T2=np.array([z*c*s*np.tensordot(np.cross(ez,E3[i]),S[1:],axes=1) for i in range(3)])
                worst=max(worst,abs(M0-T0).max(),abs(M1-T1).max(),abs(M2-T2).max())
    # ring atoms of Lemma 8 at the corner (x,p,t), averaged over the 24 rotations of the cube (exact for these moments)
    q,g=P['q'],P['gr'];X=3*c/q;t=z*c*c/(q*g);p=3*c*c/q**2;m1=np.sqrt(2*(X-p)**2+36*t*t);th=np.arctan2(6*t,np.sqrt(2)*(X-p))
    R=[];import itertools
    for pm in itertools.permutations(range(3)):
        for sgn in itertools.product((1,-1),repeat=3):
            m=np.zeros((3,3))
            for i in range(3): m[i,pm[i]]=sgn[i]
            if np.linalg.det(m)>0: R.append(m)
    A0,B0=np.array([1.,0,0]),np.array([0,1.,0]); at=[]
    for chi in (1,-1): at.append((m1/2,A0,-chi,B0,chi,-np.cos(th)*(A0+B0)/np.sqrt(2)+chi*np.sin(th)*np.cross(A0,B0)))  # (mass,a,chi',a',chi,w)
    for ch1 in (1,-1):
        for ch in (1,-1): at.append((p/4,A0,ch1,A0,ch,-A0))
    mo={k:0 for k in ('a','b','xa','xb','ab','1ab','2ab','12ab')}
    for v,a,c1,b,c2,w in at:
        for r in R:
            a_,b_,w_=r@a,r@b,r@w; V=v/24*(S[0]+np.tensordot(w_,S[1:],axes=1)); ab=np.multiply.outer(np.outer(a_,b_),V)
            for k,val in (('a',np.multiply.outer(a_,V)),('b',np.multiply.outer(b_,V)),('xa',c2*np.multiply.outer(a_,V)),('xb',c1*np.multiply.outer(b_,V)),('ab',ab),('1ab',c1*ab),('2ab',c2*ab),('12ab',c1*c2*ab)): mo[k]=mo[k]+val
    ep=np.array([[[eps(i,j,k) for k in range(3)] for j in range(3)] for i in range(3)],float)
    sig=np.array([S[1+i] for i in range(3)]); cr=np.tensordot(ep,S[1:],axes=1)
    ring=max(abs(q*mo['a']+c*sig).max(),abs(q*mo['b']+c*sig).max(),abs(mo['xa']).max(),abs(mo['xb']).max(),abs(mo['12ab']).max(),
      abs(q*q*mo['ab']-c*c*np.multiply.outer(np.eye(3),S[0])).max(),abs(q*g*mo['1ab']+z*c*c*cr).max(),abs(q*g*mo['2ab']-z*c*c*cr).max())
    return worst,ring
def float_checks(b1,kap,z2,r,t,cert):
    P={k:float(F(v)) for k,v in cert['params'].items()}; ok=True; z=float(z2)
    rows=[]
    for beta in (float(b1)/2,float(b1)):
        x=np.exp(beta);A=np.exp(-beta/4)*(3+x)/4;c=(x-1)/(x+3);eta=1-float(kap)*beta;T=site_tensor(eta);W=np.r_[0,[-c]*3,[z*c]*3];W1=W.copy();W1[0]=1
        E=[None]+[coeffs(dense(beta,n),n)/A**(n-1) for n in range(1,8)];D={};base={}
        v=T[0]                                           # letters.., right index
        for m in range(1,7):
            v=np.tensordot(v*W,T,axes=(-1,0));base[m]=v[...,0]
            d=E[m+1]-np.multiply.outer(E[m],np.array([1.,0,0,0]))
            for k in range(1,m): d=d-np.multiply.outer(E[m-k],D[k])
            D[m]=d
        De={m:D[m]-base[m] for m in D}
        for m in range(3,7): ok&=abs(De[m]).sum()*A**m<=float(sum(r[m]))*(1+1e-9)
        rows.append("beta=%.3f: 1-norms m=3..6 "%beta+" ".join("%.3e"%(abs(De[m]).sum()*A**m) for m in range(3,7)))
        # boundary operators E_n[left field; right field] from the recursion, all indices kept
        def rec(left,N):
            Y=[None,np.tensordot(left,T,axes=(0,0))]
            for n in range(2,N+1):
                y=np.tensordot(Y[n-1]*W1,T,axes=(-1,0))
                for m in range(2,n):
                    y[...,0]+=np.multiply.outer(Y[n-m-1][...,0],De[m]) if n-m-1>0 else left[0]*De[m]
                Y.append(y)
            return Y
        Y=rec(np.eye(7)[0],6); ok&=all(abs(Y[n][...,0]-E[n]).max()<1e-12 for n in range(1,7))   # recursion gives exp(-beta H)
        rng=np.random.default_rng(1); worst=1e9
        for trial in range(6):
            u=rng.normal(size=(2,3));u/=np.linalg.norm(u,axis=1)[:,None];s1,s2=rng.choice([-1,1],2)
            for q0,g0,first in ((P['q'],P['gr'],(P['q'],P['gr'])),(0,0,(P['s'],P['g']))):
                Y=rec(np.r_[1,q0*u[0],s1*g0*u[0]],4)
                for n in range(1,5):
                    s,g=first if n==1 else (P['s2'],P['g2']) if n==2 and q0 else (P['s'],P['g'])
                    worst=min(worst,min_ppt(oper(Y[n]@np.r_[1,s*u[1],s2*g*u[1]]),n))
        led=ledger(F(int(c*10**12)+1,10**12),F(cert['params']['q']),F(cert['params']['s2']),F(cert['params']['s']),1-F(cert['params']['q']),t)['rho']
        wr=1e9; Y=rec(np.r_[1,P['q'],0,0,P['gr'],0,0],5)     # E_n[left;0]-rho_n E_{n-1}[left;0] x I
        for n in range(2,6): wr=min(wr,min_ppt(oper(Y[n][...,0]-float(led[n])*np.multiply.outer(Y[n-1][...,0],np.array([1.,0,0,0]))),n))
        ok&=wr>-1e-10; rows.append("   same for E_n - rho_n E_{n-1} x I, n<=5: %.4f"%wr)
        ok&=worst>-1e-10; rows.append("   smallest eigenvalue over partial transposes of boundary operators, n<=4: %.4f"%worst)
        # ring: closure of E_{L-1} + rods through site L + remainder = exp(-beta H_ring)
        for L in (4,5,6):
            full=coeffs(dense(beta,L,True),L)/A**L; tot=np.zeros([4]*L)
            yl=[rec(np.eye(7)[i],L-1)[L-1] for i in range(7)]
            for i in range(7):
                for j in range(7): tot+=W1[i]*W1[j]*np.multiply.outer(yl[i][...,j],T[j,:,i])
            for m in range(2,L):
                for start in range(L-1-m,L):              # rod on sites start..start+m (0-based, cyclic) containing site L-1
                    rest=L-m-1; op=np.multiply.outer(De[m],E[rest]) if rest else De[m]
                    tot+=np.moveaxis(op,list(range(L)),[(start+k)%L for k in range(L)])
            nr=abs(full-tot).sum(); ok&=nr*A**L<=float(t['ring'][L]); rows.append("   ring L=%d remainder %.3e, proved bound %.3e"%(L,nr*A**L,float(t['ring'][L])))
    for L in (4,5,6):
        res=ring_identity(float(b1),float(kap),z,L); ok&=max(res)<1e-12
        rows.append("ring decomposition (Lemma 2) L=%d, residuals against brute force: closure C_L %.1e, runs through site L %.1e, full identity %.1e"%((L,)+res))
    res=moment_checks(b1,kap,z2,cert); ok&=max(res)<1e-9
    rows.append("moment conditions rebuilt from atoms, residuals: chain (5.2) %.1e, ring (6.1) %.1e"%res)
    return ok,rows
# ---------------------------------------------------------------- main
if __name__=="__main__":
    here=os.path.dirname(os.path.abspath(__file__)); cert=json.load(open(os.path.join(here,"certificate.json")))
    T0=time.time(); b1=F(cert['beta1']); kap,z2,MM=F(1,2),F(1,3),10; res={}
    print(f"beta_1 = {b1}, eta = 1-beta/2, chirality weight 1/3, exact range m <= {MM}")
    r=rbounds(b1,kap,z2,MM,log=print)
    res[1]=all(r[m][0]>0 for m in range(2,MM+1)) and sum(r[3])<F(1,300) and sum(r[MM])<F(2,10**7)
    print("CLAIM 1: "+("PASS" if res[1] else "FAIL")+f" remainder 1-norms bounded exactly for all beta in [0,{b1}], m=2..{MM} [{time.time()-T0:.0f}s]")
    t=tails(b1,z2,r,MM); res[2]=t['mu']<F(1,3) and t['nu']<F(1,4)
    print(f"  growth rates mu={float(t['mu'])}, nu={float(t['nu']):.4f}, r_11<={float(t['rI'][11]):.2e}, ring remainder L=4: {float(t['ring'][4]):.3e}, L=6: {float(t['ring'][6]):.3e}")
    print("CLAIM 2: "+("PASS" if res[2] else "FAIL")+" tail bounds for all m>10 and all ring lengths, rate mu<1/3")
    out=criterion(b1,kap,z2,r,MM,cert)
    open_ok=out is not None and all(out[k] is True or out[k]>=0 for k in ('start','step n=2','step n=3','steady step'))
    res[3]=open_ok; print("CLAIM 3: "+("PASS" if res[3] else "FAIL")+f" induction closes: every open chain is fully separable for 0<=beta<={b1}")
    res[4]=out is not None and out['ring']>=0
    print("CLAIM 4: "+("PASS" if res[4] else "FAIL")+f" ring inequality holds for every L>=4: every ring is fully separable for 0<=beta<={b1}")
    quiet=lambda *a:None
    bad=json.loads(json.dumps(cert)); at=bad['steady'][0][0]; at[3]=str(F(at[3])*F(99,100))
    c1=criterion(b1,kap,z2,r,MM,bad,quiet) is None
    c2=criterion(F(9,20),kap,z2,r,MM,cert,quiet) is None       # even with the smaller remainders of beta_1
    c3=criterion(b1,kap,z2,{**r,**rbounds(b1,kap,-z2,6)},MM,cert,quiet) is None
    def spin2(beta):                                      # separable states of four spins satisfy <S_tot^2> >= 2
        R=dense(beta,4,True); C=coeffs(R,4); v=3.0        # <S_tot^2> = 3L/4 + (1/2) sum_{i<j} <s_i.s_j>
        for i in range(4):
            for j in range(i): v+=sum(C[tuple(a if k in (i,j) else 0 for k in range(4))] for a in (1,2,3))/C[0,0,0,0]/2
        return v
    m7,m4=spin2(0.70),spin2(float(b1)); c4=m7<2<m4
    print(f"  negative controls rejected: altered atom {c1}, beta=0.45 {c2}, wrong chirality sign {c3}, four-site ring <S_tot^2> = {m4:.4f} at beta_1, {m7:.4f} at 0.70 (entangled below 2)")
    fo,rows=float_checks(b1,kap,z2,r,t,cert)
    for x in rows: print("  "+x)
    if not fo: print('  a floating-point check failed')
    res[5]=c1 and c2 and c3 and c4 and bool(fo)
    print("CLAIM 5: "+("PASS" if res[5] else "FAIL")+" consistency check only, not part of the proof: floating-point comparison with exact diagonalisation, and negative controls")
    print(f"total {time.time()-T0:.0f}s"); sys.exit(0 if all(res.values()) else 1)
