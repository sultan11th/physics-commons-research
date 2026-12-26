"""Number of independent null constraints of order <= n_max, n_max = 2..8: rank modulo the prime 2^61-1 of the
entries of 100 random states. Also the largest spin and mass squared in each certificate.
Run from inside out/: python3 -I src/constraint_rank.py   (standard library only)"""
import sys,json
from fractions import Fraction as F
from math import comb,factorial as f
sys.set_int_max_str_digits(0)
def C(J,q):
    r=F(1)
    for i in range(q): r*=J*(J+1)-i*(i+1)
    return r/f(q)**2
def rows(n_max,x,J):
    v=[]
    for n in range(2,n_max+1):
        s=F(x)**(1-n)
        for a in range(1,n):
            b=n-a
            if a<b: v.append((C(J,b)-C(J,a))*s)
        m=lambda a,b:(C(J,b) if a>=1 else C(J,0))*s
        for k in range(1,n+1):
            left=sum(m(a,n-a)*(-1)**(n-a)*comb(n-a,k-a) for a in range(0,k+1))
            r=C(J,n-k)*s+sum(C(J,i)*s*(-1)**(n-i)*comb(n-i,k) for i in range(n-k+1))
            v.append(left-(-1)**J*r)
    return v
p=(1<<61)-1
def rank(M):
    M=[[ (c.numerator*pow(c.denominator,-1,p))%p for c in r] for r in M]; r=0
    for c in range(len(M[0])):
        k=next((i for i in range(r,len(M)) if M[i][c]),None)
        if k is None: continue
        M[r],M[k]=M[k],M[r]; iv=pow(M[r][c],-1,p)
        for i in range(r+1,len(M)):
            if M[i][c]:
                q=M[i][c]*iv%p; M[i]=[(a-q*b)%p for a,b in zip(M[i],M[r])]
        r+=1
    return r
import random
random.seed(1)
for n in range(2,9):
    S=[rows(n,F(random.randint(400,9999),97),random.randint(1,25)) for _ in range(100)]
    print(n,"equations",len(S[0]),"rank",rank(S))
import math
def lg(a): a=F(a); return math.log10(a.numerator)-math.log10(a.denominator)
for n in range(2,9):
  for X in (4,10000):
    d=json.load(open(f'cert/spectrum_n{n}_X{X}.json')); st=d['states_mass2_spin_weight']
    print(n,X,"log10 max spin %.1f  log10 max mass^2 %.1f"%(lg(max(int(s[1]) for s in st)),lg(max(F(s[0]) for s in st))))
