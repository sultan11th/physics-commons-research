import numpy as np, itertools
from math import comb, gcd
from functools import reduce as red
# ---- integer basis of (C^2)^{x5}: orthogonal highest weight vectors by the path (Young-Yamanouchi) construction
def low(v,n):
    r=np.zeros_like(v)
    for q in range(n):
        b=1<<(n-1-q)
        for i in range(2**n):
            if not i&b: r[i|b]+=v[i]
    return r
def basis(n):
    cur={1:[np.array([1,0],dtype=object)]}
    for m in range(1,n):
        new={}
        for j in sorted(cur):
            for u in cur[j]:
                up=np.zeros(2**(m+1),dtype=object); up[0::2]=u; new.setdefault(j+1,[]).append(up)
                if j>=1:  # j -> j-1 : j*u|1> - (Lu)|0>
                    dn=np.zeros(2**(m+1),dtype=object); dn[1::2]=j*u; dn[0::2]=-low(u,m)
                    g=red(gcd,[int(x) for x in dn]); new.setdefault(j-1,[]).append(np.array([x//g for x in dn],dtype=object))
        cur=new
    return cur
B5=basis(5); SP=(1,3,5); MU={j:len(B5[j]) for j in SP}
rows=[];OFF={}
for j in SP:
    OFF[j]=len(rows)
    for u in B5[j]:
        w=u
        for k in range(j+1):
            rows.append(np.array([int(x) for x in w],dtype=np.int64))
            if k<j: w=np.array([x//(k+1) for x in low(w,5)],dtype=object)
TT=np.array(rows)                       # 32x32 integer
LC={1:1,3:3,5:10}                       # weights LC/binom(j,k)
WT={j:np.array([LC[j]//comb(j,k) for k in range(j+1)],float) for j in SP}
iY=np.array([[0,1],[-1,0]]); J4=red(np.kron,[iY]*4)
TYPES=list(itertools.combinations_with_replacement(SP,4))
PERM=list(itertools.permutations(range(4)))
def rand_proj(rng,maxden=16,refl=3):
    """exact projector: V Gaussian-dyadic 16x3 with V^+V=1. returns integer arrays (Vr,Vi,v),(Pr,Pi,p) scaled 2^v,2^p"""
    while True:
        V=np.eye(16,dtype=complex)[:,rng.choice(16,3,replace=False)]
        for _ in range(refl):
            s=rng.choice([4,8],p=[.6,.4]); w=np.zeros(16,complex); w[rng.choice(16,s,replace=False)]=rng.choice([1,-1,1j,-1j],s)
            V=V-np.outer(w,w.conj()@V)*(2/s)
        P=V@V.conj().T
        def den(M):
            for e in range(12):
                x=M*2**e
                if np.all(x==np.round(x.real)+1j*np.round(x.imag)): return e
        v,p=den(V),den(P)
        if v is None or p is None: continue
        if 2**p<=maxden and v<=3 and np.count_nonzero(P)>80: return V*2**v,v,P*2**p,p
def evalM(V,v,P,p):
    """dict (ordered type)-> complex S x S matrix (exact integers), scale 2^(2v+4p)"""
    R=P@J4.T; ax=[i for q in range(4) for i in (q,4+q,8+q,12+q,16+q)]
    out={}; rr=np.multiply.outer(R,R).reshape(-1); acc={}
    Hs=[]
    for a in range(3):
        h=np.multiply.outer(V[:,a],rr).reshape((2,)*20).transpose(ax).reshape(32,-1)
        for part in (h.real,h.imag):
            x=part
            for q in range(4): x=(TTf@x.reshape(32,-1)).T.reshape(32,-1)   # cyclic: after 4 rounds order is restored
            Hs.append(x.reshape(32,32,32,32))
    for t in itertools.product(SP,repeat=4):
        sl=tuple(slice(OFF[j],OFF[j]+MU[j]*(j+1)) for j in t); w=red(np.multiply.outer,[WT[j] for j in t]).ravel()
        S=int(np.prod([MU[j] for j in t]))
        X=[H[sl].reshape([y for j in t for y in (MU[j],j+1)]).transpose(0,2,4,6,1,3,5,7).reshape(S,-1) for H in Hs]
        re=np.hstack(X[0::2]); im=np.hstack(X[1::2]); W=np.tile(w,3)
        A=(re*W); C=(im*W); k=A@im.T
        out[t]=(A@re.T+C@im.T, k.T-k)
    return out
TTf=TT.astype(float)
def symM(out):
    """S4-average for each sorted type: returns list of (Re,Im), sum over 24 permutations (not divided)"""
    res=[]
    for t in TYPES:
        m=[MU[j] for j in t]; S=int(np.prod(m)); re=np.zeros((S,S)); im=np.zeros((S,S)); idx=np.arange(S).reshape(m)
        for pi in PERM:
            tp=tuple(t[pi[q]] for q in range(4))           # ordered type whose q-th factor is t[pi[q]]
            inv=np.argsort(pi); mp=[MU[j] for j in tp]
            ix=np.arange(S).reshape(mp).transpose(inv).ravel()   # element of sorted type -> index in ordered type
            a,b=out[tp]; g=np.ix_(ix,ix); re+=a[g]; im+=b[g]
        res.append((re,im))
    return res
def pauliA(P):
    s=[np.eye(2),np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]; S=np.array(s)
    r=P.reshape((2,)*8)
    r=np.einsum('abcdefgh,iea,jfb,kgc,lhd->ijkl',r,S,S,S,S,optimize=True).real; A=np.zeros(5)
    for ix in itertools.product(range(4),repeat=4): A[sum(i>0 for i in ix)]+=r[ix]**2
    return A
