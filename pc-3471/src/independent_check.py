# Second program, written from the definitions in the problem entry only (original basis, explicit matrix inverses, 60 digits).
# Usage: python3 -I independent_check.py
from mpmath import mp, mpf, matrix, sqrt, inverse, diag, findroot, eye
import random
mp.dps=60; r2=sqrt(mpf(2))
def setup(x,n):
    a,b,u,v,d,p,q=[mpf(t) for t in x]; h=1-u*a-v*b; z=[mpf(0),h,h+d]
    L=[eye(3),matrix([[-u/r2,-v/r2,1],[1,0,0],[0,1,0]]),matrix([[1,0,0],[0,1,0],[0,-n,1]]),matrix([[1,0,0],[0,0,1],[0,1,0]])]
    B=lambda s,t:(r2*s,2*t)
    col=[(B(v-p,-v*a-q),(0,0)),((2*r2*a,2*r2*b),(0,0)),(B(p,q),B(-u+n*p,u*b-n*d-n*n*q))]
    def X(i,j,side,k):
        c=col[j][side]; return L[i]*matrix([[-1,0,c[0]],[0,-1,c[1]],[0,0,2*(k-z[j])]])*inverse(L[i])
    P=lambda k:[inverse(X(j,j,0,k))*X(j+1,j,1,k) for j in range(3)]
    return L,z,P
def F(x,n,i,k):
    L,z,P=setup(x,n); Q=P(k); C=diag([-1,1,-1]); l=eye(3); r=eye(3)
    for j in range(i): l=l*Q[j]
    for j in range(i,3): r=r*Q[j]
    return -inverse(l)*inverse(C)*r.T
def w(x,n,i,k): L=setup(x,n)[0]; M=inverse(L[i]); return (M*F(x,n,i,k)*M.T)[2,2]
def eqs(x,n):
    a,b,u,v,d,p,q=x; A=b+n*a; B0=n+b*(u-n*v); T=u-n*p
    D=(1-u*a)*(1-a*(u-n*v))-A*p+(2*n*d-u*b+(n*n-1)*q)*B0
    return [a-u+u*b*(v-p)-(d+n*q)*T,b+p-(1-u*a)*(v-p)+q*T,p*D-d*(A-B0*T),q*D+B0*d*d]
def report(x,n,name):
    z=setup(x,n)[1]; e=mpf(10)**-25; want=[(0,0,-1),(1,0,-1),(1,1,1),(2,1,1),(2,2,-1),(3,2,1)]
    res=[w(x,n,i,z[j]+e)*e for i,j,_ in want]; ok=all(r*s>0 for r,(_,_,s) in zip(res,want)) and z[1]>0 and z[2]>z[1]
    S=z[2]; pts=[mpf(t)/200 for t in range(1,200)]; good=True
    for i,sg in ((0,1),(1,-1),(2,1),(3,1)):
        for t in pts:
            k=-S*t/(1-t)**3 if i==0 else z[2]+S*t/(1-t)**3 if i==3 else z[i-1]+(z[i]-z[i-1])*t
            good&= w(x,n,i,k)*sg>0
    M=F(x,n,0,mpf(-1)); df=max(abs(M[i,j]-M[j,i]) for i in range(3) for j in range(3))
    print('%-34s eqs %.1e  six residues ok %s  whole rods ok %s  max|F1-F1^T| at k=-1: %.3e'%(name,float(max(abs(t) for t in eqs(x,n))),ok,good,float(df)))
    return ok,good,df
if __name__=='__main__':
    Q=lambda s:mpf(int(s.split('/')[0]))/int((s+'/1').split('/')[1])
    x=[Q(t) for t in '19487/20000 -13/10000 39/40 -2479/4680 34937/1600000 -79/4680 -34937/4800000'.split()]
    r=report(x,3,'exceptional branch n=3'); allok=r[0] and r[1] and r[2]>1e-6
    random.seed(4); done=0
    while done<6:
        n=random.choice([0,1,-1,2,3,-5]); b,u,v=[mpf(random.uniform(-.7,.7)) for _ in range(3)]
        try: s=findroot(lambda a,d,p,q:eqs([a,b,u,v,d,p,q],n),[random.uniform(-.6,.6),random.uniform(.1,1),random.uniform(-.3,.3),random.uniform(-.3,.3)],tol=1e-80,maxsteps=40)
        except Exception: continue
        x=[s[0],b,u,v,s[1],s[2],s[3]]
        if s[1]<.02 or 1-u*s[0]-v*b<.02: continue
        z=setup(x,n)[1]; e=mpf(10)**-25
        if min(sg*w(x,n,i,z[j]+e)*e for i,j,sg in ((0,0,-1),(1,0,-1),(1,1,1),(2,1,1),(2,2,-1),(3,2,1)))<1e-4: continue
        r=report(x,n,'random rotating solution n=%d'%n); allok&=r[1] and r[2]<1e-40; done+=1
    print('ALL OK' if allok else 'FAILED')
