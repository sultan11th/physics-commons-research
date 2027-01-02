# For k find a prime p for which T_k(s)=a splits into k distinct linear factors mod p for all needed a.
from fractions import Fraction as Fr
Z=[(1,1,1),(1,1,-1),(1,-1,1),(-1,1,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
al={Fr(2*z[i],3*(z[0]+2*z[1])) for z in Z for i in (0,2)}
print(sorted(al))
def T(k,s,p):
    a,b=1,s
    for _ in range(k-1): a,b=b,(2*s*b-a)%p
    return b if k else 1
def isp(n): return n>1 and all(n%q for q in range(2,int(n**.5)+1))
from collections import Counter
for k in (1,2,3,4,5):
    p=5
    while True:
        p+=2
        if not isp(p) or p%3==0: continue
        A=[a.numerator*pow(a.denominator,-1,p)%p for a in al]
        if len(set(A))<len(A): continue
        if k%2==0 and any(pow((1+a)*pow(2,-1,p),(p-1)//2,p)==p-1 for a in A): continue
        c=Counter(T(k,s,p) for s in range(p))
        if all(c[a]==k for a in A): print(k,p,flush=True); break
        if p>400000: print(k,"none"); break
