"""Exact upper bounds r_m for the Pauli 1-norm of A^m*Delta_m(beta), uniformly for beta in [0,b1]."""
import numpy as np
from fractions import Fraction as F
from math import comb, factorial, lcm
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
