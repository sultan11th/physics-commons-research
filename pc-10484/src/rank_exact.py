import sys, random
from fractions import Fraction as F
p=2**31-1          # p = 3 mod 4, only real and imaginary parts are used
def rank(M):
    M=[[x%p for x in r] for r in M]; rk=0; n=len(M[0])
    for c in range(n):
        q=next((i for i in range(rk,len(M)) if M[i][c]),None)
        if q is None: continue
        M[rk],M[q]=M[q],M[rk]; iv=pow(M[rk][c],-1,p); M[rk]=[x*iv%p for x in M[rk]]
        for i in range(rk+1,len(M)):
            f=M[i][c]
            if f: M[i]=[(x-f*y)%p for x,y in zip(M[i],M[rk])]
        rk+=1
    return rk
# Gaussian integers as pairs
mul=lambda x,y:(x[0]*y[0]-x[1]*y[1],x[0]*y[1]+x[1]*y[0]); add=lambda x,y:(x[0]+y[0],x[1]+y[1]); cj=lambda x:(x[0],-x[1]); sc=lambda k,v:[mul(k,x) for x in v]
va=lambda u,v:[add(x,y) for x,y in zip(u,v)]
def ten(*v):
    r=[(1,0)]
    for w in v: r=[mul(x,y) for x in r for y in w]
    return r
rng=random.Random(5); R=lambda:(rng.randint(-3,3),rng.randint(-3,3)); rows=[]; rows0=[]
S5=[((3,4),5),((0,1),1),((1,0),1),((-4,3),5),((5,12),13),((-8,15),17)]
while len(rows)<2*170:
    a=[R() for _ in range(3)]; b0=[R() for _ in range(3)]
    na=sum(x*x+y*y for x,y in a)
    if not na: continue
    ip=(0,0)
    for x,y in zip(a,b0): ip=add(ip,mul(cj(x),y))
    b=va(sc((na,0),b0),sc((-ip[0],-ip[1]),a)); nb=sum(x*x+y*y for x,y in b)
    if not nb: continue
    # need |a|=|b| up to a rational factor: |b|/|a| = r rational -> keep only square ratios
    from math import isqrt
    if isqrt(na*nb)**2!=na*nb: continue
    a=sc((nb,0),a); b=sc((isqrt(na*nb),0),b)          # now |a|=|b|
    (z,k)=S5[rng.randrange(6)]
    A=sc((k,0),[cj(x) for x in a]); B=[cj(x) for x in b]
    c=va(A,sc(z,B)); d=va(sc((k,0),B),sc((-z[0],z[1]),[cj(x) for x in a]))
    dc=va(sc((-k,0),[cj(x) for x in a]),sc(z,B)); dd=va(sc((-k,0),B),sc((-z[0],z[1]),[cj(x) for x in a]))
    v=ten(a,b,c,d); w=[add(x,y) for x,y in zip(ten(a,b,dc,d),ten(a,b,c,dd))]
    rows0.append([x[0] for x in v]+[x[1] for x in v]); rows.append(rows0[-1]); rows.append([x[0] for x in w]+[x[1] for x in w])
print('rank M0',rank(rows0),'rank with derivative',rank(rows))
