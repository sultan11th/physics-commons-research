"""Builds certificate.json: an exact integer derivation of the 13-variable inequality
from Shannon inequalities and the equalities of two copy steps.  Search code (uses an LP
for the 5-variable Zhang-Yeung step); the check in verify.py does not use it."""
import itertools, json, sys
from fractions import Fraction
import numpy as np
from scipy.optimize import linprog
# ---------- Zhang-Yeung step on composite variables U,V,W,X,Y  (Y = copy of W over UV)
n=5; full=31; U,V,W,X,Y=1,2,4,8,16
def I(a,b,c):
    d={}
    for s,k in ((a|c,1),(b|c,1),(a|b|c,-1),(c,-1)):
        if s: d[s]=d.get(s,0)+k
    return {s:k for s,k in d.items() if k}
ineq=[]
for i in range(n):
    ineq.append(((1<<i),(1<<i),full&~(1<<i)))
for i,j in itertools.combinations(range(n),2):
    rest=[k for k in range(n) if k not in(i,j)]
    for m in range(8):
        c=sum(1<<rest[k] for k in range(3) if m>>k&1); ineq.append((1<<i,1<<j,c))
eqs=[('iso',Y|c,W|c) for c in (0,U,V,U|V)]+[('ind',Y,W|X,U|V)]
def add(d,e,k):
    for s,v in e.items(): d[s]=d.get(s,0)+k*v
# target: I(W;X)+I(W;UV)+3I(U;V|W)+I(U;V|X)-2I(U;V)
tgt={}
for e,k in ((I(W,X,0),1),(I(W,U|V,0),1),(I(U,V,W),3),(I(U,V,X),1),(I(U,V,0),-2)): add(tgt,e,k)
cols=[I(*t) for t in ineq]
for q in eqs: cols.append({q[1]:1,q[2]:-1} if q[0]=='iso' else I(*q[1:]))
A=np.zeros((31,len(cols)))
for j,c in enumerate(cols):
    for s,v in c.items(): A[s-1,j]=v
b=np.array([tgt.get(s,0) for s in range(1,32)],float)
r=linprog([1]*len(ineq)+[0]*len(eqs),A_eq=A,b_eq=b,bounds=[(0,None)]*len(ineq)+[(None,None)]*len(eqs),method='highs-ds')
print('LP',r.status,r.fun)
x=[Fraction(v).limit_denominator(12) for v in r.x]
for s in range(1,32): assert sum(x[j]*c.get(s,0) for j,c in enumerate(cols))==tgt.get(s,0)
comp={U:["c","c'"],V:["o'","C"],W:["a'","q"],X:["b'","r"],Y:["a''","q''"]}
def ex(m): return [v for k in comp for v in comp[k] if m&k]
sh=[];eq=[]
for v,t in zip(x,ineq):
    if v: sh.append([str(v)]+[ex(z) for z in t]); print('ineq',v,[ex(z) for z in t])
for v,t in zip(x[len(ineq):],eqs):
    if v:
        eq.append([str(v),t[0]]+[ex(z) for z in t[1:]]); print('eq',v,t[0],[ex(z) for z in t[1:]])
json.dump({'zy_shannon':sh,'zy_equal':eq},open(sys.argv[1],'w'))
