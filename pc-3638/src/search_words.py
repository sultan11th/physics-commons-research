# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
"""reduced words on the blockade chain. word = string over n . p + - , canonical: p exactly on unchanged neighbours of changes"""
from collections import defaultdict
from functools import lru_cache
def cond(w,off=0):
    P,M,A=set(),set(),set()
    for i,ch in enumerate(w):
        if ch=='+':P.add(i+off)
        elif ch=='-':M.add(i+off)
        elif ch=='n':A.add(i+off)
    return P,M,A
def emit(P,M,occ,emp,out,c):
    """net changes P (created), M (annihilated); initial occupation conditions occ, emp (sets of sites). expand"""
    if occ&emp or P&M: return
    for i in occ:
        if i+1 in occ: return
    # final occupied set conditions: final = occ - M + P ; neighbours must be empty
    fin=(occ-M)|P
    for i in fin:
        if i+1 in fin: return
    ch=P|M; imp=set()
    for i in ch:
        for j in(i-1,i+1):
            if j not in ch: imp.add(j)
    if imp&occ: return
    A=occ-M; free=[j for j in emp if j not in P and j not in imp and (j-1 not in occ) and (j+1 not in occ)]
    # note: neighbours of occupied initial sites are automatically empty
    def rec(k,A,c):
        if k==len(free):
            put(P,M,A,imp,out,c); return
        rec(k+1,A,c)
        j=free[k]
        if (j-1 in A) or (j+1 in A): return
        rec(k+1,A|{j},-c)
    rec(0,A,c)
def put(P,M,A,imp,out,c):
    S=P|M|A|imp
    if not S: out['']+=c; return
    lo,hi=min(S),max(S)
    w=''.join('+' if i in P else '-' if i in M else 'n' if i in A else 'p' if i in imp else '.' for i in range(lo,hi+1))
    out[(w)]+=c
def cset(P,M,A):
    occ=M|A; emp=set(P)
    for i in P|M:
        for j in(i-1,i+1):
            if j not in P and j not in M: emp.add(j)
    return occ,emp
def mul(w1,o1,w2,o2,out,c):
    """(w1 at o1)*(w2 at o2): w2 acts first"""
    P1,M1,A1=cond(w1,o1); P2,M2,A2=cond(w2,o2)
    occ2,emp2=cset(P2,M2,A2); occ1,emp1=cset(P1,M1,A1)
    # translate conditions of w1 to initial configuration
    occ,emp=set(occ2),set(emp2)
    for j in occ1:
        if j in P2: pass
        elif j in M2: return
        else: occ.add(j)
    for j in emp1:
        if j in M2: pass
        elif j in P2: return
        else: emp.add(j)
    P=(P1-M2)|(P2-M1); M=(M1-P2)|(M2-P1)
    if (P1&P2) or (M1&M2): return
    # sites created then annihilated: empty initially (in emp already via emp2/P2) ; annihilated then created: occupied
    for j in P2&M1: emp.add(j)
    for j in M2&P1: occ.add(j)
    occ_=set(occ); 
    emit(P,M,occ_,emp,out,c)
@lru_cache(None)
def comm(h,w):
    """[sum_j h_j , w] up to translation, h a word"""
    out=defaultdict(int); n=len(w); m=len(h)
    for o in range(-m,n+1):
        mul(h,o,w,0,out,1); mul(w,0,h,o,out,-1)
    return {k:v for k,v in out.items() if v}
def hcomm(H,w,p=None):
    r=defaultdict(int)
    for h,c in H.items():
        for k,v in comm(h,w).items(): r[k]+=c*v
    return {k:(v%p if p else v) for k,v in r.items() if (v%p if p else v)}
def words(n):
    out=[]
    import itertools
    def rec(w):
        if len(w)==n:
            ok=w[0] in 'np' and w[-1] in 'np' and all((ch=='p')==( (i>0 and w[i-1] in '+-') or (i<n-1 and w[i+1] in '+-')) for i,ch in enumerate(w) if ch not in '+-')
            if ok: out.append(w)
            return
        for c in 'n.p+-':
            if w:
                q=w[-1]
                if q in '+-' and c in 'n.': continue
                if c in '+-' and q in 'n.': continue
                if q==c and c in 'n+-': continue
                if q=='p' and c!='+' and c!='-' and not(len(w)>1 and w[-2] in '+-'): continue
            elif c not in 'np': continue
            rec(w+c)
    if n==1: return ['n']
    rec(''); return out
def Hrow2(a,b,c): return {'p+p':1,'p-p':1,'n':a,'n.n':b,'n..n':2*c}
