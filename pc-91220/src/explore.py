# exhaustive: all families of tight cuts of maximal size allowed by the three-set relation, N<=5
import sys, itertools
from fractions import Fraction as F
import numpy as np
from scipy.optimize import linprog
def triples(N):
    full=range(1,2**N); T=set()
    for A in full:
        for B in full:
            if A<B and not A&B:
                for C in full:
                    if B<C and not C&(A|B): T.add(frozenset((A|B,A|C,B|C)))
    return [tuple(sorted(t)) for t in T]
def hits(N,m):
    T=triples(N); out=[]; masks=[sum(1<<x for x in t) for t in T]
    def rec(H,Fb,k):
        for t,mk in zip(T,masks):
            if not mk&H:
                if k==0: return
                f=Fb
                for x in t:
                    if not (f>>x)&1:
                        rec(H|(1<<x),f,k-1)
                        f|=1<<x
                return
        out.append(H)
    rec(0,0,m); return out
def row(S,n): return [1 if ((S>>a)&1)!=((S>>b)&1) else 0 for a,b in itertools.combinations(range(n),2)]
for N in (2,3,4,5):
    n=N+1; g=2**(N-1)+N-1; m=2**N-1-g
    print(N,'smaller hitting sets:',len(hits(N,m-1)) if m else 0, end=' ')
    hs=hits(N,m); sols=set(); rk=set()
    for H in hs:
        Fm=[S for S in range(1,2**N) if not (H>>S)&1]
        A=np.array([row(S,n) for S in Fm]); G=np.array([row(S,n) for S in range(1,2**N) if (H>>S)&1])
        rk.add(np.linalg.matrix_rank(A)-A.shape[1])
        r=linprog(np.zeros(A.shape[1]),A_ub=-G if len(G) else None,b_ub=-np.ones(len(G)) if len(G) else None,A_eq=A,b_eq=np.ones(len(A)),bounds=(None,None))
        if r.status==0: sols.add(tuple(np.round(r.x,6)+0.0))
    print('hitting sets',len(hs),'rank defect',rk,'solutions',len(sols),[sorted(s) for s in list(sols)[:2]])
# best window: smallest r so that g+1 cuts lie in [1,r]
n=5;cuts=range(1,16);R={S:row(S,n) for S in cuts};best=9
for Fm in itertools.combinations(cuts,12):
    A=[[-x for x in R[S]]+[0] for S in cuts]+[R[S]+[-1] for S in Fm]
    r=linprog([0]*10+[1],A_ub=A,b_ub=[-1]*15+[0]*12,bounds=(None,None))
    if r.fun<best: best=r.fun;arg=r.x
print('n=5 best r',best,np.round(arg,4))
