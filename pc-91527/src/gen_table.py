# writes kernel tables G_ab(x) in the monomial basis, a,b=0..6 (m=3-a). mpmath 40 digits, output as C header
import sys
from mpmath import mp, mpf, sqrt, factorial as f, binomial
from sympy.physics.quantum.cg import CG
mp.dps=40
def D():
    r=[]
    for m in range(3,-4,-1):
        s=mpf(0)
        for l in range(7):
            v=CG(3,m,l,0,3,m).doit(); s+=mpf(2*l+1)/7*mpf(v.evalf(45))
        r.append(s)
    return r
def dcoef(m,k,j=3):
    # d^j_{mk}(theta)= sum_s coef * C^(2j+k-m-2s) S^(m-k+2s)
    out={}
    for s in range(0,2*j+1):
        a=[j+k-s,s,m-k+s,j-m-s]
        if min(a)<0: continue
        c=(-1)**(m-k+s)*sqrt(f(j+m)*f(j-m)*f(j+k)*f(j-k))/(f(a[0])*f(a[1])*f(a[2])*f(a[3]))
        out[(2*j+k-m-2*s,m-k+2*s)]=c
    return out
def polymul(p,q):
    r=[mpf(0)]*(len(p)+len(q)-1)
    for i,x in enumerate(p):
        for j,y in enumerate(q): r[i+j]+=x*y
    return r
def cs(a,b): # ((1+x)/2)^a ((1-x)/2)^b
    r=[mpf(1)]
    for _ in range(a): r=polymul(r,[mpf(1)/2,mpf(1)/2])
    for _ in range(b): r=polymul(r,[mpf(1)/2,-mpf(1)/2])
    return r
def table():
    d=D(); T=[[None]*7 for _ in range(7)]
    for a in range(7):
        for b in range(a,7):
            t=[mpf(0)]*7
            for i,k in enumerate(range(3,-4,-1)):
                for (e1,g1),c1 in dcoef(3-a,k).items():
                    for (e2,g2),c2 in dcoef(3-b,k).items():
                        A,B=e1+e2,g1+g2
                        if (b-a)%2==0: p=cs(A//2,B//2); w=1
                        else: p=cs((A-1)//2,(B-1)//2); w=mpf(1)/2
                        for n,v in enumerate(p): t[n]+=d[i]*c1*c2*v*w
            T[a][b]=t
    return d,T
if __name__=="__main__":
    d,T=table()
    print([mp.nstr(x,12) for x in d],file=sys.stderr)
    with open(sys.argv[1],"w") as h:
        h.write("static const double TT[7][7][7]={\n")
        for a in range(7):
            h.write("{"+",".join("{"+",".join(mp.nstr(v,20) for v in (T[min(a,b)][max(a,b)]))+"}" for b in range(7))+"},\n")
        h.write("};\n")
        h.write("static const double SB[7]={"+",".join(mp.nstr(sqrt(binomial(6,a)),20) for a in range(7))+"};\n")
