# search code, kept as it was run. It expects the folders work/ and runs/. The checker does not need it, it only reads the certificates.
import sys,time,pickle,random; sys.path.insert(0,'work')
from Rsym import paths,b_,Lam,Rvars,eqs
from sympy import nextprime
from collections import defaultdict
from concurrent.futures import ProcessPoolExecutor
q=nextprime(10**90)
while True:
    if q%4==3 and pow(5,(q-1)//2,q)==1:
        s5=pow(5,(q+1)//4,q); ph=(1+s5)*pow(2,-1,q)%q
        if pow(ph,(q-1)//2,q)==1: th=pow(ph,(q+1)//4,q); break
    q=nextprime(q)
iph=(ph-1)%q; ith=th*iph%q; kap=pow(iph,3,q); hf=pow(2,-1,q); S5=paths(5)
def mm(X,Y):
    r={}
    for (i,j),x in X.items():
        for (k,l),y in Y.items():
            if j==k: r[i,l]=(r.get((i,l),0)+x*y)%q
    return {k:v for k,v in r.items() if v}
def E(i):
    M={}
    for s in S5:
        a,b,c=[(s>>(i+t))&1 for t in(-1,0,1)]
        if a!=c: continue
        if a: M[s,s]=ph; continue
        w=lambda x: ith if x else 1
        t=s^(1<<i); M[s,s]=w(b)*w(b)%q; M[t,s]=w(b)*w(1-b)%q
    return M
e1,e2,e3=E(1),E(2),E(3); I={(s,s):1 for s in S5}
def W(*a):
    r=I
    for x in a: r=mm(r,x)
    return r
W13=[W(),e1,e2,e3,W(e1,e2),W(e2,e1),W(e2,e3),W(e3,e2),W(e1,e3),W(e1,e2,e3),W(e3,e2,e1),W(e2,e1,e3),W(e1,e3,e2)]
T1=[b_('10001'),b_('10101')]; TT=[b_('10000'),b_('10100'),b_('10010')]
sub=lambda M,ss:[[M.get((x,y),0) for y in ss] for x in ss]
def inv(M):
    n=len(M); A=[[x%q for x in M[i]]+[int(i==j) for j in range(n)] for i in range(n)]
    for c in range(n):
        i=next(i for i in range(c,n) if A[i][c]); A[c],A[i]=A[i],A[c]; iv=pow(A[c][c],-1,q); A[c]=[x*iv%q for x in A[c]]
        for j in range(n):
            if j!=c and A[j][c]: f=A[j][c]; A[j]=[(x-f*y)%q for x,y in zip(A[j],A[c])]
    return [r[n:] for r in A]
U1=[[-1,th],[th,1]]; Ut=[[(3-s5)*th*hf,1,(1-s5)*th*hf],[(1-s5)*hf,-(1-s5)*th*hf,1],[1,0,1]]
rows=[[x for r in sub(w,T1) for x in r]+[x for r in sub(w,TT) for x in r] for w in W13]
Binv=inv([list(r) for r in zip(*rows)])
mul=lambda X,Y:[[sum(a*b for a,b in zip(r,c))%q for c in zip(*Y)] for r in X]
def Lp(z):
    k=kap; Q=(z*z-k*k)%q
    P=[[0,2*iph*(z+1)*(z-k)],[(z+k),0]]
    T=[[th**3*Q,-2*th*iph*iph*(z+1)*(z-k),Q],[th*ph*ph*hf*Q,0,0],[-2*th*iph*(z-k),2*th*iph*(z+1)*(z-k),Q]]
    f=[x for r in mul(U1,P) for x in r]+[x for r in mul(Ut,T) for x in r]; r={}
    for j,w in enumerate(W13):
        c=sum(Binv[j][i]*f[i] for i in range(13))%q
        for a,v in w.items(): r[a]=(r.get(a,0)+c*v)%q
    return {k:v for k,v in r.items() if v}
def null(rows,n):
    """sparse GE, rows dict; returns null vectors (expects 1)"""
    piv={}
    for d in sorted(rows,key=len):
        d={k:v%q for k,v in d.items() if v%q}
        while d:
            m=min(d)
            if m in piv:
                f=d[m]
                for k,v in piv[m].items():
                    x=(d.get(k,0)-f*v)%q
                    if x: d[k]=x
                    else: d.pop(k,None)
            else:
                iv=pow(d[m],-1,q); piv[m]={k:v*iv%q for k,v in d.items()}; break
    free=[i for i in range(n) if i not in piv]; out=[]
    for f in free:
        s=[0]*n; s[f]=1
        for m in sorted(piv,reverse=True): s[m]=-sum(v*s[k] for k,v in piv[m].items() if k!=m)%q
        out.append(s)
    return out
V=Rvars(5); ix={v:i for i,v in enumerate(V)}
def sol(a):
    z,y=a; A,B=Lp(z),Lp(y); eq=eqs(Lam(A,B,5),Lam(B,A,5),5)
    s=null([{ix[k]:v for k,v in d.items()} for d in eq.values()],len(V)); assert len(s)==1; return s[0]
if __name__=='__main__':
    t=time.time(); zs=list(range(2,10)); pts=[(z,y) for z in zs for y in range(11,19)]
    with ProcessPoolExecutor(12) as ex: S=list(ex.map(sol,pts,chunksize=2))
    print('solved',time.time()-t); pickle.dump((q,th,pts,S),open('runs/R7big.pkl','wb'))
