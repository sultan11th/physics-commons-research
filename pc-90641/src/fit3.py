import sys; sys.path.insert(0,sys.argv[1])
import numpy as np, fit2
from fit import A,v
# terms: dict (i,j,n)->coef for x^i t^j d^-n, d=t^2+x^2+q^2
def ddx(T):
    o={}
    for (i,j,n),c in T.items():
        if i: o[(i-1,j,n)]=o.get((i-1,j,n),0)+c*i
        o[(i+1,j,n+1)]=o.get((i+1,j,n+1),0)-2*n*c
    return o
def ddt(T):
    o={}
    for (i,j,n),c in T.items():
        if j: o[(i,j-1,n)]=o.get((i,j-1,n),0)+c*j
        o[(i,j+1,n+1)]=o.get((i,j+1,n+1),0)-2*n*c
    return o
def shift(T,l): return {(i,j+l,n):c for (i,j,n),c in T.items()}
MPT=[];T_={(0,1,2):1}
for l in range(6):
    MPT.append((shift(T_,l),shift({k:-c for k,c in ddt(T_).items()},l))); T_=ddx(T_)
def ev(T,x,q,t):
    d=t*t+x*x+q*q
    return sum(c*x**i*t**j/d**n for (i,j,n),c in T.items())
MP=[(lambda x,q,t,l=l:(ev(MPT[l][0],x,q,t),ev(MPT[l][1],x,q,t))) for l in range(6)]
def basis(Ts,fam,z,rho):
    """fam: list of (l,c,t)"""
    r1=np.hypot(z-.5,rho); r2=np.hypot(z+.5,rho); V=v*(1/r1+1/r2); F=[];G=[]
    T0=Ts[-1]; a0=[A(T0,r) for r in(r1,r2)]
    for T in Ts[:-1]:
        a=[A(T,r) for r in(r1,r2)]
        for k,O in((0,F),(1,G)): O.append(sum(y[k]/T for y in a)-sum(y[k]/T0 for y in a0))
    for l,c,tt in fam:
        f,g=MP[l](z-c,rho,tt)
        f2,g2=MP[l](-z-c,rho,tt)
        if c==0: f2=0;g2=0
        F.append(f+f2);G.append(g+g2)
    F=np.array(F);G=np.array(G); return F,G-V*F
fit2.basis=basis
def fam(nl,centre): return [(l,.5,t) for l in range(len(nl)) for t in nl[l]]+[(l,0,t) for l,t in centre]
ls=np.geomspace
if __name__=="__main__":
    C0=[(0,.3),(0,.6),(0,1.2),(0,2.4),(2,.5),(2,1.),(2,2.)]
    for nm,Ts,f in [
      ("a",ls(.01,10,8),fam([ls(.05,3,5),ls(.02,3,6)],C0)),
      ("b",ls(.001,10,12),fam([ls(.01,3,8),ls(.003,3,9),ls(.02,3,6)],C0)),
      ("c",ls(.0003,10,14),fam([ls(.003,4,11),ls(.0003,4,13),ls(.003,3,9),ls(.02,3,6)],C0)),
      ("d",ls(.00003,20,20),fam([ls(.0003,4,15),ls(.00003,4,18),ls(.001,3,12),ls(.005,3,9),ls(.01,3,7)],C0+[(4,.5),(4,1.)]))]:
        for lam in (1e-9,1e-12):
            b,E,c=fit2.solve(Ts,f,E=-.55,lam=lam)
            print(nm,lam,len(c),"E %.6f"%E,"maxc %.3g"%abs(c).max(), "none" if b is None else tuple(float("%.6g"%u) for u in b[:2]+b[3:]+(.405285/-b[0],.405285/-b[1])),flush=True)
