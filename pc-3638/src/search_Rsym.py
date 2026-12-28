# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
import sys,time; sys.path.insert(0,'work')
from sympy import ZZ,QQ,symbols,field
from collections import defaultdict
def paths(n): return [s for s in range(1<<n) if s&(s>>1)==0]
b_=lambda t:int(t[::-1],2)
def st(s,n): return format(s,'0%db'%n)[::-1]
def Ld(entries,w,one):
    L={(s,s):one for s in paths(w)}
    for k,v in entries.items():
        i,o=k.split('>'); L[b_(o),b_(i)]=v
    return {k:v for k,v in L.items() if v}
def Lam(L,L2,w):
    n=2*w-2; m=(1<<w)-1; r={}
    byin=defaultdict(list); byin2=defaultdict(list)
    for (P,Q),v in L2.items(): byin2[Q].append((P,v))
    for (P,Q),v in L.items(): byin[Q].append((P,v))
    for X in paths(n):
        for P,v in byin2[X>>(w-2)]:
            Y=(X&((1<<(w-2))-1))|(P<<(w-2))
            if Y&(Y>>1): continue
            for P1,v1 in byin[Y&m]:
                Z=(Y&~m)|P1
                if Z&(Z>>1): continue
                r[Z,X]=r[Z,X]+v*v1 if (Z,X) in r else v*v1
    return {k:v for k,v in r.items() if v}
def Rvars(w):
    n=2*w-3; e=lambda s:(s&1,s>>(n-1)); return [(x,y) for x in paths(n) for y in paths(n) if e(x)==e(y)]
def eqs(A,B,w):
    """A=Lam(u,v), B=Lam(v,u): R_{2..}A - B R_{1..}=0 ; rows as dict var->coef"""
    n=2*w-2; V=Rvars(w); Vo=defaultdict(list)
    for (x,y) in V: Vo[y].append(x)
    eq=defaultdict(dict)
    def add(k,v,c):
        d=eq[k]; d[v]=d[v]+c if v in d else c
    for (Z,X),v in A.items():
        for a in Vo[Z>>1]:
            Zp=(a<<1)|(Z&1)
            if not Zp&(Zp>>1): add((Zp,X),(a,Z>>1),v)
    low=(1<<(n-1))-1; byin=defaultdict(list)
    for (Z,Y),v in B.items(): byin[Y].append((Z,v))
    for X in paths(n):
        for a in Vo[X&low]:
            Y=(X&~low)|a
            if Y&(Y>>1): continue
            for Z,v in byin[Y]: add((Z,X),(a,X&low),-v)
    return {k:{x:c for x,c in d.items() if c} for k,d in eq.items()}
def solve(eq,seed,one):
    """sparse elimination; returns dict var->value with seed=1"""
    rows=[dict(d) for d in eq.values() if d]; sol={}  # var -> dict (expression in other vars)
    # substitute-as-you-go, picking shortest rows first
    expr={}
    def subst(d):
        while True:
            t=[v for v in d if v in expr]
            if not t: return {k:c for k,c in d.items() if c}
            for v in t:
                c=d.pop(v)
                for x,e in expr[v].items(): d[x]=d[x]+c*e if x in d else c*e
            d={k:c for k,c in d.items() if c}
    pend=rows
    while pend:
        pend.sort(key=len); nxt=[]; prog=False
        for d in pend:
            d=subst(d)
            if not d: continue
            if len(d)<=2 or not prog and d is not None and len(d)<=3:
                v=next((x for x in d if x!=seed),None)
                if v is None: raise ValueError('seed forced to zero')
                c=d.pop(v); expr[v]={x:-e/c for x,e in d.items()}; prog=True
            else: nxt.append(d)
        if not prog and nxt:
            nxt.sort(key=len); d=nxt.pop(0); v=next(x for x in d if x!=seed); c=d.pop(v); expr[v]={x:-e/c for x,e in d.items()}
        pend=nxt
    out={seed:one}
    for v in list(expr):
        r=subst(dict(expr[v])); assert set(r)<={seed},(v,r); out[v]=r.get(seed,one*0)
    return out
